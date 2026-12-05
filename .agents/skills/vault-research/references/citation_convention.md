# Citation convention for the vault

Goal: any reader can go from a sentence in a note to the exact PDF page that supports it.

## Inline

| Situation | Write |
|---|---|
| Direct quote | `"exact source words" (Simandjuntak 2018, pdf p. 3)` - verbatim, ellipsis `...` for omissions, `[word]` for insertions |
| Paraphrase of one source | `... under-allocate to archipelagic provinces (Simandjuntak 2018, pdf p. 2).` |
| Several sources agree | `(Anisyah et al. 2026, pdf p. 4; Said et al. 2020, pdf p. 1)` |
| Sources disagree | Say so: `X argues ... (A 2020, pdf p. 5), whereas B finds ... (B 2021, pdf p. 9).` |
| Your own inference from cited sources | append `[synthesis]` |
| Knowledge not from the corpus | append `[external]` and list it under `## To verify` |
| Claim with no support found | append `[unsupported]` (or remove, with user consent) |

Rules:
- Use the `short` name from `.corpus/registry.json` so the audit tool can resolve the cite.
- One citation per claim-bearing sentence; a citation at the end of a paragraph does not cover earlier sentences.
- Do not cite a source for something it only mentions in passing or attributes to someone else - cite it as `(Y 2001, cited in X 2020, pdf p. 7)`.
- Keep the source's hedging: if it says "may", the note must not say "does".
- Numbers (percentages, counts, years of events) always need a page-level cite.

## End of each note

```markdown
## Sources
- Simandjuntak 2018 - "A Special Law for Archipelagic Provinces: Is it Necessary for Kepri?" - `journals/federation/ISEAS_Perspective_2018_10@50.pdf`
- Anisyah et al. 2026 - "Fiscal Independence and Transfer Dependency..." - `journals/federation/3377-Article Text-11994-1-10-20260813.pdf`

## To verify
- [external] PuLP's default solver is CBC - check PuLP docs.
```

## Frontmatter (Obsidian properties)

```yaml
---
audit: verified        # unaudited | partial | verified
audit_date: 2026-12-05
---
```

Set `verified` only after `audit` reports 0 NOT_FOUND / ALTERED / MISATTRIBUTED / SPLICED quotes and every uncited claim line is tagged.
