---
audited: 2026-12-06
note: "[[federation_study/What is Federation]]"
tool: vault-research/vault_corpus.py audit
---
# Audit - What is Federation

> Automated pass. Page numbers are PDF page indices. Statuses: VERIFIED = verbatim in corpus; CLOSE = ≥85% token match (typos/OCR); ALTERED = partly matches (wording changed inside quote marks); NOT_FOUND = not in any extracted PDF.

| Metric | Value |
|---|---|
| Quotes checked | 24 |
| Verified / Close | 23 / 0 |
| Altered / Not found | 0 / 1 |
| Misattributed / Spliced across sources | 0 / 0 |
| Distinct corpus sources used | 15 |
| Most-used source (share) | Litvack et al. 1999 (18%) |
| Author-year cites not in corpus | Dafflon 2009 |
| Cites with year mismatch | - |
| Claim lines with no citation (heuristic) | 0 |
| External/unverified markers | 4 |
| Certainty vs hedge words | 4 vs 3 |
| Country mentions | Indonesia 3, Kenya 2 |

## Problem quotes (fix first)

- **L75** `NOT_FOUND` - "The 'decentralization' that has occurred in many unitary countries is actually deconcentration, since independent local governments (which are legally accounta…"
  - attributed to: Ahmad 1998, Litvack 1999, Nellis 1983, Bird, Rondinelli, Seddon, Cheema
  - fragment `NOT_FOUND` cov 0.28: best match **USAID 2009** (`federation/usaiddemocraticdecentralizationprogramminghandbook2009_0.pdf`, pdf p. 119) - source says: "theoretical models of federalism and decentralization the current enthusiasm about decentralization is based in part on economic models that illustrate advantages from the division of political power into smaller geogra…"

## Verified quotes

| Line | Quote | Source | pdf p. | Attribution |
|---|---|---|---|---|
| 23 | federation may be chosen by a group of countries, even though it is a… | Bucovetsky 1998 | 1 | OK |
| 31 | Both federal as well as unitary states can decentralize or centralize… | Blume et al. 2008 | 7 | OK |
| 39 | federalism combines self-rule by regions with shared rule at the cent… | Papagianni 2006 | 3 | OK |
| 39 | is a special arrangement between the centre and one or two regions...… | Papagianni 2006 | 3 | OK |
| 43 | federalism is a trump wielded by local units against central units wh… | Schragger 2010 | 12 | OK |
| 51 | Decentralization can be defined as the transfer of responsibility for… | Rondinelli et al. 1983 | 17 | OK |
| 55 | Decentralization the transfer of authority and responsibility for pub… | Litvack et al. 1999 | 14 | OK |
| 61 | Political decentralization aims to give citizens and their elected re… | Litvack et al. 1999 | 14 | OK |
| 67 | the redistribution of decisionmaking authority and financial and mana… | Litvack et al. 1999 | 14 | OK |
| 68 | semi-autonomous organizations not wholly controlled by the central go… | Litvack et al. 1999 | 15 | OK |
| 69 | the transfer of authority for decisionmaking, finance, and management… | Litvack et al. 1999 | 15 | OK |
| 71 | elect their own mayors and councils, raise their own revenues, and ha… | Litvack et al. 1999 | 15 | OK |
| 71 | autonomous and independent... their [a] legal status makes them separ… | Rondinelli et al. 1983 | 28 | OK |
| 79 | There is broad consensus in the literature that fiscal decentralisati… | London et al. 2016 | 23 | OK |
| 81 | fiscal decentralisation only concerns subnational levels of governmen… | London et al. 2016 | 23 | OK |
| 87 | The most complete forms of decentralization from a government's persp… | Litvack et al. 1999 | 16 | OK |
| 95 | these concepts overlap considerably. Political, administrative, fisca… | Litvack et al. 1999 | 14 | OK |
| 99 | deconcentration, delegation, devolution, and privatization differ fun… | Faguet 2021 | 8 | OK |
| 101 | it should not, in my view, be classed as a form of decentralization | Faguet 2021 | 8 | OK |
| 101 | For [purists], decentralisation is strictly a state reform and concer… | London et al. 2016 | 21 | OK |
| 105 | fiscal decentralization is typically defined as the subnational share… | Smoke 2001 | 20 | OK |
| 117 | the basic principle of fiscal decentralization: the presumption that … | Oates 1999 | 3 | OK |
| 119 | the dangers of decentralization are highly relevant to local public s… | Arends 2020 | 4 | OK |

## Author-year citations

| Cite | Resolves to | Status |
|---|---|---|
| Nellis 1983 | `decentralizaiton/multi0page (1).pdf` | ok |
| Ahmad 1998 | `decentralizaiton/Rethinking-Decentralization-in-Developing-Countries.pdf` | ok |
| Faguet 2021 | `decentralizaiton/1744149798.pdf` | ok |
| Blume 2008 | `decentralizaiton/606641289.pdf` | ok |
| Papagianni 2006 | `decentralizaiton/121TruthsandUntruths-Federalismautonomyanddecentralization-November-2006.pdf` | ok |
| Schragger 2010 | `decentralizaiton/1837.pdf` | ok |
| Smoke 2001 | `decentralizaiton/2.pdf` | ok |
| London 2016 | `decentralizaiton/M404_unit-01_sample.pdf` | ok |
| Oates 1999 | `decentralizaiton/ALLGEMEIN-Lit-1999-Oates-An-Essay-on-Fiscal-Federalism.pdf` | ok |
| Williamson 2021 | `federation/An-Introduction-to-Decentralization-Multi-Level-Governance-and-Intergovernmental-Relations-A-Toolkit-for-Intergovernmental-Architecture-Analysis.pdf` | ok |
| Stein 2008 | `federation/Fedeeralizam-10.1.1.454.5861.pdf` | ok |
| Buchanan 1952 | `federation/buchanan1952.pdf` | ok |
| Bucovetsky 1998 | `federation/bucovetsky1998.pdf` | ok |
| Arends 2020 | `federation/s11615-020-00233-7.pdf` | ok |
| Dafflon 2009 | - | unresolved |
| Litvack 1999 | `decentralizaiton/multi-page.pdf` | ok |

## Claims without a citation on the same line (heuristic - review)

_None._

## Reviewer assessment

_Not yet reviewed. Apply references/bias_checklist.md and record findings here._
