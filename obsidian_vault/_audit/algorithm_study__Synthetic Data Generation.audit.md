---
audited: 2026-12-06
note: "[[algorithm_study/Synthetic Data Generation]]"
tool: vault-research/vault_corpus.py audit
---
# Audit - Synthetic Data Generation

> Automated pass. Page numbers are PDF page indices. Statuses: VERIFIED = verbatim in corpus; CLOSE = ≥85% token match (typos/OCR); ALTERED = partly matches (wording changed inside quote marks); NOT_FOUND = not in any extracted PDF.

| Metric | Value |
|---|---|
| Quotes checked | 4 |
| Verified / Close | 4 / 0 |
| Altered / Not found | 0 / 0 |
| Misattributed / Spliced across sources | 0 / 0 |
| Distinct corpus sources used | 8 |
| Most-used source (share) | Willigen 2023 (39%) |
| Author-year cites not in corpus | - |
| Cites with year mismatch | - |
| Claim lines with no citation (heuristic) | 0 |
| External/unverified markers | 35 |
| Certainty vs hedge words | 5 vs 0 |
| Country mentions | Netherlands 5, Indonesia 1, Pakistan 1 |

## Problem quotes (fix first)

_None._


## Verified quotes

| Line | Quote | Source | pdf p. | Attribution |
|---|---|---|---|---|
| 17 | This model with the inclusion of production lines is not earlier used… | Willigen 2023 | 27 | OK |
| 23 | Assumed is that facilities can be opened in large Dutch cities, e.g. … | Willigen 2023 | 27 | OK |
| 29 | To create the Cij and CC qr parameters the Euclidean distance is calc… | Willigen 2023 | 27 | OK |
| 62 | A sample data set will be provided with anonymised and randomised dat… | Bearman et al. 2023 | 5 | OK |

## Author-year citations

| Cite | Resolves to | Status |
|---|---|---|
| Willigen 2023 | `algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf` | ok |
| Bearman 2023 | `algorithm/300535.pdf` | ok |
| Gonçalves 2009 | `algorithm/garcmpsp.pdf` | ok |
| Yao 2023 | `algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf` | ok |
| Ling 2024 | `algorithm/05826-AAAI24.LingH.pdf` | ok |
| Anisyah 2026 | `federation/3377-Article Text-11994-1-10-20260813.pdf` | ok |
| Rijoly 2026 | `federation/When connectivity fails  climate exposure  delivered prices and poverty risk in island regions.pdf` | ok |
| Haque 2026 | `federation/P507205-d279e611-c636-411a-949c-875c1a4c8c30.pdf` | ok |

## Claims without a citation on the same line (heuristic - review)

_None._

## Reviewer assessment

_Not yet reviewed. Apply references/bias_checklist.md and record findings here._
