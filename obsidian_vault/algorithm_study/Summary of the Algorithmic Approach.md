---
audit: verified
audit_date: 2026-12-06
---
# Summary of the Algorithmic Approach

> Source basis: synthesis across the 15 sibling notes, anchored in the 42-file algorithm corpus. See [[What is Operations Research]] for discipline framing.

**The question this vault half answers:** given the archipelagic-federal problem in [[Summary]], a fixed transfer pool, heterogeneous island need, and a political demand for transparency — *what is the algorithm?* `[synthesis]`

**Answer in one paragraph.** The problem splits in two, and each half gets a different method `[synthesis]`. The **transfer computation itself is small and linear**: a five-operation vector formula over published per-province indices, solvable as an LP in milliseconds, implementable in any language, and duplicable by any citizen, which aligns with the replicability standard in fiscal-federalism design (Haque et al. 2026, pdf p. 78) `[synthesis]`. The **facility and assignment layer is combinatorial and NP-hard** (Karsten et al. 2015, pdf p. 3): which islands get facilities, and which islands are served from where — a capacitated p-median / covering MILP (Bearman et al. 2023, pdf p. 2–4), attacked with tight formulations (Vielma 2015, pdf p. 5), soft-constraint penalties (Trivella et al. 2021, pdf p. 2; Yao 2023, pdf p. 8), and, where exact solve fails, genetic algorithms (Khasnabis et al. 2006, pdf p. 2–3; Gonçalves et al. 2009, pdf p. 11). The two layers are joined by a **cost-of-provision index** that carries archipelagic geography (dispersion, connectivity, climate exposure) into both `[synthesis]`. Politics sets the objective and the hard constraints; ML estimates the indices (Nevat et al. 2022, pdf p. 4, 6); OR computes the allocation `[synthesis]`.

## The model, stated completely

Synthesizing [[federation_study/Translating Political Constraints to Algorithmic Rules]] and [[Modeling Federal Constraints & Penalties]] `[synthesis]`:

```
LAYER 1 — TRANSFER FORMULA (LP; deterministic; legislable)
  T = α · need + (1-α) · (cap_std − cap) − effort
  s.t.  Σ_i T_i = Pool  (fixed share of national revenue growth)
        T_i >= floor_i  (every province positive; anti-dependence)
        T_i <= cap_T    (cap transfer share of budget)
  need, cap, effort: published indices; weights from Israel & Lund
                     priority-preserving preprocessor LP

LAYER 2 — SERVICE SYSTEM (MILP / GA; combinatorial; NP-hard)
  min  Σ_ij c_ij X_ij + penalties(soft rules)
  s.t. assignment (2), capacity (3), predefined (4), open-before-assign (5)
       [Bearman et al. p-median constraints]
  c_ij: cost-of-provision = distance × detour × €/km + fixed
        [van Willigen cost synthesis on synthetic-but-grounded instances]
  exact: PuLP/CBC or Gurobi;   fallback: GA with penalty function
        [Khasnabis & Mathew template]
```

## How the corpus fills the design

| Design need | Corpus solution | Source |
|---|---|---|
| Model class for decisions | MILP — `"rigorousness, flexibility and extensive modeling capability"` | Floudas et al. 2005, pdf p. 1 |
| Transfer as network | min-cost flow with mass balance + bounds | Ishimatsu et al. 2013, pdf p. 6 |
| Encoding priorities | **unit-penalty preprocessor LP** (the vault's distinctive import `[synthesis]`) | Israel et al. 1999, pdf p. 1–2 |
| Hard vs soft rules | hard → constraints; soft → objective penalties | Yao 2023, pdf p. 8; Trivella et al. 2021, pdf p. 2 |
| Fairness as deviation | abs-value LP trick (`x = x⁺ − x⁻`) | AIMMS 1993, pdf p. 5 |
| Geography in the model | capacitated p-median + covering taxonomy | Bearman et al. 2023, pdf p. 2–4 |
| Instance construction | calibrated synthetic data on real geography | Willigen 2023, pdf p. 27 |
| NP-hardness fallback | GA with random keys / penalty function | Gonçalves et al. 2009, pdf p. 11; Khasnabis et al. 2006, pdf p. 1–3 |
| Solver speed via ML | RL for cut-generation stopping (up to 31% improvement) | Ling et al. 2024, pdf p. 1, 6 |
| Decentralized computation | dual decomposition — nodes optimize locally without a central coordinator | Trdlička et al. n.d., pdf p. 1, 6 |
| Open-source solver stack | PuLP + CBC inside `spopt`; 0.2 s on small instances (19 students, 38 schools) | Bearman et al. 2023, pdf p. 5 |

## The computation map

```
POLITICAL DESIGN (Federation Research)
  objective  α, hard constraints C1-C7
DATA LAYER  need / cap / effort indices
  (ML surrogates where closed form fails — Nevat et al. 2022, pdf p. 4, 6)
  (synthetic instances — Willigen 2023, pdf p. 27 method)
SOLVER LAYER
  Layer 1: LP  =>  T_i allocations        (PuLP/CBC — replicable)
  Layer 2: MILP/GA => facility plan       (CBC/Gurobi; GA fallback)
OUTPUT LAYER  JSON contract (allocations, frontier, coverage, provenance)
  (visualization — Svelte note [external])
```

## Method rules the corpus forces on the design

1. **Formulation quality is part of the science** — `"there are two aspects of an MIP formulation that usually have a strong impact ... the size and strength of the LP relaxation"` (Vielma 2015, pdf p. 5). Same system, two writings, one solves `[synthesis]`.
2. **Prefer special structure** — network algorithms `"produce an optimal solution much more quickly, with less storage ... and with virtually no round off error"` vs. general LP codes (Swanson et al. n.d., pdf p. 1). Money-flow is a network; exploit it `[synthesis]`.
3. **Soft constraints preserve tractability** — hard transit-time limits flipped polynomial MCF to NP-hard (Karsten et al. 2015, pdf p. 3); soft transit-time penalties kept it tractable in liner shipping (Trivella et al. 2021, pdf p. 2).
4. **Never hand-tune large weights** — `"intuitive rules such as c1 << c2 << c3 may not always work"` and large values `"induce scaling problems"` (Israel et al. 1999, pdf p. 1). Compute penalty/weight coefficients with the preprocessor LP (Israel et al. 1999, pdf p. 1–2).
5. **Exploit free integrality** — `"if all edge capacities ... are non-negative integers, then there exists an integral maximum flow"` (CME 305 n.d., pdf p. 4). Cast as pure flow where possible `[synthesis]`.
6. **Determinism for the legislable layer** — a transfer that changes with a random seed is a negotiation, not a law (GA stochasticity in [[Heuristics and Genetic Algorithms]]) `[synthesis]`.
7. **Synthetic instances must be documented to the constant** — e.g., detour factor 1.2 and €0.35/km in Willigen (2023, pdf p. 27), plus any fixed trip cost `[synthesis]`.

## Honest limits (carried into [[Future Model Improvements]])

- **Three corpus-absent topics**: NetworkX, Go, Svelte — implemented with external knowledge `[external]`; Go is adopted as adapter architecture (see [[Go Integration Strategy]]), Svelte as the frontend (see [[Svelte Visualization Data Contract]]); none is load-bearing in the paper's argument `[synthesis]`.
- **LSP/LSCP resolved**: the earlier disambiguation note has been remade as [[What is LP, Why is That Matter]] (Linear Programming); the lunar south pole reading (`LSP` in Ishimatsu et al. 2013, pdf p. 14) is retained as a note on corpus hygiene, not the target meaning `[synthesis]`.
- **No corpus source models fiscal-federalism design as such** — the federal translation is this vault's synthesis from penalty/constraint analogues; the Federation Research half supplies the political rules `[synthesis]`.
- **Synthetic instances test mechanism, not magnitudes** — no empirical validation of the cost-of-provision index yet ([[federation_study/Future Improvement]] Gap 4) [synthesis].

## Note map

**Foundations:** [[What is Operations Research]] · [[Mixed-Integer Linear Programming]] · [[Network Flow Algorithms]]
**Method:** [[Algorithmic Bottlenecks and NP]] · [[Modeling Federal Constraints & Penalties]] · [[Heuristics and Genetic Algorithms]]
**Application:** [[Spatial and Location-Allocation Models]] · [[Resource Allocation with PuLP]] · [[Vector Math with NumPy]] · [[Synthetic Data Generation]]
**Integration:** [[Operations Research vs Machine Learning]] · [[Graph Modeling with NetworkX]] · [[Go Integration Strategy]] · [[Svelte Visualization Data Contract]]
**Unresolved:** [[What is LP, Why is That Matter]] · [[Future Model Improvements]]

## Related notes
- [[Federation Research/Summary]] — the policy half this vault formalizes
- [[Federation Research/Translating Political Constraints to Algorithmic Rules]] — the joint synthesis point of both vaults

## Sources
- AIMMS B.V. 1993 — *AIMMS Modeling Guide - Linear Programming Tricks* — `journals/algorithm/AIMMS3OM_LinearProgrammingTricks.pdf`
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `journals/algorithm/300535.pdf`
- CME 305 n.d. — *CME 305: Discrete Mathematics and Algorithms - Lecture 3* (identification uncertain) — `journals/algorithm/3.pdf`
- Floudas et al. 2005 — *Mixed Integer Linear Programming in Process Scheduling: Modeling, Algorithms, and Applications* — `journals/algorithm/Mixed-Integer-Linear-Programming-in-Process-Scheduling.pdf`
- Gonçalves et al. 2009 — *A Genetic Algorithm for the Resource Constrained Multi-Project Scheduling Problem* — `journals/algorithm/garcmpsp.pdf`
- Haque et al. 2026 — *Strengthening Fiscal Federalism in Pakistan* — `journals/federation/P507205-d279e611-c636-411a-949c-875c1a4c8c30.pdf`
- Ishimatsu et al. 2013 — *A Generalized Multi-Commodity Network Flow Model for Space Exploration Logistics* — `journals/algorithm/ishimatsu2013.pdf`
- Israel et al. 1999 — *PRIORITY PRESERVING UNIT PENALTIES IN NETWORK FLOW MODELING* — `journals/algorithm/PriorityPenaltyPaper.pdf`
- Karsten et al. 2015 — *The time constrained multi-commodity network flow problem and its application to liner shipping network design* — `journals/algorithm/thetime.pdf`
- Khasnabis et al. 2006 — *A Single-Stage Genetic Algorithm Model for Transit Fleet Resource Allocation* — `journals/algorithm/w78-2006-tf144.pdf`
- Ling et al. 2024 — *Learning to Stop Cut Generation for Efficient Mixed-Integer Linear Programming* — `journals/algorithm/05826-AAAI24.LingH.pdf`
- Nevat et al. 2022 — *Urban Climate Risk Mitigation via Optimal Spatial Resource Allocation* — `journals/algorithm/atmosphere-13-00439-v2.pdf`
- Swanson et al. n.d. — *Education Series #4: An 'Out-of-Kilter' Network Tutorial* — `journals/algorithm/1216978.1216980.pdf`
- Trdlička et al. n.d. — *Distributed Algorithm for Energy Optimal Multi-Commodity Network Flow Routing in Sensor Networks* (identification uncertain) — `journals/algorithm/Hanzalek10_172685.pdf`
- Trivella et al. 2021 — *The multi-commodity network flow problem with soft transit time constraints: Application to liner shipping* — `journals/algorithm/1_s2.0_S1366554521001137_main.pdf`
- Vielma 2015 — *Mixed Integer Linear Programming Formulation Techniques* — `journals/algorithm/Mixed-Integer-Linear-Programming-Formulation-Techniques.pdf`
- Willigen 2023 — *The Multi-commodity Capacitated Discrete Location-allocation Model* — `journals/algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`
- Yao 2023 — *A Mixed-Integer Linear Programming Model for University Course Timetabling Problems* — `journals/algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

## To verify
- `[external]` NetworkX, Go adapter, and Svelte frontend — absent from the corpus; engineering choices outside the academic literature.

---

# Bahasa Indonesia

# Ringkasan Pendekatan Algoritmik

> Basis sumber: sintesis dari 15 catatan sejawat, berjangkar pada korpus algoritma berisi 42 berkas. Lihat [[What is Operations Research]] untuk kerangka disiplin ilmunya.

**Pertanyaan yang dijawab paruh brankas ini:** diberikan persoalan federal-kepulauan pada [[Summary]], dana transfer yang tetap, kebutuhan pulau yang heterogen, dan tuntutan politik atas transparansi — *apa algoritmanya?* `[synthesis]`

**Jawaban dalam satu paragraf.** Persoalan ini terbelah menjadi dua, dan masing-masing mendapat metode yang berbeda `[synthesis]`. **Perhitungan transfernya sendiri kecil dan linear**: formula vektor lima operasi atas indeks per provinsi yang dipublikasikan, dapat diselesaikan sebagai LP dalam hitungan milidetik, dapat diimplementasikan dalam bahasa apa pun, dan dapat diduplikasi oleh warga biasa — sejalan dengan standar replikabilitas dalam rancangan federalisme fiskal (Haque et al. 2026, pdf p. 78) `[synthesis]`. **Lapisan fasilitas dan penugasan bersifat kombinatorial dan NP-hard** (Karsten et al. 2015, pdf p. 3): pulau mana yang mendapat fasilitas, dan pulau mana yang dilayani dari mana — sebuah MILP *capacitated p-median* / *covering* (Bearman et al. 2023, pdf p. 2–4), ditangani dengan formulasi yang ketat (Vielma 2015, pdf p. 5), penalti kendala lunak (Trivella et al. 2021, pdf p. 2; Yao 2023, pdf p. 8), serta, bila penyelesaian eksak gagal, algoritma genetika (Khasnabis et al. 2006, pdf p. 2–3; Gonçalves et al. 2009, pdf p. 11). Kedua lapisan dihubungkan oleh **indeks biaya penyediaan (*cost-of-provision index*)** yang membawa geografi kepulauan (dispersi, konektivitas, paparan iklim) ke dalam keduanya `[synthesis]`. Politik menetapkan fungsi tujuan dan kendala keras; ML mengestimasi indeks (Nevat et al. 2022, pdf p. 4, 6); OR menghitung alokasinya `[synthesis]`.

## Model, dinyatakan secara lengkap

Mensintesiskan [[federation_study/Translating Political Constraints to Algorithmic Rules]] dan [[Modeling Federal Constraints & Penalties]] `[synthesis]`:

```
LAYER 1 — TRANSFER FORMULA (LP; deterministic; legislable)
  T = α · need + (1-α) · (cap_std − cap) − effort
  s.t.  Σ_i T_i = Pool  (fixed share of national revenue growth)
        T_i >= floor_i  (every province positive; anti-dependence)
        T_i <= cap_T    (cap transfer share of budget)
  need, cap, effort: published indices; weights from Israel & Lund
                     priority-preserving preprocessor LP

LAYER 2 — SERVICE SYSTEM (MILP / GA; combinatorial; NP-hard)
  min  Σ_ij c_ij X_ij + penalties(soft rules)
  s.t. assignment (2), capacity (3), predefined (4), open-before-assign (5)
       [Bearman et al. p-median constraints]
  c_ij: cost-of-provision = distance × detour × €/km + fixed
        [van Willigen cost synthesis on synthetic-but-grounded instances]
  exact: PuLP/CBC or Gurobi;   fallback: GA with penalty function
        [Khasnabis & Mathew template]
```

## Bagaimana korpus mengisi rancangan

| Kebutuhan rancangan | Solusi korpus | Sumber |
|---|---|---|
| Kelas model untuk keputusan | MILP — ketelitian, fleksibilitas, dan kapabilitas pemodelan yang luas | Floudas et al. 2005, pdf p. 1 |
| Transfer sebagai jaringan | *min-cost flow* dengan keseimbangan massa + batas | Ishimatsu et al. 2013, pdf p. 6 |
| Mengkodekan prioritas | **LP prapemroses penalti satuan** (impor khas brankas ini `[synthesis]`) | Israel et al. 1999, pdf p. 1–2 |
| Aturan keras vs. lunak | keras → kendala; lunak → penalti fungsi tujuan | Yao 2023, pdf p. 8; Trivella et al. 2021, pdf p. 2 |
| Keadilan sebagai deviasi | trik LP nilai mutlak (`x = x⁺ − x⁻`) | AIMMS Modeling Guide 1993, pdf p. 5 |
| Geografi dalam model | *capacitated p-median* + taksonomi *covering* | Bearman et al. 2023, pdf p. 2–4 |
| Konstruksi instans | data sintetis terkalibrasi pada geografi nyata | Willigen 2023, pdf p. 27 |
| Cadangan NP-hardness | GA dengan *random keys* / fungsi penalti | Gonçalves et al. 2009, pdf p. 11; Khasnabis et al. 2006, pdf p. 1–3 |
| Kecepatan *solver* via ML | RL untuk penghentian *cut-generation* (peningkatan hingga 31%) | Ling et al. 2024, pdf p. 1, 6 |
| Komputasi terdesentralisasi | dekomposisi dual — simpul mengoptimalkan secara lokal tanpa koordinator pusat | Trdlička et al. n.d., pdf p. 1, 6 |
| Tumpukan *solver* terbuka | PuLP + CBC di dalam `spopt`; 0,2 dtk pada instans kecil (19 mahasiswa, 38 sekolah) | Bearman et al. 2023, pdf p. 5 |

## Peta komputasi

```
POLITICAL DESIGN (Federation Research)
  objective  α, hard constraints C1-C7
DATA LAYER  need / cap / effort indices
  (ML surrogates where closed form fails — Nevat et al. 2022, pdf p. 4, 6)
  (synthetic instances — Willigen 2023, pdf p. 27 method)
SOLVER LAYER
  Layer 1: LP  =>  T_i allocations        (PuLP/CBC — replicable)
  Layer 2: MILP/GA => facility plan       (CBC/Gurobi; GA fallback)
OUTPUT LAYER  JSON contract (allocations, frontier, coverage, provenance)
  (visualization — Svelte note [external])
```

## Aturan metode yang dipaksakan korpus pada rancangan

1. **Kualitas formulasi adalah bagian dari sains** — terdapat dua aspek formulasi MIP yang biasanya berdampak kuat: ukuran dan kekuatan relaksasi LP *(terjemahan dari Vielma 2015, pdf p. 5)*. Sistem sama, dua penulisan, satu dapat diselesaikan `[synthesis]`.
2. **Utamakan struktur khusus** — algoritma jaringan menghasilkan solusi optimal jauh lebih cepat, dengan penyimpanan lebih kecil, dan hampir tanpa galat pembulatan dibanding kode LP umum *(terjemahan dari Swanson et al. n.d., pdf p. 1)*. Aliran uang adalah jaringan; manfaatkan itu `[synthesis]`.
3. **Kendala lunak menjaga traktabilitas** — batas waktu transit keras mengubah MCF polinomial menjadi NP-hard (Karsten et al. 2015, pdf p. 3); penalti waktu transit lunak menjaganya tetap traktabel pada pelayaran terjadwal (Trivella et al. 2021, pdf p. 2).
4. **Jangan menyetel bobot besar secara manual** — aturan intuitif seperti `c1 << c2 << c3` tidak selalu berhasil, dan nilai yang besar memicu masalah penskalaan *(terjemahan dari Israel et al. 1999, pdf p. 1)*. Hitung koefisien penalti/bobot dengan LP prapemroses (Israel et al. 1999, pdf p. 1–2).
5. **Manfaatkan integralitas gratis** — apabila seluruh kapasitas sisi bernilai bilangan bulat tak-negatif, maka terdapat aliran maksimum yang bernilai bulat *(terjemahan dari CME 305 n.d., pdf p. 4)*. Rumuskan sebagai aliran murni jika memungkinkan `[synthesis]`.
6. **Determinisme untuk lapisan yang dapat diundangkan** — transfer yang berubah mengikuti *random seed* adalah negosiasi, bukan hukum (stokastisitas GA pada [[Heuristics and Genetic Algorithms]]) `[synthesis]`.
7. **Instans sintetis harus didokumentasikan hingga konstantanya** — misalnya faktor memutar (*detour*) 1,2 dan €0,35/km pada Willigen (2023, pdf p. 27), ditambah biaya perjalanan tetap apa pun `[synthesis]`.

## Batasan yang jujur (dibawa ke [[Future Model Improvements]])

- **Tiga topik yang absen dari korpus**: NetworkX, Go, Svelte — diimplementasikan dengan pengetahuan eksternal `[external]`; Go diadopsi sebagai arsitektur adaptor (lihat [[Go Integration Strategy]]), Svelte sebagai *frontend* (lihat [[Svelte Visualization Data Contract]]); tidak satu pun menjadi penopang utama argumen makalah `[synthesis]`.
- **LSP/LSCP terselesaikan**: catatan disambiguasi sebelumnya telah dibuat ulang sebagai [[What is LP, Why is That Matter]] (*Linear Programming*); pembacaan kutub selatan bulan (`LSP` pada Ishimatsu et al. 2013, pdf p. 14) dipertahankan sebagai catatan kebersihan korpus, bukan makna target `[synthesis]`.
- **Tidak ada sumber korpus yang memodelkan rancangan federalisme fiskal secara langsung** — penerjemahan federal adalah sintesis brankas ini dari analogi penalti/kendala; paruh *Federation Research* memasok aturan politiknya `[synthesis]`.
- **Instans sintetis menguji mekanisme, bukan besaran** — belum ada validasi empiris untuk indeks biaya penyediaan ([[federation_study/Future Improvement]] Gap 4) `[synthesis]`.

## Peta catatan

**Fondasi:** [[What is Operations Research]] · [[Mixed-Integer Linear Programming]] · [[Network Flow Algorithms]]
**Metode:** [[Algorithmic Bottlenecks and NP]] · [[Modeling Federal Constraints & Penalties]] · [[Heuristics and Genetic Algorithms]]
**Aplikasi:** [[Spatial and Location-Allocation Models]] · [[Resource Allocation with PuLP]] · [[Vector Math with NumPy]] · [[Synthetic Data Generation]]
**Integrasi:** [[Operations Research vs Machine Learning]] · [[Graph Modeling with NetworkX]] · [[Go Integration Strategy]] · [[Svelte Visualization Data Contract]]
**Belum terselesaikan:** [[What is LP, Why is That Matter]] · [[Future Model Improvements]]

## Catatan terkait
- [[Federation Research/Summary]] — paruh kebijakan yang diformalkan brankas ini
- [[Federation Research/Translating Political Constraints to Algorithmic Rules]] — titik sintesis gabungan kedua brankas
