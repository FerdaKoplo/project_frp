#!/usr/bin/env python3
"""vault_corpus.py - ground Obsidian vault notes in the local PDF corpus.

Subcommands
  extract   Extract per-page text from journals/**/*.pdf into .corpus/text (incremental)
  registry  Seed / check / list the source registry (.corpus/registry.json)
  search    Keyword (BM25) search over corpus pages -> find evidence for a topic
  find      Locate a verbatim quote in the corpus (exact, spacing-insensitive, fuzzy)
  show      Print one page of a source (raw extracted text) for context reading
  audit     Audit vault note(s): verify quotes, attributions, citation coverage, bias signals

Only dependency beyond the stdlib: pypdf (for `extract`).
Page numbers are 1-based PDF page indices ("pdf p."), not printed page numbers.
"""
from __future__ import annotations

import argparse
import bisect
import hashlib
import json
import logging
import math
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path


# --------------------------------------------------------------------------- paths
def find_root() -> Path:
    env = os.environ.get("VAULT_RESEARCH_ROOT")
    if env:
        return Path(env).resolve()
    for start in (Path.cwd(), Path(__file__).resolve().parent):
        for p in (start, *start.parents):
            if (p / "journals").is_dir() and (p / "obsidian_vault").is_dir():
                return p
    sys.exit("error: project root not found (needs journals/ and obsidian_vault/); set VAULT_RESEARCH_ROOT")


ROOT = find_root()
CORPUS = ROOT / "journals"
CACHE = ROOT / ".corpus"
TEXT_DIR = CACHE / "text"
MANIFEST = CACHE / "manifest.json"
REGISTRY = CACHE / "registry.json"
VAULT = ROOT / "obsidian_vault"
REPORTS = VAULT / "_audit"
VAULT_SKIP = {".obsidian", ".ars-pipeline", "_audit", ".trash"}

QUOTE_MIN_TOKENS = 5      # shorter quoted spans are treated as terms/scare quotes
FRAG_MIN_TOKENS = 4       # fragments between ellipses shorter than this are ignored
CLOSE_COV = 0.85
PARTIAL_COV = 0.50


# --------------------------------------------------------------------------- text utils
_WORD = re.compile(r"[^\W_]+", re.UNICODE)


def normalize(text: str) -> str:
    """Lowercase, NFKC (ligatures), de-hyphenate line breaks, keep word tokens only."""
    text = unicodedata.normalize("NFKC", text).replace("\u00ad", "")
    text = re.sub(r"(\w)-[ \t]*\n[ \t]*(\w)", r"\1\2", text)
    return " ".join(_WORD.findall(text.lower()))


def fold(s: str) -> str:
    """Accent-fold + lowercase, for name comparison."""
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def text_path(sid: str) -> Path:
    return TEXT_DIR / (sid + ".json")


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def save_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(path)


def trunc(s: str, n: int = 110) -> str:
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1] + "…"


# --------------------------------------------------------------------------- extract
_CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
_COMMON = re.compile(r"\b(the|and|of|to|in|is|that|for|with|as|on|by)\b")


def _shift(t: str, k: int) -> str:
    out = []
    for c in t:
        if c in "\n\r ":
            out.append(c)
            continue
        o = {"\u2019": 0x27, "\u2018": 0x60}.get(c, ord(c))
        out.append(chr(o + k) if o < 0x80 and 0x20 <= o + k < 0x250 else c)
    return "".join(out)


def repair_page(t: str) -> tuple[str, bool]:
    """Fix 'Caesar-shifted' text from PDFs with broken font encodings (e.g. 'LVFXVVLRQ' for 'iscussion')."""
    if len(_CTRL.findall(t)) < 20 or len(_COMMON.findall(t.lower())) > 5:
        return t, False
    best_k, best_n = 0, len(_COMMON.findall(t.lower()))
    for k in range(1, 64):
        n = len(_COMMON.findall(_shift(t, k).lower()))
        if n > best_n:
            best_k, best_n = k, n
    return (_shift(t, best_k), True) if best_k and best_n >= 5 else (t, False)


def _extract_one(pdf_path: str) -> dict:
    logging.getLogger("pypdf").setLevel(logging.ERROR)
    from pypdf import PdfReader

    p = Path(pdf_path)
    st = p.stat()
    rec = {
        "source": p.relative_to(CORPUS).as_posix(),
        "size": st.st_size,
        "mtime": int(st.st_mtime),
        "sha1": hashlib.sha1(p.read_bytes()).hexdigest(),
        "meta": {},
        "pages": [],
        "status": "ok",
        "error": None,
    }
    try:
        reader = PdfReader(str(p))
        if reader.is_encrypted:
            try:
                reader.decrypt("")
            except Exception as e:  # noqa: BLE001
                rec.update(status="encrypted", error=str(e))
                return rec
        try:
            m = reader.metadata or {}
            rec["meta"] = {k.strip("/"): str(m.get(k)) for k in ("/Title", "/Author", "/CreationDate") if m.get(k)}
        except Exception:  # noqa: BLE001
            pass
        for page in reader.pages:
            try:
                rec["pages"].append(page.extract_text() or "")
            except Exception:  # noqa: BLE001
                rec["pages"].append("")
        repaired = 0
        for i, t in enumerate(rec["pages"]):
            rec["pages"][i], fixed = repair_page(t)
            repaired += fixed
        if repaired:
            rec["error"] = f"font-encoding repaired on {repaired} pages (verify quotes visually)"
    except Exception as e:  # noqa: BLE001
        rec.update(status="error", error=f"{type(e).__name__}: {e}")
        return rec
    chars = sum(len(t.strip()) for t in rec["pages"])
    if chars < 500:
        rec["status"] = "no_text"  # likely scanned / image-only -> needs OCR
    return rec


def cmd_extract(a) -> None:
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = load_json(MANIFEST, {})
    pdfs = sorted(CORPUS.rglob("*.pdf"))
    live = {p.relative_to(CORPUS).as_posix() for p in pdfs}
    todo = []
    for p in pdfs:
        sid = p.relative_to(CORPUS).as_posix()
        st = p.stat()
        m = manifest.get(sid)
        if not a.force and m and m["size"] == st.st_size and m["mtime"] == int(st.st_mtime) and text_path(sid).exists():
            continue
        todo.append(p)
    for sid in list(manifest):  # drop caches of deleted PDFs
        if sid not in live:
            text_path(sid).unlink(missing_ok=True)
            del manifest[sid]
    print(f"{len(pdfs)} PDFs in {CORPUS.relative_to(ROOT)}/, {len(todo)} to (re)extract")
    if todo:
        with ProcessPoolExecutor(max_workers=a.workers) as ex:
            futs = [ex.submit(_extract_one, str(p)) for p in todo]
            for i, f in enumerate(as_completed(futs), 1):
                rec = f.result()
                save_json(text_path(rec["source"]), rec)
                empty = sum(1 for t in rec["pages"] if len(t.strip()) < 20)
                manifest[rec["source"]] = {
                    "size": rec["size"], "mtime": rec["mtime"], "sha1": rec["sha1"],
                    "status": rec["status"], "n_pages": len(rec["pages"]), "empty_pages": empty,
                    "error": rec["error"], "meta": rec["meta"],
                }
                print(f"[{i}/{len(todo)}] {rec['status']:9} {len(rec['pages']):4}p  {rec['source']}", flush=True)
                if i % 10 == 0:
                    save_json(MANIFEST, manifest)
        save_json(MANIFEST, manifest)
    st = Counter(m["status"] for m in manifest.values())
    print("status:", dict(st))
    bad = [(s, m) for s, m in sorted(manifest.items()) if m["status"] != "ok" or m.get("error")]
    for s, m in bad:
        print(f"  !! {m['status']:9} {s}  {m.get('error') or ''}")
    dup = defaultdict(list)
    for s, m in manifest.items():
        dup[m["sha1"]].append(s)
    for group in (g for g in dup.values() if len(g) > 1):
        print("  duplicate files:", " == ".join(sorted(group)))


# --------------------------------------------------------------------------- registry
_YEAR = re.compile(r"\b(1[5-9]\d{2}|20\d{2})\b")
_NAME_TOKEN = re.compile(r"[A-ZÀ-Þ][\wÀ-ÿ'’\-]+")
_NAME_STOP = {
    "The", "And", "Univ", "University", "Institute", "Press", "Eds", "Ed", "DUPLICATE", "EMPTY", "FILE",
    "Introduction", "Chapter", "Lecture", "Notes", "Supplement", "Center", "Centre", "Department",
    "Faculty", "School", "College", "Report", "Paper", "Working", "Series", "Published", "Of",
}


def parse_citation(cit: str) -> dict:
    cit = cit.replace("*", "").strip()
    m = re.search(r"\(\s*(?:1[5-9]\d{2}|20\d{2}|n\.d\.)", cit)
    cut = [i for i in (m.start() if m else -1, cit.find('"'), cit.find("“")) if i >= 0]
    seg = cit[: min(cut)] if cut else cit[:80]
    names = []
    for t in _NAME_TOKEN.findall(seg):
        t = t.strip("-'’")
        if t in _NAME_STOP or (len(t) < 3 and not t.isupper()):
            continue
        if t not in names:
            names.append(t)
    ym = re.search(r"\((1[5-9]\d{2}|20\d{2})\)", cit) or _YEAR.search(cit)
    year = ym.group(1) if ym else None
    multi = seg.count(";") or " & " in seg or " and " in seg or seg.count(",") > 2
    if names:
        short = f"{names[0]}{' et al.' if multi else ''} {year or 'n.d.'}"
    else:
        short = f"{trunc(cit, 40)} {year or ''}".strip()
    return {"name_tokens": names, "year": year, "short": short}


_ALIAS_STOP = {
    "World", "Bank", "International", "Journal", "Research", "Review", "Policy", "Development", "Economic",
    "Economics", "Studies", "Science", "Federal", "Federalism", "Linear", "Programming", "Network", "Flow", "Mixed",
    "Integer", "Fiscal", "Decentralization", "Decentralisation", "Governance", "Multi", "Level", "Government",
    "ISBN", "DOI", "USA", "IEEE", "ACM", "PDF", "MILP", "LP", "MIP", "GIS", "Introduction", "Analysis", "Model",
}


def auto_aliases(e: dict) -> set[str]:
    """Strings that identify a source in note prose without a year (surnames, acronyms, short titles).
    Hand-curated `aliases` in the registry entry are always included."""
    out = set(e.get("aliases", []))
    cit = (e.get("citation") or "").replace("*", "")
    out |= {t for t in e.get("name_tokens", []) if len(t) >= 4 and t not in _ALIAS_STOP}
    out |= {t for t in re.findall(r"\b[A-Z][A-Za-z]*[A-Z][A-Za-z]*\b", cit) if len(t) >= 3 and t not in _ALIAS_STOP}
    m = re.match(r'\s*["“]([^"”:]{3,30})[:"”]', cit)
    if m and len(m.group(1).split()) <= 3:
        out.add(m.group(1).strip())
    return out


def _profile_rows():
    """Citation guesses from the earlier ars-pipeline corpus profiles (keyed by .txt stem)."""
    rows = {}
    for md in sorted(VAULT.rglob("*.md")):
        if ".ars-pipeline" not in md.parts:
            continue
        for line in md.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            for i, c in enumerate(cells):
                if c.endswith(".txt") and i + 1 < len(cells):
                    rows[c[:-4]] = (cells[i + 1], md.name)
                    break
    return rows


def cmd_registry(a) -> None:
    manifest = load_json(MANIFEST, {})
    if not manifest:
        sys.exit("run `extract` first")
    reg = load_json(REGISTRY, {})
    if a.seed:
        rows = _profile_rows()
        by_stem = {Path(s).stem: s for s in manifest}
        matched = {}
        for stem, (cit, origin) in rows.items():
            sid = by_stem.get(stem)
            if not sid and "..." in stem:
                pre = stem.split("...")[0]
                cands = [s for st_, s in by_stem.items() if st_.startswith(pre)]
                sid = cands[0] if len(cands) == 1 else None
            if sid:
                matched[sid] = (cit, origin)
        added = 0
        for sid, m in sorted(manifest.items()):
            if reg.get(sid, {}).get("verified"):
                continue  # never overwrite human-verified entries
            if sid in matched:
                cit, origin = matched[sid]
                origin = f"ars-pipeline guess ({origin})"
            else:
                meta = m.get("meta") or {}
                cit = " - ".join(x for x in (meta.get("Author"), meta.get("Title")) if x and x != "None") or ""
                origin = "pdf metadata" if cit else "none"
            entry = {"citation": cit, **parse_citation(cit), "origin": origin, "verified": False}
            if sid not in reg:
                added += 1
            reg[sid] = {**reg.get(sid, {}), **entry}
        save_json(REGISTRY, reg)
        print(f"registry: {len(reg)} entries ({added} new), {sum(1 for s in reg if s in matched)} seeded from ars-pipeline profiles")
    if a.check or a.seed:
        corpus = Corpus()
        problems = 0
        for sid, e in sorted(reg.items()):
            d = corpus.docs.get(sid)
            if d is None or not d.joined.strip():
                e["check"] = "no-text"
            elif not e.get("citation"):
                e["check"] = "no-citation"
            else:
                head = set(fold(" ".join(d.page_norm[:6])).split())
                names = [fold(normalize(t)).split() for t in e.get("name_tokens", [])]
                name_ok = not names or any(n and all(p in head for p in n) for n in names)
                year_ok = not e.get("year") or e["year"] in head
                e["check"] = "confirmed" if name_ok and year_ok else (
                    ("name? " if not name_ok else "") + ("year?" if not year_ok else "")).strip()
            if e["check"] != "confirmed" and not e.get("verified"):
                problems += 1
                print(f"  {e['check']:12} {sid}  ->  {trunc(e.get('citation') or '-', 90)}")
        save_json(REGISTRY, reg)
        print(f"check: {len(reg) - problems}/{len(reg)} confirmed or human-verified; fix the rest by editing {REGISTRY.relative_to(ROOT)}")
    if a.list:
        for sid, e in sorted(reg.items()):
            flag = "V" if e.get("verified") else " "
            print(f"{flag} {e.get('check', '?'):11} {e.get('short', ''):32} {sid}")


# --------------------------------------------------------------------------- corpus
class Doc:
    __slots__ = ("sid", "pages_raw", "page_norm", "joined", "padded", "page_offsets", "vocab",
                 "_tokens", "_tok_page", "_compact", "_compact_offsets")

    def __init__(self, sid: str, pages: list[str]):
        self.sid = sid
        self.pages_raw = pages
        self.page_norm = [normalize(p) for p in pages]
        self.page_offsets, pos = [], 0
        for pn in self.page_norm:
            self.page_offsets.append(pos)
            pos += len(pn) + 1
        self.joined = " ".join(self.page_norm)
        self.padded = " " + self.joined + " "
        self.vocab = set(self.joined.split())
        self._tokens = self._tok_page = self._compact = self._compact_offsets = None

    def page_of_char(self, pos: int) -> int:
        return bisect.bisect_right(self.page_offsets, pos) - 1

    @property
    def tokens(self):
        if self._tokens is None:
            self._tokens, self._tok_page = [], []
            for i, pn in enumerate(self.page_norm):
                t = pn.split()
                self._tokens.extend(t)
                self._tok_page.extend([i] * len(t))
        return self._tokens

    @property
    def tok_page(self):
        self.tokens
        return self._tok_page

    def compact_find(self, needle: str) -> int:
        if self._compact is None:
            parts = [pn.replace(" ", "") for pn in self.page_norm]
            self._compact_offsets, pos = [], 0
            for p in parts:
                self._compact_offsets.append(pos)
                pos += len(p)
            self._compact = "".join(parts)
        i = self._compact.find(needle)
        return -1 if i < 0 else bisect.bisect_right(self._compact_offsets, i) - 1


class Corpus:
    def __init__(self):
        if not TEXT_DIR.exists():
            sys.exit("no extracted text: run `vault_corpus.py extract` first")
        self.docs: dict[str, Doc] = {}
        for f in sorted(TEXT_DIR.rglob("*.json")):
            rec = load_json(f, None)
            if rec and rec.get("pages"):
                self.docs[rec["source"]] = Doc(rec["source"], rec["pages"])
        self.registry = load_json(REGISTRY, {})
        self._df = None
        self._sm = {}
        self.alias_sids: dict[str, set] = defaultdict(set)
        for sid, e in self.registry.items():
            for al in auto_aliases(e):
                self.alias_sids[al].add(sid)
        als = sorted(self.alias_sids, key=len, reverse=True)
        self.alias_re = re.compile(r"(?<![\w-])(" + "|".join(map(re.escape, als)) + r")(?![\w-])") if als else None

    def aliases_in(self, s: str) -> list[str]:
        return [m.group(1) for m in self.alias_re.finditer(s)] if self.alias_re else []

    # --- naming
    def short(self, sid: str) -> str:
        return self.registry.get(sid, {}).get("short") or Path(sid).stem[:40]

    def resolve(self, surname: str, year: str | None):
        s = fold(surname)
        exact, other = [], []
        for sid, e in self.registry.items():
            if s in (fold(t) for t in e.get("name_tokens", [])):
                (exact if year and e.get("year") == year else other).append(sid)
        if exact:
            return exact, "ok"
        if other:
            return other, ("year-mismatch" if year else "ok (no year)")
        return [], "unresolved"

    def name_in_head(self, sid: str, surname: str) -> bool:
        d = self.docs.get(sid)
        parts = fold(normalize(surname)).split()
        head = set(fold(" ".join(d.page_norm[:6])).split()) if d else set()
        return bool(parts) and all(p in head for p in parts)

    # --- quote finding
    def doc_freq(self):
        if self._df is None:
            self._df = Counter()
            for d in self.docs.values():
                self._df.update(d.vocab)
        return self._df

    def find_fragment(self, frag: str, top_docs: int = 4) -> dict:
        """Return best hit {status, sid, page, coverage, context, also} for one normalized fragment."""
        needle = " " + frag + " "
        hits = []
        for sid, d in self.docs.items():
            i = d.padded.find(needle)
            if i >= 0:
                hits.append((sid, d.page_of_char(max(0, i - 1)), i))
        if hits:
            sid, page, i = hits[0]
            ctx = self.docs[sid].padded[max(0, i - 160): i + len(needle) + 160]
            return {"status": "EXACT", "sid": sid, "page": page + 1, "coverage": 1.0,
                    "context": ctx.strip(), "also": [(s, p + 1) for s, p, _ in hits[1:6]]}
        compact = frag.replace(" ", "")
        if len(compact) >= 25:
            for sid, d in self.docs.items():
                p = d.compact_find(compact)
                if p >= 0:
                    return {"status": "EXACT", "sid": sid, "page": p + 1, "coverage": 1.0,
                            "context": "(matched ignoring spaces - PDF text has broken word spacing)", "also": []}
        ftoks = frag.split()
        df, n = self.doc_freq(), len(self.docs)
        uniq = {t for t in ftoks if len(t) > 2}
        scores = []
        for sid, d in self.docs.items():
            s = sum(math.log(1 + n / df[t]) for t in uniq if t in d.vocab)
            if s:
                scores.append((s, sid))
        best = {"status": "NOT_FOUND", "sid": None, "page": None, "coverage": 0.0, "context": "", "also": []}
        for _, sid in sorted(scores, reverse=True)[:top_docs]:
            d = self.docs[sid]
            toks = d.tokens
            sm = self._sm.get(sid)
            if sm is None:
                sm = self._sm[sid] = SequenceMatcher(None, [], toks, autojunk=False)
            sm.set_seq1(ftoks)
            m = sm.find_longest_match(0, len(ftoks), 0, len(toks))
            if m.size < 3:
                continue
            pad = len(ftoks) // 2 + 3
            lo = max(0, m.b - m.a - pad)
            hi = min(len(toks), m.b + (len(ftoks) - m.a) + pad)
            win = toks[lo:hi]
            cov = sum(b.size for b in SequenceMatcher(None, ftoks, win, autojunk=False).get_matching_blocks()) / len(ftoks)
            if cov > best["coverage"]:
                status = "CLOSE" if cov >= CLOSE_COV else "PARTIAL" if cov >= PARTIAL_COV else "NOT_FOUND"
                best = {"status": status, "sid": sid, "page": d.tok_page[m.b] + 1, "coverage": round(cov, 2),
                        "context": " ".join(win), "also": []}
        return best

    def find_quote(self, quote: str) -> dict:
        frags = [normalize(f) for f in re.split(r"\s*(?:\.\s?\.\s?\.|…|\[[^\]]*\])\s*", quote)]
        frags = [f for f in frags if len(f.split()) >= FRAG_MIN_TOKENS]
        if not frags:
            whole = normalize(re.sub(r"\[[^\]]*\]|…|\.\.\.", " ", quote))
            frags = [whole] if len(whole.split()) >= FRAG_MIN_TOKENS else []
        results = [{"text": f, **self.find_fragment(f)} for f in frags]
        levels = {"EXACT": 3, "CLOSE": 2, "PARTIAL": 1, "NOT_FOUND": 0}
        lv = [levels[r["status"]] for r in results] or [0]
        if min(lv) == 3:
            status = "VERIFIED"
        elif min(lv) == 2:
            status = "CLOSE"
        elif max(lv) == 0:
            status = "NOT_FOUND"
        else:
            status = "ALTERED"
        sids = [r["sid"] for r in results if r["sid"] and r["status"] != "NOT_FOUND"]
        spliced = len(set(sids)) > 1
        return {"status": status, "fragments": results, "found_sids": sorted(set(sids)), "spliced": spliced}

    # --- BM25 page search
    def search(self, query: str, top: int = 10, source_filter: str | None = None, phrase: str | None = None):
        qt = [t for t in normalize(query).split() if t not in STOPWORDS]
        if not qt:
            return []
        pages = []
        for sid, d in self.docs.items():
            if source_filter and source_filter.lower() not in sid.lower():
                continue
            for i, pn in enumerate(d.page_norm):
                if phrase and normalize(phrase) not in pn:
                    continue
                pages.append((sid, i, pn))
        if not pages:
            return []
        N = len(pages)
        tfs, lens, df = [], [], Counter()
        qs = set(qt)
        for _, _, pn in pages:
            toks = pn.split()
            c = Counter(t for t in toks if t in qs)
            tfs.append(c)
            lens.append(len(toks))
            df.update(c.keys())
        avg = sum(lens) / N or 1
        k1, b = 1.5, 0.75
        scored = []
        for (sid, i, _), c, ln in zip(pages, tfs, lens):
            if not c:
                continue
            s = 0.0
            for t in qs:
                if t in c:
                    idf = math.log(1 + (N - df[t] + 0.5) / (df[t] + 0.5))
                    s += idf * c[t] * (k1 + 1) / (c[t] + k1 * (1 - b + b * ln / avg))
            s *= 1 + 0.25 * (len([t for t in qs if t in c]) - 1)  # reward covering more query terms
            scored.append((s, sid, i))
        scored.sort(reverse=True)
        out = []
        for s, sid, i in scored[:top]:
            raw = self.docs[sid].pages_raw[i]
            low = raw.lower()
            pos = min([p for p in (low.find(t) for t in qt) if p >= 0] or [0])
            out.append({"score": round(s, 2), "sid": sid, "page": i + 1,
                        "snippet": " ".join(raw[max(0, pos - 220): pos + 380].split())})
        return out


STOPWORDS = set("""a an the and or of in on for to from by with as at is are was were be been being it its this that these
those which who whom what how why when where not no but if then than so such into over under about between among
can could may might will would should must do does did has have had their there they them our we you your i he she""".split())


# --------------------------------------------------------------------------- note audit
CITE_RE = re.compile(
    r"\b([A-ZÀ-Þ][\wÀ-ÿ'’\-]+)"
    r"(?:\s+et\s+al\.?|\s*(?:&|and)\s*[A-ZÀ-Þ][\wÀ-ÿ'’\-]+(?:\s*(?:&|and)\s*[A-ZÀ-Þ][\wÀ-ÿ'’\-]+)?)?"
    r"\s*[,(]?\s*\(?((?:19|20)\d{2})[a-z]?\b"
)
CITE_STOP = {
    "In", "The", "By", "Since", "From", "Until", "Before", "After", "During", "Box", "Gap", "Law", "Act", "Note", "See",
    "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
    "December", "Spring", "Summer", "Autumn", "Fall", "Winter", "Vol", "No", "Pp", "Python", "AAAI", "Version",
}
QUOTE_RE = re.compile(r'"([^"\n]{12,}?)"|“([^”\n]{12,}?)”')
TAG_RE = re.compile(r"\[(?:synthesis|external|unverified|ext)\]|external knowledge|external, unverified|\(external", re.I)
CLAIM_WORDS = re.compile(
    r"\b(shows?|showed|proves?|demonstrates?|evidence|always|never|all|every|systematically|causes?|leads? to|"
    r"results? in|must|clearly|undoubtedly|consistently|found that|finds?)\b", re.I)
NUM_RE = re.compile(r"(?<![\w.])\d[\d,.]*\s*(%|percent|per cent|million|billion|islands|provinces|times|x\b)?", re.I)
CERTAIN = re.compile(r"\b(clearly|always|never|proves?|undoubtedly|certainly|must|exactly|systematically|every|all)\b", re.I)
HEDGE = re.compile(r"\b(may|might|could|suggests?|likely|appears?|tends?|possibly|perhaps|arguably|partly)\b", re.I)
COUNTRIES = """Indonesia Philippines Malaysia Pakistan India Nigeria Ethiopia Sudan Kenya Tanzania Zanzibar Brazil Argentina
Mexico Canada Australia Germany Switzerland Austria Belgium Spain Italy Russia China Japan Korea Vietnam Thailand Bolivia
Colombia Peru Chile Albania Azerbaijan Mali Uganda Ghana Senegal Fiji Vanuatu Comoros Micronesia Solomon Maldives
Netherlands France Denmark Norway Sweden Finland Greece USA America Britain UK Iraq Nepal Sri Bangladesh""".split()


def vault_notes(paths: list[str] | None):
    if not paths:
        paths = [str(VAULT)]
    out = []
    for p in paths:
        p = Path(p)
        p = p if p.is_absolute() else (Path.cwd() / p)
        if p.is_dir():
            out += [f for f in sorted(p.rglob("*.md")) if not (set(f.relative_to(VAULT).parts) & VAULT_SKIP)]
        elif p.suffix == ".md" and p.exists():
            out.append(p)
        else:
            print(f"skip (not found): {p}", file=sys.stderr)
    return out


def masked_lines(text: str) -> list[str]:
    """Note lines with frontmatter, fenced code and inline code blanked (line numbers preserved)."""
    lines = text.splitlines()
    out, fence, i = [], False, 0
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() == "---":
                out = [""] * (j + 1)
                i = j + 1
                break
    for line in lines[i:]:
        if re.match(r"^(?:#\s+Bahasa Indonesia\b|<!--\s*lang:id\s*-->)", line.strip()):
            break
        if line.lstrip().startswith("```"):
            fence = not fence
            out.append("")
            continue
        out.append("" if fence else re.sub(r"`[^`]*`", " ", line))
    return out


def cites_in(s: str):
    return [(m.group(1), m.group(2)) for m in CITE_RE.finditer(s) if m.group(1) not in CITE_STOP]


def audit_note(path: Path, corpus: Corpus) -> dict:
    raw = path.read_text(encoding="utf-8")
    lines = masked_lines(raw)
    quotes, cite_mentions, claims = [], [], []
    for ln, line in enumerate(lines, 1):
        if not line.strip():
            continue
        for sur, yr in cites_in(line):
            sids, st = corpus.resolve(sur, yr)
            cite_mentions.append({"line": ln, "cite": f"{sur} {yr}", "surname": sur, "year": yr, "sids": sids, "status": st})
        for m in QUOTE_RE.finditer(line):
            q = (m.group(1) or m.group(2)).strip()
            if len(normalize(q).split()) < QUOTE_MIN_TOKENS:
                continue
            # attribution window: this line + up to 4 previous non-empty lines (stop at a heading)
            window, j, taken = [line], ln - 2, 0
            while j >= 0 and taken < 4:
                if lines[j].strip():
                    if lines[j].lstrip().startswith("#"):
                        break
                    window.append(lines[j])
                    taken += 1
                j -= 1
            near, near_alias = [], []
            for w in window:
                for c in cites_in(w):
                    if c not in near:
                        near.append(c)
                for al in corpus.aliases_in(w):
                    if al not in near_alias:
                        near_alias.append(al)
            quotes.append({"line": ln, "quote": q, "near": near, "near_alias": near_alias})
        # uncited claim heuristic
        s = line.strip()
        if s.startswith(("#", "|---", "> Source basis", "- [[", "**Foundations", "**Method", "**Application",
                         "**Integration", "**Unresolved")) or re.fullmatch(r"[-*\s]*\[\[[^\]]+\]\].*", s):
            continue
        if QUOTE_RE.search(line) or cites_in(line) or TAG_RE.search(line) or corpus.aliases_in(line):
            continue
        plain = re.sub(r"\[\[[^\]]*\]\]", " ", s)
        for sent in re.split(r"(?<=[.!?;])\s+", plain):
            body = re.sub(r"^[\s>*\-\d.|]+", "", sent)
            if len(body.split()) < 7:
                continue
            nums = [m for m in NUM_RE.finditer(body) if not re.fullmatch(r"(19|20)\d{2}", m.group(0).strip())]
            if nums or CLAIM_WORDS.search(body):
                claims.append({"line": ln, "text": trunc(body, 160)})
                break

    for q in quotes:
        res = corpus.find_quote(q["quote"])
        q.update(res)
        att_sids, att_note = set(), []
        for sur, yr in q["near"]:
            sids, st = corpus.resolve(sur, yr)
            att_sids.update(sids)
            att_note.append(f"{sur} {yr}")
        for al in q["near_alias"]:
            att_sids.update(corpus.alias_sids.get(al, ()))
            if not any(n.startswith(al + " ") for n in att_note):
                att_note.append(al)
        if res["status"] == "NOT_FOUND":
            q["attribution"] = "-"
        elif not att_note:
            q["attribution"] = "NO_CITATION_NEARBY"
        elif att_sids & set(res["found_sids"]):
            q["attribution"] = "OK"
        elif any(corpus.name_in_head(s, sur) for s in res["found_sids"] for sur in
                 [c[0] for c in q["near"]] + q["near_alias"]):
            q["attribution"] = "OK (name found in source; registry incomplete)"
        else:
            q["attribution"] = "MISATTRIBUTED"
        q["attributed_to"] = att_note

    body_text = "\n".join(lines)
    use = Counter()
    for c in cite_mentions:
        if len(c["sids"]) == 1:
            use[c["sids"][0]] += 1
    for q in quotes:
        for s in q.get("found_sids", []):
            use[s] += 1
    total_use = sum(use.values())
    countries = Counter()
    for c in COUNTRIES:
        k = len(re.findall(rf"\b{c}\w*", body_text))
        if k:
            countries[c] += k
    st = Counter(q["status"] for q in quotes)
    return {
        "path": path, "quotes": quotes, "cites": cite_mentions, "claims": claims,
        "stats": {
            "quotes": len(quotes), "verified": st["VERIFIED"], "close": st["CLOSE"], "altered": st["ALTERED"],
            "not_found": st["NOT_FOUND"],
            "misattributed": sum(1 for q in quotes if q["attribution"] == "MISATTRIBUTED"),
            "spliced": sum(1 for q in quotes if q.get("spliced")),
            "distinct_sources": len(use),
            "top_source": (corpus.short(use.most_common(1)[0][0]), round(use.most_common(1)[0][1] / total_use, 2)) if use else None,
            "unresolved_cites": sorted({c["cite"] for c in cite_mentions if c["status"] == "unresolved"}),
            "year_mismatch": sorted({c["cite"] for c in cite_mentions if c["status"] == "year-mismatch"}),
            "uncited_claims": len(claims),
            "external_markers": len(TAG_RE.findall(raw)),
            "certainty_words": len(CERTAIN.findall(body_text)), "hedge_words": len(HEDGE.findall(body_text)),
            "countries": countries.most_common(6),
        },
        "use": use,
    }


def report_md(r: dict, corpus: Corpus) -> str:
    s = r["stats"]
    name = r["path"].stem
    rel = r["path"].relative_to(VAULT).as_posix()
    out = [f"---\naudited: {date.today().isoformat()}\nnote: \"[[{rel[:-3]}]]\"\ntool: vault-research/vault_corpus.py audit\n---",
           f"# Audit - {name}\n",
           "> Automated pass. Page numbers are PDF page indices. Statuses: VERIFIED = verbatim in corpus; "
           "CLOSE = ≥85% token match (typos/OCR); ALTERED = partly matches (wording changed inside quote marks); "
           "NOT_FOUND = not in any extracted PDF.\n",
           "| Metric | Value |", "|---|---|",
           f"| Quotes checked | {s['quotes']} |",
           f"| Verified / Close | {s['verified']} / {s['close']} |",
           f"| Altered / Not found | {s['altered']} / {s['not_found']} |",
           f"| Misattributed / Spliced across sources | {s['misattributed']} / {s['spliced']} |",
           f"| Distinct corpus sources used | {s['distinct_sources']} |",
           f"| Most-used source (share) | {s['top_source'][0] + ' (' + str(int(s['top_source'][1] * 100)) + '%)' if s['top_source'] else '-'} |",
           f"| Author-year cites not in corpus | {', '.join(s['unresolved_cites']) or '-'} |",
           f"| Cites with year mismatch | {', '.join(s['year_mismatch']) or '-'} |",
           f"| Claim lines with no citation (heuristic) | {s['uncited_claims']} |",
           f"| External/unverified markers | {s['external_markers']} |",
           f"| Certainty vs hedge words | {s['certainty_words']} vs {s['hedge_words']} |",
           f"| Country mentions | {', '.join(f'{c} {k}' for c, k in s['countries']) or '-'} |", ""]
    bad = [q for q in r["quotes"] if q["status"] in ("NOT_FOUND", "ALTERED") or q["attribution"] == "MISATTRIBUTED" or q.get("spliced")]
    out.append("## Problem quotes (fix first)\n")
    if not bad:
        out.append("_None._\n")
    for q in bad:
        flags = [q["status"]] + (["MISATTRIBUTED"] if q["attribution"] == "MISATTRIBUTED" else []) + (["SPLICED"] if q.get("spliced") else [])
        out.append(f"- **L{q['line']}** `{' + '.join(flags)}` - \"{trunc(q['quote'], 160)}\"")
        out.append(f"  - attributed to: {', '.join(q['attributed_to']) or '(no citation nearby)'}")
        for f in q["fragments"]:
            if f["sid"]:
                out.append(f"  - fragment `{f['status']}` cov {f['coverage']}: best match **{corpus.short(f['sid'])}** "
                           f"(`{f['sid']}`, pdf p. {f['page']}) - source says: \"{trunc(f['context'], 220)}\"")
            else:
                out.append(f"  - fragment `NOT_FOUND`: \"{trunc(f['text'], 120)}\"")
    out.append("\n## Verified quotes\n")
    good = [q for q in r["quotes"] if q not in bad]
    if good:
        out += ["| Line | Quote | Source | pdf p. | Attribution |", "|---|---|---|---|---|"]
        for q in good:
            f = q["fragments"][0] if q["fragments"] else {}
            src = corpus.short(f["sid"]) if f.get("sid") else "-"
            out.append(f"| {q['line']} | {trunc(q['quote'], 70).replace('|', '/')} | {src} | {f.get('page', '-')} | {q['attribution']} |")
    else:
        out.append("_None._")
    out.append("\n## Author-year citations\n")
    seen = {}
    for c in r["cites"]:
        seen.setdefault(c["cite"], c)
    if seen:
        out += ["| Cite | Resolves to | Status |", "|---|---|---|"]
        for k, c in seen.items():
            res = "; ".join(f"`{x}`" for x in c["sids"][:3]) or "-"
            out.append(f"| {k} | {res} | {c['status']} |")
    out.append("\n## Claims without a citation on the same line (heuristic - review)\n")
    out += [f"- L{c['line']}: {c['text']}" for c in r["claims"][:60]] or ["_None._"]
    out.append("\n## Reviewer assessment\n\n_Not yet reviewed. Apply references/bias_checklist.md and record findings here._\n")
    return "\n".join(out)


def cmd_audit(a) -> None:
    notes = vault_notes(a.notes) if (a.notes or a.all) else []
    if not notes:
        sys.exit("give note paths/dirs, or --all")
    corpus = Corpus()
    results = []
    for p in notes:
        r = audit_note(p, corpus)
        results.append(r)
        s = r["stats"]
        print(f"{p.relative_to(VAULT)}: quotes {s['quotes']} | verified {s['verified']} close {s['close']} "
              f"altered {s['altered']} not_found {s['not_found']} misattr {s['misattributed']} | "
              f"sources {s['distinct_sources']} | unresolved cites {len(s['unresolved_cites'])} | uncited claims {s['uncited_claims']}")
        if not a.no_write:
            out = REPORTS / (p.relative_to(VAULT).with_suffix("").as_posix().replace("/", "__") + ".audit.md")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(report_md(r, corpus), encoding="utf-8")
    if a.json:
        print(json.dumps([{"note": str(r["path"].relative_to(VAULT)), **r["stats"]} for r in results], ensure_ascii=False, indent=1))
    if len(results) > 1 and not a.no_write:
        write_summary(results, corpus)


def write_summary(results, corpus: Corpus) -> None:
    used = Counter()
    for r in results:
        used.update(r["use"])
    tot = Counter()
    rows = ["| Note | Quotes | Verified | Close | Altered | Not found | Misattr. | Sources | Unresolved cites | Uncited claims |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for r in results:
        s = r["stats"]
        for k in ("quotes", "verified", "close", "altered", "not_found", "misattributed", "uncited_claims"):
            tot[k] += s[k]
        rel = r["path"].relative_to(VAULT).with_suffix("").as_posix()
        rows.append(f"| [[{rel}\\|{r['path'].stem}]] | {s['quotes']} | {s['verified']} | {s['close']} | {s['altered']} | "
                    f"{s['not_found']} | {s['misattributed']} | {s['distinct_sources']} | {len(s['unresolved_cites'])} | {s['uncited_claims']} |")
    unused = defaultdict(list)
    for sid in sorted(corpus.docs):
        if sid not in used:
            unused[sid.split("/")[0]].append(sid)
    lines = [f"# Vault audit summary - {date.today().isoformat()}\n",
             f"Quotes: **{tot['quotes']}** · verified **{tot['verified']}** · close {tot['close']} · altered **{tot['altered']}** · "
             f"not found **{tot['not_found']}** · misattributed **{tot['misattributed']}** · uncited claim lines {tot['uncited_claims']}\n",
             *rows, "", "## Most-relied-on sources\n", "| Source | Uses | File |", "|---|---|---|"]
    lines += [f"| {corpus.short(s)} | {k} | `{s}` |" for s, k in used.most_common(15)]
    lines.append(f"\n## Corpus PDFs never used by any note ({sum(len(v) for v in unused.values())}/{len(corpus.docs)})\n")
    lines.append("> Unused sources can signal selective citation. Check whether any of them qualify or contradict vault claims.\n")
    for folder, sids in sorted(unused.items()):
        lines.append(f"**{folder}/** ({len(sids)})")
        lines += [f"- {corpus.short(s)} - `{s}`" for s in sids]
        lines.append("")
    (REPORTS / "_SUMMARY.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"summary -> {(REPORTS / '_SUMMARY.md').relative_to(ROOT)}")


# --------------------------------------------------------------------------- small commands
def cmd_find(a) -> None:
    corpus = Corpus()
    r = corpus.find_quote(a.quote)
    print(f"status: {r['status']}{'  (fragments from different sources!)' if r['spliced'] else ''}")
    for f in r["fragments"]:
        print(f"- [{f['status']}] cov={f['coverage']}  {corpus.short(f['sid']) if f['sid'] else '-'}  "
              f"{f['sid'] or ''}  pdf p. {f['page'] or '-'}")
        if f["context"]:
            print(f"    source: {trunc(f['context'], 400)}")
        for s, p in f.get("also", []):
            print(f"    also in: {s} p. {p}")


def cmd_search(a) -> None:
    corpus = Corpus()
    for h in corpus.search(a.query, a.top, a.source, a.phrase):
        print(f"\n[{h['score']}] {corpus.short(h['sid'])} - {h['sid']} - pdf p. {h['page']}")
        print(f"   {trunc(h['snippet'], 600)}")


def cmd_show(a) -> None:
    rec_files = [f for f in TEXT_DIR.rglob("*.json") if a.source.lower() in f.as_posix().lower()]
    if len(rec_files) != 1:
        sys.exit("matches: " + (", ".join(str(f.relative_to(TEXT_DIR))[:-5] for f in rec_files[:20]) or "none") + " - be more specific")
    rec = load_json(rec_files[0], {})
    n = len(rec["pages"])
    for p in range(max(1, a.page - a.context), min(n, a.page + a.context) + 1):
        print(f"\n===== {rec['source']} - pdf p. {p}/{n} =====\n{rec['pages'][p - 1]}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("extract"); p.add_argument("--force", action="store_true"); p.add_argument("--workers", type=int, default=os.cpu_count() or 4); p.set_defaults(fn=cmd_extract)
    p = sub.add_parser("registry"); p.add_argument("--seed", action="store_true"); p.add_argument("--check", action="store_true"); p.add_argument("--list", action="store_true"); p.set_defaults(fn=cmd_registry)
    p = sub.add_parser("search"); p.add_argument("query"); p.add_argument("--top", type=int, default=8); p.add_argument("--source", help="substring filter on source path"); p.add_argument("--phrase", help="page must contain this exact phrase"); p.set_defaults(fn=cmd_search)
    p = sub.add_parser("find"); p.add_argument("quote"); p.set_defaults(fn=cmd_find)
    p = sub.add_parser("show"); p.add_argument("source", help="substring of source path"); p.add_argument("--page", type=int, required=True); p.add_argument("--context", type=int, default=0); p.set_defaults(fn=cmd_show)
    p = sub.add_parser("audit"); p.add_argument("notes", nargs="*"); p.add_argument("--all", action="store_true"); p.add_argument("--no-write", action="store_true"); p.add_argument("--json", action="store_true"); p.set_defaults(fn=cmd_audit)
    a = ap.parse_args()
    if a.cmd == "registry" and not (a.seed or a.check or a.list):
        a.list = True
    a.fn(a)


if __name__ == "__main__":
    main()
