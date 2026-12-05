---
audited: 2026-12-06
note: "[[algorithm_study/What is LP, Why is That Matter]]"
tool: vault-research/vault_corpus.py audit
---
# Audit - What is LP, Why is That Matter

> Automated pass. Page numbers are PDF page indices. Statuses: VERIFIED = verbatim in corpus; CLOSE = ≥85% token match (typos/OCR); ALTERED = partly matches (wording changed inside quote marks); NOT_FOUND = not in any extracted PDF.

| Metric | Value |
|---|---|
| Quotes checked | 10 |
| Verified / Close | 10 / 0 |
| Altered / Not found | 0 / 0 |
| Misattributed / Spliced across sources | 0 / 0 |
| Distinct corpus sources used | 5 |
| Most-used source (share) | "Linear Programming" (Tutorial 1). MIT … 2013 (33%) |
| Author-year cites not in corpus | AIMMS 1993, M373 2002, MIT 2013 |
| Cites with year mismatch | - |
| Claim lines with no citation (heuristic) | 0 |
| External/unverified markers | 10 |
| Certainty vs hedge words | 1 vs 0 |
| Country mentions | - |

## Problem quotes (fix first)

_None._


## Verified quotes

| Line | Quote | Source | pdf p. | Attribution |
|---|---|---|---|---|
| 13 | Formally, we use the term 'linear programming (LP)' to refer to an op… | "Linear Programming" (Tutorial 1). MIT … 2013 | 3 | OK |
| 22 | In most problems, the decision variables are required to be nonnegati… | "Linear Programming" (Tutorial 1). MIT … 2013 | 9 | OK |
| 26 | max z = 25x + 30y s.t. 50x + 24y ≤ 2400, 30x + 33y ≤ 2100, x ≥ 0, y ≥… | "Linear Programming" (Tutorial 1). MIT … 2013 | 10 | OK |
| 32 | LP has attracted most of its attention in optimization during the las… | "Linear Programming" (Tutorial 1). MIT … 2013 | 2 | OK |
| 32 | Applicability: There are many real-world applications that can be mod… | "Linear Programming" (Tutorial 1). MIT … 2013 | 2 | OK |
| 32 | Solvability: There are theoretically and practically efficient techni… | "Linear Programming" (Tutorial 1). MIT … 2013 | 2 | OK |
| 36 | Since the fastest and most powerful solution methods are those for li… | "AIMMS Modeling Guide - Linear Programm… 1993 | 4 | OK |
| 50 | A wide range of problems can be modeled as Mixed Integer Linear Progr… | Duplicates et al. n.d. | 1 | OK (name found in source; registry incomplete) |
| 62 | a linear probabilistic constraint or a linear chance-constraint | "AIMMS Modeling Guide - Linear Programm… 1993 | 13 | OK |
| 62 | α is a specified constant fraction ( ∈ [0, 1]), typically denoting th… | "AIMMS Modeling Guide - Linear Programm… 1993 | 13 | OK |

## Author-year citations

| Cite | Resolves to | Status |
|---|---|---|
| Goemans 2015 | `algorithm/lpnotes310.pdf` | ok |
| Vielma 2015 | `algorithm/Mixed-Integer-Linear-Programming-Formulation-Techniques.pdf` | ok |
| MIT 2013 | - | unresolved |
| AIMMS 1993 | - | unresolved |
| M373 2002 | - | unresolved |

## Claims without a citation on the same line (heuristic - review)

_None._

## Reviewer assessment

_Not yet reviewed. Apply references/bias_checklist.md and record findings here._
