---
name: vault-research
description: >-
  Corpus-grounded research for the project_frp Obsidian vault. Use when the user asks to
  audit, fact-check, verify citations, check for bias, or fix notes in obsidian_vault/, or
  to research/write/extend a vault note. Every claim must be traceable to a PDF in
  journals/ (page-level), and quotes are machine-verified against the extracted PDF text.
  Also use when the user worries that vault content is fabricated, uncited, biased, or not
  backed by the stored PDFs.
---

# Vault Research (corpus-grounded)

The vault (`obsidian_vault/`) must only assert what the local corpus (`journals/**/*.pdf`)
supports, and must say so with page-level citations. The earlier notes were produced by an
"ars-pipeline" run from `/tmp` extractions that no longer exist, so **treat every existing
note as unverified until audited**.

Tool: [vault_corpus.py](scripts/vault_corpus.py) (stdlib + `pypdf`). Run from the repo root:

```bash
python3 .agents/skills/vault-research/scripts/vault_corpus.py <cmd> ...
```

| Command | Purpose |
|---|---|
| `extract` | Per-page text of every PDF → `.corpus/text/` (incremental; reports scanned/encrypted/duplicate PDFs) |
| `registry --seed / --check / --list` | Source registry `.corpus/registry.json`: file → citation, checked against the PDF's first pages |
| `search "terms" [--source sub] [--phrase "..."]` | BM25 page search: find evidence *and counter-evidence* |
| `find "quote"` | Locate a quote: EXACT / CLOSE / PARTIAL / NOT_FOUND, with source and pdf page |
| `show <source-substring> --page N [--context 1]` | Read the raw page around a hit (always do this before relying on a quote) |
| `audit <note.md or dir> / --all` | Writes `obsidian_vault/_audit/<note>.audit.md` (+ `_SUMMARY.md` for many notes) |

Page numbers are **PDF page indices** (1-based), written `pdf p. N`.

## 0. Setup (once per session, cheap when nothing changed)

1. `extract` – must end with `status: {'ok': ...}`. Any `no_text` file is scanned and needs OCR before it
   can support claims; tell the user.
2. `registry --seed` (first time) or `registry --check`. Every entry printed is a citation the tool
   could not confirm from the PDF's first 6 pages. Fix it by opening the PDF text (`show <file> --page 1`),
   correcting `citation`, `name_tokens`, `year`, `short` in `.corpus/registry.json`, and setting
   `"verified": true`. Never invent bibliographic details: if the PDF does not state them, write
   `"identification uncertain"`.

## 1. Audit mode (user asks to verify / check bias / fact-check)

1. Run `audit --all` (or specific notes). Read `_audit/_SUMMARY.md` first, then each note report.
2. For every **problem quote** (NOT_FOUND, ALTERED, MISATTRIBUTED, SPLICED):
   - `find` it again with shorter distinctive fragments; `search` its key terms.
   - `show` the best page with `--context 1` and compare meaning, not just words.
   - Classify: *fabricated* (nothing similar in corpus), *paraphrase in quote marks*, *misattributed*
     (real text, wrong author), *spliced* (fragments from different sources/places joined), *context-flipped*
     (verbatim but the source argues the opposite, e.g. it is describing a view it rejects), or
     *extraction failure* (PDF text garbled - confirm by reading the page).
3. Even for VERIFIED quotes, spot-check context with `show` - a verbatim quote can still be misused.
4. Review **author-year cites not in corpus**: these are sources the note relies on that the user never
   stored. Either the registry lacks the name (fix registry) or the claim is external → must be tagged
   `[external]` or removed.
5. Review **claims without citation**: find support with `search`; if none exists, tag `[synthesis]`
   (author's own inference, built from cited sources) or `[unsupported]`.
6. Apply the bias checklist: [references/bias_checklist.md](references/bias_checklist.md). The
   summary's *"Corpus PDFs never used"* list is the starting point for selection-bias and counter-evidence checks.
7. Replace the report's `## Reviewer assessment` placeholder with findings (severity-ranked), then give the
   user a short summary and **ask before editing notes**.

## 2. Fix mode (user approves changes)

Follow [references/citation_convention.md](references/citation_convention.md):
- Fix or remove each problem quote; never "repair" a quote by rewording it - quote the source verbatim or paraphrase without quote marks.
- Add `(Surname Year, pdf p. N)` to every corpus-backed claim and a `## Sources` section listing the PDF paths.
- Tag `[synthesis]`, `[external]`, `[unsupported]` honestly; soften claims stronger than the source's own hedging.
- Preserve the user's structure and wikilinks; do not delete content silently - move unsupported material to a
  `## Unsupported / to verify` section if the user prefers.
- Re-run `audit` on the edited note. **Done = 0 NOT_FOUND / ALTERED / MISATTRIBUTED / SPLICED** and every
  remaining uncited claim line deliberately tagged. Set the note frontmatter `audit: verified` + date.

## 3. Research / write mode (new or extended notes)

1. Start from the corpus, not from memory: `search` 3-5 phrasings of the question, including opposing
   framings (e.g. "decentralization failure", "recentralization", "no effect").
2. Read hits with `show`; collect verbatim quotes with pdf pages via `find`.
3. Write with the citation convention; label anything from outside the corpus `[external]` and list
   it in `## To verify`.
4. Present disagreement between sources explicitly when it exists; do not choose the source that fits the thesis.
5. Run `audit` on the note before reporting done.

## Gotchas

- Fuzzy matching is token-based; CLOSE (≥0.85) usually means OCR noise or a typo - still correct the quote to the exact source text.
- Quotes shorter than 5 words are skipped (treated as terms). Paraphrases are not checked automatically - that is your job in step 1.5.
- The attribution check looks for an author-year cite on the quote's line or the 4 lines above it.
- `_audit/` lives inside the vault so the user can read reports in Obsidian; it is excluded from audits.
- `.corpus/` is a regenerable cache (gitignored). The registry inside it is the only hand-edited file - suggest committing it if the user wants it versioned.
