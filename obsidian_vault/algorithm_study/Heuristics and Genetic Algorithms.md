---
audit: verified
audit_date: 2026-12-06
---
# Heuristics and Genetic Algorithms

> Source basis: Gonçalves et al. 2009 (AT&T Labs, RCMPSP); Khasnabis & Mathew 2006 (transit fleet, federal funds); Sawant 2011 (SJSU, VM scheduling); Pirozmand et al. 2020 (cloud task scheduling); Yan et al. 2026 (ICIIS, water resources); Chu n.d. (regional economy GA); Juedes et al. n.d. (simulated annealing, hill-climbing, first-fit); Yao 2023 (timetabling, FICO Xpress); Floudas & Lin 2005 (MILP scheduling); Haque et al. 2026 (fiscal federalism replicability). See [[Summary of the Algorithmic Approach]].

When a combinatorial problem is NP-hard (see [[Algorithmic Bottlenecks and NP]]) and exact solvers hit runtime limits, heuristics trade guaranteed optimality for speed and feasibility [synthesis]. The genetic algorithm (GA) is the corpus's most frequently used metaheuristic [synthesis].

## The GA cycle, stated canonically

**Sawant (2011, pdf p. 20)** gives the four-step loop the corpus uses:

> "1. [Start ] produce random population of n chromosomes ... 2. [Fitness ] calculate the fitness value f(x) of every chromosome in the given population. 3. [New population ] ... 3.1.[Selection ] select two parent individuals from the population according to the fitness value. 3.2.[Crossover ] by using the crossover probability, generate the new offspring by reforming the parents. 3.3.[Mutation ] with the probability of mutation, mutate the new child at some positions." (Sawant 2011, pdf p. 20)

Every GA application in this vault adapts this loop with a domain-specific encoding and fitness function [synthesis].

## Encoding: the random-key trick

**Gonçalves et al. (2009, pdf p. 6)** (resource-constrained multi-project scheduling) use random keys — an encoding that keeps GA schedules feasible:

> "The genetic algorithm is responsible for evolving the chromosomes which represent priorities of the activities, delay times, and release dates." (Gonçalves et al. 2009, pdf p. 6)

> "The mutation procedure guarantees that, if a sufficiently large number of generations are carried out, the genetic algorithm will sample the entire hypercube and consequently find the best set of random keys." (Gonçalves et al. 2009, pdf p. 6)

Random keys map real-valued chromosomes in `[0, 1]` to schedules indirectly via a decoder (Gonçalves et al. 2009, pdf p. 6), so every chromosome decodes to a feasible solution [synthesis]. For federal planning this matters: an encoding that never produces an infeasible transfer plan avoids repair heuristics or wasted evaluations [synthesis].

## GA plus penalty functions — a close template

**Khasnabis & Mathew (2006, pdf p. 1)** is the closest corpus analogue to the federal allocation problem, combining both mechanisms:

> "The model is formulated as a non-linear optimization problem of minimizing the total weighted average remaining life of the fleet subject to the budgetary constraints. The constrained problem is transformed into an equivalent unconstrained one using the penalty function method and solved using genetic algorithm. The proposed model could act as a decision-support system for optimal resource allocation." (Khasnabis et al. 2006, pdf p. 1)

Their model also embeds a **federal funding structure**:

> "In the US, the Federal Government provides a bulk of the capital funds needed to replace the aging transit fleet, with the requirement of a minimum matching support (usually 20%) from non-federal sources." (Khasnabis et al. 2006, pdf p. 1)

**Why this is the template:** budget constraint (fixed pool), federal share plus local match (the vertical gap in [[Federation Research/Mechanisms of Federal Resource Distribution]]), penalty-function encoding of soft rules, and GA to solve (Khasnabis et al. 2006, pdf p. 1) [synthesis]. Replacing fleet remaining life with service-capacity equalization across islands yields the structural skeleton for an archipelagic planning model [synthesis].

## Multi-objective GA: handling competing goals without pre-committing weights

**Pirozmand et al. (2020, pdf p. 1)** (multi-objective hybrid GA for energy- and time-aware cloud task scheduling) and **Yan et al. (2026, pdf p. 1, 3)** (multi-objective GA for regional water resources) handle several objectives simultaneously — the algorithmic counterpart of the seven trade-offs in [[Federation Research/Tradeoff With The Federation Resources Planning]] [synthesis]. Yan et al. (2026, pdf p. 1, 3) combine the Analytic Hierarchy Process (AHP) with the entropy weight method to derive objective weights from pairwise comparisons and statistical dispersion while enforcing physical and minimum-supply constraints as hard boundaries.

## Non-GA heuristics in the corpus

**Juedes et al. (n.d., pdf p. 1, 5, 9)** evaluate classical local-search and greedy heuristics for distributed real-time resource allocation:

- **Simulated annealing** — a randomized local search that accepts worsening moves with decreasing probability (governed by temperature) to avoid getting stuck in local optima (Juedes et al. n.d., pdf p. 5).
- **Hill-climbing** — local search examining all neighbors of an initial allocation (Juedes et al. n.d., pdf p. 9).
- **First-fit** — a greedy baseline heuristic that Juedes et al. (n.d., pdf p. 1) find produces solutions of reasonable quality compared to the other tested algorithms.

**When to use which:** for a transfer formula that must be **legislable and replicable** — matching the rule in **Haque et al. (2026, pdf p. 78)** that "any official or private citizen must be able to easily duplicate calculations" (see [[Federation Research/Translating Political Constraints to Algorithmic Rules]]) — stochastic metaheuristics are a liability because they can return different answers across reruns [synthesis]. **The deterministic exact-formula branch (PuLP/CBC, polynomial LP) is the default for the transfer allocation itself; GA is reserved for the combinatorial facility-location layer [synthesis].**

## GA applications in this corpus

| Application | Encoding / fitness | Source |
|---|---|---|
| Resource-constrained multi-project scheduling (NP-hard) | Random keys for priorities, delay times, release dates | Gonçalves et al. 2009, pdf p. 6 |
| Transit fleet allocation with budget constraints | Penalty function + GA; federal 20% match | Khasnabis et al. 2006, pdf p. 1 |
| Cloud VM scheduling (tree encoding) | Tree-structured chromosomes | Sawant 2011, pdf p. 21–22 |
| Cloud task scheduling, energy-aware, NP-hard | Two-step hybrid GA + energy-conscious heuristic | Pirozmand et al. 2020, pdf p. 1 |
| Regional water resources | Improved GA + AHP + entropy weight | Yan et al. 2026, pdf p. 1, 3 |
| Regional economic resource allocation | GA on regional economic allocation efficiency | Chu n.d., pdf p. 1 |

## Why heuristics matter — and why they don't replace formulas

**The case for heuristics:** NP-hard problems scale poorly; a well-designed GA finds near-optimal solutions on instances where exact methods struggle to finish in acceptable time (Floudas et al. 2005, pdf p. 1; Gonçalves et al. 2009, pdf p. 6) [synthesis].

**The case against (for the federal transfer core):** the federal design rules — transparency, replicability, simplicity (Haque et al. 2026, pdf p. 78) — are properties of deterministic formulas, not of stochastic search [synthesis]. A transfer amount that changes with a random seed is difficult to legislate or audit [synthesis]. Computation should therefore be split into two layers [synthesis]:

- **Formula layer** (transfer amounts): deterministic, open, legislated — LP or closed form [synthesis]
- **Combinatorial layer** (facility siting, assignment): GA where NP-hardness forces it [synthesis]

That split is stated in [[Summary of the Algorithmic Approach]] and applied in [[Federation Research/Translating Political Constraints to Algorithmic Rules]].

## Related notes
- [[Algorithmic Bottlenecks and NP]] — why heuristics are needed
- [[Modeling Federal Constraints & Penalties]] — the penalty-function method
- [[Federation Research/Translating Political Constraints to Algorithmic Rules]] — where the deterministic/GA split lands in the design

## Sources
- Chu n.d. — *Analysis of Optimizing Regional Economic Resource Allocation Efficiency Using Genetic Algorithm (GA)* — `algorithm/Analysis-of-Optimizing-Regional-Economic-Resource-Allocation-Efficiency-Using-Genetic-Algorithm.pdf`
- Floudas et al. 2005 — *Mixed-Integer Linear Programming in Process Scheduling: Modeling, Algorithms, and Applications* — `algorithm/Mixed-Integer-Linear-Programming-in-Process-Scheduling.pdf`
- Gonçalves et al. 2009 — *A Genetic Algorithm for the Resource Constrained Multi-Project Scheduling Problem* — `algorithm/garcmpsp.pdf`
- Haque et al. 2026 — *Strengthening Fiscal Federalism in Pakistan* — `federation/P507205-d279e611-c636-411a-949c-875c1a4c8c30.pdf`
- Juedes et al. n.d. — *Heuristic Resource Allocation Algorithms for Maximizing Allowable Workload in Dynamic, Distributed Real-Time Systems* — `algorithm/E00-2096080927.pdf`
- Khasnabis et al. 2006 — *A Single-Stage Genetic Algorithm Model for Transit Fleet Resource Allocation* — `algorithm/w78-2006-tf144.pdf`
- Pirozmand et al. 2020 — *Multi-objective hybrid genetic algorithm for task scheduling problem in cloud computing* (received 2020, accepted 2021) — `algorithm/Pirozmand2021_Article_Multi-objectiveHybridGeneticAl.pdf`
- Sawant 2011 — *A Genetic Algorithm Scheduling Approach for Virtual Machine Resources in a Cloud Computing Environment* — `algorithm/A Genetic Algorithm Scheduling Approach for Virtual Machine Resou.pdf`
- Yan et al. 2026 — *Construction of Multi-objective Resource Optimization Model Based on Improved Genetic Algorithm: A Case Study of Regional Water Resources Management* — `algorithm/3821966.3822019.pdf`
- Yao 2023 — *A Mixed-Integer Linear Programming Model for University Course Timetabling Problems* — `algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

---

# Bahasa Indonesia

# Heuristik dan Algoritma Genetika

> Basis sumber: Gonçalves et al. 2009 (AT&T Labs, RCMPSP); Khasnabis & Mathew 2006 (armada transit, dana federal); Sawant 2011 (SJSU, penjadwalan VM); Pirozmand et al. 2020 (penjadwalan tugas *cloud*); Yan et al. 2026 (ICIIS, sumber daya air); Chu n.d. (GA ekonomi regional); Juedes et al. n.d. (*simulated annealing*, *hill-climbing*, *first-fit*); Yao 2023 (penjadwalan, FICO Xpress); Floudas & Lin 2005 (penjadwalan MILP); Haque et al. 2026 (replikabilitas federalisme fiskal). Lihat [[Summary of the Algorithmic Approach]].

Ketika persoalan kombinatorial bersifat NP-hard (lihat [[Algorithmic Bottlenecks and NP]]) dan *solver* eksak menabrak batas waktu komputasi, heuristik menukar jaminan optimalitas dengan kecepatan dan kelayakan solusi [synthesis]. Algoritma genetika (GA) merupakan metaheuristik yang paling sering digunakan dalam korpus ini [synthesis].

## Siklus GA secara kanonik

**Sawant (2011, pdf p. 20)** menyajikan siklus empat langkah yang digunakan di seluruh korpus:

> 1. [Start] hasilkan populasi acak sebanyak `n` kromosom ... 2. [Fitness] hitung nilai kebugaran `f(x)` setiap kromosom dalam populasi. 3. [New population] ... 3.1 [Selection] pilih dua individu induk dari populasi berdasarkan nilai kebugaran. 3.2 [Crossover] menggunakan probabilitas pindah silang, hasilkan keturunan baru dengan membentuk ulang induk. 3.3 [Mutation] dengan probabilitas mutasi, mutasikan anak baru pada beberapa posisi. *(terjemahan dari Sawant 2011, pdf p. 20)*

Setiap aplikasi GA dalam *vault* ini mengadaptasi siklus tersebut dengan pengodean dan fungsi kebugaran yang spesifik terhadap domainnya [synthesis].

## Pengodean: trik *random-key*

**Gonçalves et al. (2009, pdf p. 6)** (penjadwalan multi-proyek berkendala sumber daya) menggunakan *random keys* — pengodean yang menjaga jadwal GA tetap layak:

> Algoritma genetika bertugas mengevolusikan kromosom yang merepresentasikan prioritas aktivitas, waktu tunda, dan tanggal rilis. *(terjemahan dari Gonçalves et al. 2009, pdf p. 6)*

> Prosedur mutasi menjamin bahwa, apabila jumlah generasi yang dijalankan cukup besar, algoritma genetika akan mengambil sampel seluruh hiperkubus dan karenanya menemukan himpunan *random keys* terbaik. *(terjemahan dari Gonçalves et al. 2009, pdf p. 6)*

*Random keys* memetakan kromosom bernilai riil pada `[0, 1]` ke jadwal secara tidak langsung melalui dekoder (Gonçalves et al. 2009, pdf p. 6), sehingga setiap kromosom terdekode menjadi solusi yang layak [synthesis]. Bagi perencanaan federal, hal ini penting: pengodean yang tidak pernah menghasilkan rencana transfer yang *infeasible* menghindari heuristik perbaikan maupun evaluasi yang terbuang [synthesis].

## GA plus fungsi penalti — templat terdekat

**Khasnabis & Mathew (2006, pdf p. 1)** merupakan analog terdekat dalam korpus untuk persoalan alokasi federal karena menggabungkan kedua mekanisme tersebut:

> Model dirumuskan sebagai persoalan optimasi non-linier untuk meminimalkan total rata-rata tertimbang sisa umur armada dengan kendala anggaran. Persoalan berkendala diubah menjadi persoalan tak berkendala yang ekuivalen menggunakan metode fungsi penalti dan diselesaikan dengan algoritma genetika. Model yang diusulkan dapat berperan sebagai sistem pendukung keputusan untuk alokasi sumber daya yang optimal. *(terjemahan dari Khasnabis et al. 2006, pdf p. 1)*

Model mereka juga menyematkan **struktur pendanaan federal**:

> Di AS, Pemerintah Federal menyediakan sebagian besar dana modal yang dibutuhkan untuk mengganti armada transit yang menua, dengan syarat dukungan dana pendamping minimum (biasanya 20%) dari sumber non-federal. *(terjemahan dari Khasnabis et al. 2006, pdf p. 1)*

**Mengapa ini menjadi templat:** kendala anggaran (pagu tetap), porsi federal ditambah dana pendamping daerah (celah vertikal dalam [[Federation Research/Mechanisms of Federal Resource Distribution]]), pengodean fungsi penalti untuk aturan lunak, dan GA untuk menyelesaikannya (Khasnabis et al. 2006, pdf p. 1) [synthesis]. Mengganti sisa umur armada dengan pemerataan kapasitas layanan antarpulau menghasilkan kerangka struktural bagi model perencanaan kepulauan [synthesis].

## GA multi-objektif: menangani tujuan yang bersaing tanpa mengunci bobot sejak awal

**Pirozmand et al. (2020, pdf p. 1)** (GA hibrida multi-objektif untuk penjadwalan tugas *cloud* yang sadar energi dan waktu) dan **Yan et al. (2026, pdf p. 1, 3)** (GA multi-objektif untuk sumber daya air regional) menangani beberapa fungsi objektif secara bersamaan — padanan algoritmik dari tujuh pertukaran (*trade-off*) dalam [[Federation Research/Tradeoff With The Federation Resources Planning]] [synthesis]. Yan et al. (2026, pdf p. 1, 3) memadukan *Analytic Hierarchy Process* (AHP) dengan metode bobot entropi untuk menurunkan bobot objektif dari perbandingan berpasangan dan dispersi statistik sambil menegakkan kendala fisik dan pasokan minimum sebagai batas keras.

## Heuristik non-GA dalam korpus

**Juedes et al. (n.d., pdf p. 1, 5, 9)** mengevaluasi heuristik pencarian lokal klasik dan serakah (*greedy*) untuk alokasi sumber daya *real-time* terdistribusi:

- **Simulated annealing** — pencarian lokal teracak yang menerima langkah yang memperburuk solusi dengan probabilitas menurun (diatur oleh suhu) agar tidak terjebak di optimum lokal (Juedes et al. n.d., pdf p. 5).
- **Hill-climbing** — pencarian lokal yang memeriksa seluruh tetangga dari alokasi awal (Juedes et al. n.d., pdf p. 9).
- **First-fit** — heuristik dasar serakah (*greedy*) yang menurut Juedes et al. (n.d., pdf p. 1) menghasilkan solusi dengan kualitas yang wajar dibandingkan algoritma lain yang diuji.

**Kapan memakai yang mana:** untuk rumus transfer yang harus **dapat diundangkan dan direplikasi** — sesuai aturan dalam **Haque et al. (2026, pdf p. 78)** bahwa setiap pejabat maupun warga negara biasa harus dapat menduplikasi perhitungannya dengan mudah (lihat [[Federation Research/Translating Political Constraints to Algorithmic Rules]]) — metaheuristik stokastik menjadi kelemahan karena dapat menghasilkan jawaban berbeda ketika dijalankan ulang [synthesis]. **Cabang rumus eksak deterministik (PuLP/CBC, LP polinomial) menjadi bawaan untuk alokasi transfer itu sendiri; GA dicadangkan untuk lapisan penempatan fasilitas kombinatorial [synthesis].**

## Aplikasi GA dalam korpus ini

| Aplikasi | Pengodean / kebugaran | Sumber |
|---|---|---|
| Penjadwalan multi-proyek berkendala sumber daya (NP-hard) | *Random keys* untuk prioritas, waktu tunda, tanggal rilis | Gonçalves et al. 2009, pdf p. 6 |
| Alokasi armada transit dengan kendala anggaran | Fungsi penalti + GA; dana pendamping federal 20% | Khasnabis et al. 2006, pdf p. 1 |
| Penjadwalan VM *cloud* (pengodean pohon) | Kromosom berstruktur pohon | Sawant 2011, pdf p. 21–22 |
| Penjadwalan tugas *cloud*, sadar energi, NP-hard | GA hibrida dua tahap + heuristik sadar energi | Pirozmand et al. 2020, pdf p. 1 |
| Sumber daya air regional | GA yang ditingkatkan + AHP + bobot entropi | Yan et al. 2026, pdf p. 1, 3 |
| Alokasi sumber daya ekonomi regional | GA pada efisiensi alokasi ekonomi regional | Chu n.d., pdf p. 1 |

## Mengapa heuristik penting — dan mengapa tidak menggantikan rumus

**Argumen pendukung heuristik:** persoalan NP-hard membesar dengan buruk; GA yang dirancang baik menemukan solusi mendekati optimal pada instans di mana metode eksak kesulitan selesai dalam waktu yang dapat diterima (Floudas et al. 2005, pdf p. 1; Gonçalves et al. 2009, pdf p. 6) [synthesis].

**Argumen penolak (untuk inti transfer federal):** aturan desain federal — transparansi, replikabilitas, kesederhanaan (Haque et al. 2026, pdf p. 78) — adalah sifat rumus deterministik, bukan pencarian stokastik [synthesis]. Besaran transfer yang berubah mengikuti *random seed* sulit diundangkan maupun diaudit [synthesis]. Karena itu, komputasi sebaiknya dipisah menjadi dua lapisan [synthesis]:

- **Lapisan rumus** (besaran transfer): deterministik, terbuka, diundangkan — LP atau bentuk tertutup [synthesis]
- **Lapisan kombinatorial** (penempatan fasilitas, penugasan): GA ketika sifat NP-hard memaksanya [synthesis]

Pemisahan tersebut dinyatakan dalam [[Summary of the Algorithmic Approach]] dan diterapkan dalam [[Federation Research/Translating Political Constraints to Algorithmic Rules]].

## Catatan terkait
- [[Algorithmic Bottlenecks and NP]] — mengapa heuristik diperlukan
- [[Modeling Federal Constraints & Penalties]] — metode fungsi penalti
- [[Federation Research/Translating Political Constraints to Algorithmic Rules]] — letak pemisahan deterministik/GA dalam desain
