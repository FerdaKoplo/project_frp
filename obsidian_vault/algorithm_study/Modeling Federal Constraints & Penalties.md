---
audit: verified
audit_date: 2026-12-06
---
# Modeling Federal Constraints & Penalties

> Source basis: Israel & Lund 1999 (*J. Water Res. Plan. Manage.*, Truckee-Carson) — primary source; Trivella et al. 2021 (*TR-E* 150, soft transit-time constraints); Khasnabis & Mathew 2006 (federal 20% match + penalty method); Yao 2023 (hard/soft constraint rule); Luna Rojas & Flores de la Mota 2022 (public-sector budget constraints); Floudas & Lin 2005; AIMMS Modeling Guide (LP tricks); Open University M373 (scaling). See [[Summary of the Algorithmic Approach]].

**Constraint modelling is where politics enters the algorithm.** The federal equalization design in [[Federation Research/Translating Political Constraints to Algorithmic Rules]] must decide, for every rule, whether it is **hard** (a constraint: violates → infeasible) or **soft** (a penalty in the objective: violates → costly but allowed) [synthesis]. This note collects the corpus's constraint and penalty modelling techniques.

## The hard/soft distinction — the foundational rule

**Yao (2023, pdf p. 8)** states the translation rule for public-sector problems:

> "These requirements are classified into two categories: hard constraints and soft constraints (Babaei, Karimpour & Hadidi, 2015). Hard constraints cannot be violated to deliver a feasible solution. ... Soft constraints shall be satisfied as much as possible to ensure the quality of a timetable... Then, the hard constraints of a timetabling problem are transformed into the constraints in the mathematical integer programming model, while the soft constraints are usually embedded in the objective function in that model (MirHassani & Habibi, 2013)." (Yao 2023, pdf p. 8)

**Hard → written as constraints. Soft → moved into the objective as penalty terms** (Yao 2023, pdf p. 8). For the archipelagic transfer model this is the most consequential design decision [synthesis]:

| Federal rule | Hard or soft? | Consequence of the choice |
|---|---|---|
| Total transfer pool is fixed (budget envelope) | **Hard** | Infeasibility if need exceeds pool — reflects fixed budget ceilings [synthesis] |
| Every province receives a positive share | **Hard** | Easy to impose; ensures universal participation [synthesis] |
| Transfers ≥ own-revenue-effort floor | **Hard** | Anti-dependence rule from Ter-Minassian (1997) [synthesis] |
| Full service-cost equalization across islands | **Soft** | Hard constraint would be infeasible under a fixed pool; penalty keeps it aspirational — mirroring the affirmation vs. capacity tension in Said et al. (2020) [synthesis] |
| Connectivity investment share | **Soft** | Portfolio trade-off with resilience/protection (Rijoly et al. 2026) — must trade off, not be enforced [synthesis] |

## Soft constraints with penalty functions — the liner-shipping lesson

**Trivella et al. (2021, pdf p. 2–3)** make the case for penalty encoding over hard deadlines in distribution network design:

> "In practical contexts, however, these hard limits may fail to provide sufficient flexibility since routes with even tiny delays would be discarded." (Trivella et al. 2021, pdf p. 2)

> "we study an MCNF generalization where transit time restrictions are modeled as soft constraints, in which delays are discouraged using penalty functions of transit time. Similarly, early commodity arrivals can receive a discount in cost." (Trivella et al. 2021, pdf p. 2)

> "Ideally, we do not want to exclude a priori longer routes but instead punish them using a penalty which is a function of the delay, i.e., the extra time taken to route a commodity with respect to the target transit time established for that commodity. The larger the delay, the more costly the route will be, reflecting e.g. increased inventory costs or decreased customer satisfaction." (Trivella et al. 2021, pdf p. 3)

> "Extensive numerical experiments conducted on realistic liner shipping instances reveal that the explicit consideration of penalty functions can lead to significant cost reductions compared to hard transit time deadlines." (Trivella et al. 2021, pdf p. 2)

**Direct federal translation:** a hard-deadline formulation discards routes that miss targets slightly (Trivella et al. 2021, pdf p. 2), whereas a delay penalty in the objective keeps all provinces feasible while pushing funding toward the under-served [synthesis]. Trivella et al. (2021, pdf p. 2) measured significant cost reductions from this shift; the same structure carries the archipelagic cost-of-provision index [synthesis].

## The priority-preserving unit penalties framework

**Israel & Lund (1999, pdf p. 1)** solved a problem closely analogous to fiscal-federal design: encoding a **legal priority hierarchy** (western US water rights) into LP cost coefficients.

The governing principle:

> "The overarching principle for setting unit penalties for priority-based operations is that senior unit penalties must exceed the combined junior unit penalties for any feasible competing space-time path through the system for any unit of water potentially available at the senior location." (Israel et al. 1999, pdf p. 1)

Translation to fiscal language: **the penalty for under-serving a high-priority (high-need) jurisdiction must exceed the summed penalties for all lower-priority competitors that could take its resources** — otherwise the optimizer will rationally sacrifice the senior claim, and the priority becomes nominal [synthesis].

This is a *lexicographic-approximation* device: it makes the LP respect a hierarchy of claims without solving a sequence of problems, purely through cost coefficients [synthesis].

### The scaling danger — crucial for federal formulas

Israel & Lund (1999, pdf p. 1) also document the failure mode that fiscal formulas must avoid:

> "In simple systems with few water users, assigning unit cost coefficients that preserve priority rank may appear to be a relatively straightforward task. However, even in these simple systems, the unit cost coefficient c_k for water use k must satisfy several conditions if true system priorities are to be guaranteed under a variety of system configurations and flow conditions. Intuitive rules such as c1 << c2 << c3 may not always work. Selecting arbitrarily large values, potentially resulting in a large range in the unit cost coefficients, also may induce scaling problems in some optimization algorithms." (Israel et al. 1999, pdf p. 1)

**Warnings that map onto equalization weights:**
- Naive weight ladders (`c1 << c2 << c3`) do not always preserve priorities under varied system configurations (Israel et al. 1999, pdf p. 1).
- Arbitrarily large weights induce numerical scaling problems in optimization algorithms (Israel et al. 1999, pdf p. 1), consistent with standard LP guidance that badly scaled systems lead to poor numerical solutions (Open University M373 2002, pdf p. 9).
- The weights should be computed by a verifiable algorithm rather than hand-tuned [synthesis].

### The algorithm

Israel & Lund (1999, pdf p. 1) formulate the rule as an LP itself:

> "The algorithm is valid for any network flow or linear programming based model. The algorithm is first presented conceptually in the form of rules and then as a linear program (LP) that serves as a preprocessor to an NFP model. Following an example application to the Truckee Carson system, the formulation is then generalized based on a system connectivity matrix and vector of use priorities." (Israel et al. 1999, pdf p. 1)

**A preprocessor LP that computes the penalty coefficients for the main model** (Israel et al. 1999, pdf p. 1). For the federal application, an auxiliary LP computes defensible equalization weights from the connectivity matrix (which islands can trade with which) and the priority vector (legislated need ranking) [synthesis]. This is a **two-stage formula construction** that is fully replicable — matching Haque et al.'s (2026, pdf p. 78) rule that "any official or private citizen must be able to easily duplicate calculations" (see [[Federation Research/Translating Political Constraints to Algorithmic Rules]]).

## Penalty functions combined with genetic algorithms

**Khasnabis & Mathew (2006, pdf p. 1)** show the standard way to handle budget constraints inside a GA:

> "The constrained problem is transformed into an equivalent unconstrained one using the penalty function method and solved using genetic algorithm." (Khasnabis et al. 2006, pdf p. 1)

With the federal funding structure written into the constraint set:

> "In the US, the Federal Government provides a bulk of the capital funds needed to replace the aging transit fleet, with the requirement of a minimum matching support (usually 20%) from non-federal sources." (Khasnabis et al. 2006, pdf p. 1)

**The 20% match operates as an own-revenue-effort floor in miniature** — the anti-dependence rule from [[Federation Research/Systemic Risks & Failure Modes in Developing Federations]] (F5) modeled as a hard budget-share constraint [synthesis].

## LP tricks that implement policy patterns

From the **AIMMS (1993, pdf p. 5, 8)** — standard reformulations for policy-shaped objectives:

- **Absolute values** (fairness as deviation-minimization): "The presence of absolute values in the objective function means it is not possible to directly apply linear programming. The absolute values can be avoided by replacing each x_j and |x_j| as follows." (AIMMS 1993, pdf p. 5) — substituting `x_j = x_j^+ - x_j^-` and `|x_j| = x_j^+ + x_j^-` with `x_j^+, x_j^- >= 0` (AIMMS 1993, pdf p. 5), so minimizing absolute deviation from an equal per-capita share becomes an LP [synthesis].
- **Fractional objectives** (efficiency ratios): "In this problem the objective is the ratio of two linear terms... Such problems typically arise in financial planning models. Possible objectives include the rate of return, turnover ratios, accounting ratios and productivity ratios." (AIMMS 1993, pdf p. 8) — the Charnes-Cooper transformation converts this to an LP (AIMMS 1993, pdf p. 8), useful when the objective is spending per unit of need served rather than raw cost [synthesis].
- **Goal programming** — multiple targets with deviation penalties [external]; the many-soft-goal case for multi-objective federal planning [synthesis].

## Time-horizon constraints: discrete vs continuous time

**Floudas & Lin (2005, pdf p. 1)** classify scheduling models by time representation — "Discrete-time and continuous-time models are presented along with their strengths and limitations" — a direct analogue for multi-year budget planning: discrete budget periods versus continuous-time events [synthesis].

## Synthesis: the federal constraint catalogue

| # | Constraint/penalty | Type | Source | Encoding in the model |
|---|---|---|---|---|
| C1 | Fixed total pool | Hard | Nevat et al. 2022, pdf p. 15 (`sum_k α_k = 1`) | Budget equality constraint [synthesis] |
| C2 | Every province positive share | Hard | Bearman et al. 2023, pdf p. 4 (`sum_j X_ij = 1`) | Positivity / assignment constraints [synthesis] |
| C3 | Minimum local match (20%) | Hard | Khasnabis et al. 2006, pdf p. 1 | Share-of-budget inequality [synthesis] |
| C4 | Full cost equalization | Soft | Trivella et al. 2021, pdf p. 2–3 | Penalty term in objective [synthesis] |
| C5 | Priority hierarchy of need | Soft (via costs) | Israel et al. 1999, pdf p. 1 | Preprocessor-LP-generated weights [synthesis] |
| C6 | Connectivity/resilience portfolio balance | Soft | Rijoly et al. 2026 | Multi-objective / Pareto front [synthesis] |
| C7 | Pool growth with national revenue | Hard (structural) | [synthesis] — see Federation Research | Index-linked pool parameter [synthesis] |

**C5 is this note's core algorithmic contribution:** Israel & Lund's (1999, pdf p. 1) priority-preserving unit penalties provide a replicable, solver-safe way to encode the need hierarchy into an LP without hand-tuned weights — avoiding both the naive ladder and the scaling blow-up [synthesis].

## Related notes
- [[Federation Research/Translating Political Constraints to Algorithmic Rules]] — the political rules this note encodes
- [[Algorithmic Bottlenecks and NP]] — why soft encoding can preserve tractability
- [[Heuristics and Genetic Algorithms]] — penalty function method inside GA
- [[Federation Research/Systemic Risks & Failure Modes in Developing Federations]] — what happens when the constraint set is wrong

## Sources
- AIMMS Modeling Guide 1993 — *AIMMS Modeling Guide - Linear Programming Tricks* (Part II, Ch. 6) — `algorithm/AIMMS3OM_LinearProgrammingTricks.pdf`
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `algorithm/300535.pdf`
- Floudas et al. 2005 — *Mixed-Integer Linear Programming in Process Scheduling: Modeling, Algorithms, and Applications* — `algorithm/Mixed-Integer-Linear-Programming-in-Process-Scheduling.pdf`
- Haque et al. 2026 — *Strengthening Fiscal Federalism in Pakistan* — `federation/P507205-d279e611-c636-411a-949c-875c1a4c8c30.pdf`
- Israel et al. 1999 — *Priority Preserving Unit Penalties in Network Flow Modeling* — `algorithm/PriorityPenaltyPaper.pdf`
- Khasnabis et al. 2006 — *A Single-Stage Genetic Algorithm Model for Transit Fleet Resource Allocation* — `algorithm/w78-2006-tf144.pdf`
- Luna et al. 2022 — *A multiobjective location-allocation model for day-care facilities planning* — `algorithm/pdf.pdf`
- Nevat et al. 2022 — *Urban Climate Risk Mitigation via Optimal Spatial Resource Allocation* — `algorithm/atmosphere-13-00439-v2.pdf`
- Open University 2002 — *Linear programming – the basic ideas* (M373) — `algorithm/Linear programming – the basic ideas_m373.pdf`
- Rijoly et al. 2026 — *When connectivity fails: climate exposure, delivered prices and poverty risk in island regions* — `federation/When connectivity fails  climate exposure  delivered prices and poverty risk in island regions.pdf`
- Said et al. 2020 — *The Trade-offs Budget of Archipelagic Local Government in Indonesia* — `federation/aabfj-1066-said.pdf`
- Ter-Minassian 1997 — *Fiscal Federalism in Theory and Practice* — `federation/9781557756633-9781557756633.pdf`
- Trivella et al. 2021 — *The multi-commodity network flow problem with soft transit time constraints: Application to liner shipping* — `algorithm/1_s2.0_S1366554521001137_main.pdf`
- Yao 2023 — *A Mixed-Integer Linear Programming Model for University Course Timetabling Problems* — `algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

## To verify
- [external] Goal programming with deviation penalties as a multi-objective LP extension (not directly covered in the AIMMS excerpts in this corpus).

---

# Bahasa Indonesia

# Memodelkan Kendala & Penalti Federal

> Basis sumber: Israel & Lund 1999 (*J. Water Res. Plan. Manage.*, Truckee-Carson) — sumber utama; Trivella et al. 2021 (*TR-E* 150, kendala waktu transit lunak); Khasnabis & Mathew 2006 (dana pendamping federal 20% + metode penalti); Yao 2023 (aturan kendala keras/lunak); Luna Rojas & Flores de la Mota 2022 (kendala anggaran sektor publik); Floudas & Lin 2005; AIMMS Modeling Guide (trik LP); Open University M373 (penskalaan). Lihat [[Summary of the Algorithmic Approach]].

**Pemodelan kendala adalah titik masuknya politik ke dalam algoritma.** Rancangan pemerataan federal dalam [[Federation Research/Translating Political Constraints to Algorithmic Rules]] harus menentukan, untuk setiap aturan, apakah aturan itu bersifat **keras** (*hard*: kendala yang jika dilanggar membuat solusi tidak layak/*infeasible*) atau **lunak** (*soft*: penalti dalam fungsi objektif yang jika dilanggar menimbulkan biaya tetapi tetap diizinkan) [synthesis]. Catatan ini menghimpun teknik pemodelan kendala dan penalti dari korpus.

## Pembedaan keras/lunak — aturan dasar

**Yao (2023, pdf p. 8)** menyatakan aturan penerjemahan untuk persoalan sektor publik:

> Persyaratan tersebut diklasifikasikan ke dalam dua kategori: kendala keras dan kendala lunak (Babaei, Karimpour & Hadidi, 2015). Kendala keras tidak dapat dilanggar untuk menghasilkan solusi yang layak. ... Kendala lunak harus dipenuhi semaksimal mungkin untuk menjaga kualitas jadwal... Selanjutnya, kendala keras dari persoalan penjadwalan diubah menjadi kendala dalam model pemrograman bilangan bulat matematis, sedangkan kendala lunak biasanya disematkan ke dalam fungsi objektif pada model tersebut (MirHassani & Habibi, 2013). *(terjemahan dari Yao 2023, pdf p. 8)*

**Keras → ditulis sebagai kendala. Lunak → dipindahkan ke fungsi objektif sebagai suku penalti** (Yao 2023, pdf p. 8). Bagi model transfer negara kepulauan, ini adalah keputusan desain yang paling menentukan [synthesis]:

| Aturan federal | Keras atau lunak? | Konsekuensi pilihan |
|---|---|---|
| Total dana transfer tetap (pagu anggaran) | **Keras** | Ketidaklayakan jika kebutuhan melebihi pagu — mencerminkan batas anggaran tetap [synthesis] |
| Setiap provinsi menerima porsi positif | **Keras** | Mudah diterapkan; menjamin partisipasi menyeluruh [synthesis] |
| Transfer ≥ batas bawah upaya pendapatan sendiri | **Keras** | Aturan anti-ketergantungan dari Ter-Minassian (1997) [synthesis] |
| Pemerataan penuh biaya layanan antarpulau | **Lunak** | Kendala keras akan *infeasible* di bawah pagu tetap; penalti menjaganya tetap aspiratif — mencerminkan ketegangan afirmasi vs. kapasitas dalam Said et al. (2020) [synthesis] |
| Porsi investasi konektivitas | **Lunak** | Pertukaran (*trade-off*) portofolio dengan ketahanan/perlindungan (Rijoly et al. 2026) — harus dipertukarkan, bukan dipaksakan [synthesis] |

## Kendala lunak dengan fungsi penalti — pelajaran dari pelayaran *liner*

**Trivella et al. (2021, pdf p. 2–3)** menjelaskan alasan penggunaan pengodean penalti dibandingkan tenggat keras dalam desain jaringan distribusi:

> Dalam konteks praktis, batas-batas keras ini sering kali gagal memberikan fleksibilitas yang cukup karena rute dengan keterlambatan sekecil apa pun akan langsung disingkirkan. *(terjemahan dari Trivella et al. 2021, pdf p. 2)*

> kami mempelajari generalisasi MCNF di mana pembatasan waktu transit dimodelkan sebagai kendala lunak, dengan keterlambatan ditekan menggunakan fungsi penalti terhadap waktu transit. Demikian pula, kedatangan komoditas yang lebih awal dapat memperoleh potongan biaya. *(terjemahan dari Trivella et al. 2021, pdf p. 2)*

> Idealnya, kami tidak ingin menyingkirkan rute yang lebih panjang sejak awal, melainkan menghukumnya menggunakan penalti yang merupakan fungsi dari keterlambatan, yakni waktu tambahan yang diperlukan untuk merutekan komoditas relatif terhadap target waktu transitnya. Semakin besar keterlambatan, semakin mahal rute tersebut, mencerminkan misalnya kenaikan biaya persediaan atau penurunan kepuasan pelanggan. *(terjemahan dari Trivella et al. 2021, pdf p. 3)*

> Eksperimen numerik ekstensif pada instans pelayaran *liner* yang realistis menunjukkan bahwa pertimbangan eksplisit fungsi penalti dapat menghasilkan penghematan biaya yang signifikan dibandingkan tenggat waktu transit keras. *(terjemahan dari Trivella et al. 2021, pdf p. 2)*

**Terjemahan langsung ke konteks federal:** formulasi tenggat keras akan menyingkirkan rute yang meleset tipis dari target (Trivella et al. 2021, pdf p. 2), sedangkan penalti keterlambatan dalam fungsi objektif menjaga seluruh provinsi tetap layak sekaligus mendorong pendanaan menuju wilayah yang kurang terlayani [synthesis]. Trivella et al. (2021, pdf p. 2) mengukur pengurangan biaya yang signifikan dari perubahan ini; struktur yang sama dapat membawa indeks biaya penyediaan layanan kepulauan [synthesis].

## Kerangka penalti unit penjaga prioritas

**Israel & Lund (1999, pdf p. 1)** memecahkan persoalan yang sangat analog dengan desain fiskal-federal: mengodekan **hierarki prioritas hukum** (hak air di AS bagian barat) ke dalam koefisien biaya LP.

Prinsip utamanya:

> Prinsip menyeluruh untuk menetapkan penalti unit bagi operasi berbasis prioritas adalah bahwa penalti unit senior harus melampaui gabungan penalti unit junior untuk setiap jalur ruang-waktu yang bersaing dan layak melalui sistem bagi setiap unit air yang berpotensi tersedia di lokasi senior. *(terjemahan dari Israel et al. 1999, pdf p. 1)*

Terjemahan ke bahasa fiskal: **penalti atas kurang terlayaninya yurisdiksi berprioritas tinggi (kebutuhan tinggi) harus melampaui jumlah penalti semua pesaing berprioritas lebih rendah yang dapat menyerap sumber dayanya** — jika tidak, pengoptimal akan secara rasional mengorbankan klaim senior, dan prioritas hanya tinggal nama [synthesis].

Ini adalah perangkat *aproksimasi leksikografis*: ia membuat LP menghormati hierarki klaim tanpa memecahkan serangkaian persoalan terpisah, melainkan semata-mata melalui koefisien biaya [synthesis].

### Bahaya penskalaan — krusial bagi rumus federal

Israel & Lund (1999, pdf p. 1) juga mendokumentasikan mode kegagalan yang harus dihindari oleh rumus fiskal:

> Pada sistem sederhana dengan sedikit pengguna air, menetapkan koefisien biaya unit yang menjaga peringkat prioritas tampak sebagai tugas yang relatif mudah. Namun, bahkan pada sistem sederhana ini, koefisien biaya unit `c_k` untuk penggunaan air `k` harus memenuhi beberapa syarat agar prioritas sistem yang sejati tetap terjamin pada berbagai konfigurasi sistem dan kondisi aliran. Aturan intuitif seperti `c1 << c2 << c3` tidak selalu berhasil. Memilih nilai yang sangat besar secara sembarangan, yang berpotensi menghasilkan rentang koefisien biaya unit yang lebar, juga dapat menimbulkan masalah penskalaan pada sebagian algoritma optimasi. *(terjemahan dari Israel et al. 1999, pdf p. 1)*

**Peringatan yang berlaku langsung pada bobot pemerataan:**
- Tangga bobot naif (`c1 << c2 << c3`) tidak selalu menjaga prioritas di berbagai konfigurasi sistem (Israel et al. 1999, pdf p. 1).
- Bobot yang sangat besar secara sembarangan memicu masalah penskalaan numerik dalam algoritma optimasi (Israel et al. 1999, pdf p. 1), sejalan dengan panduan LP standar bahwa sistem berskala buruk menghasilkan solusi numerik yang buruk (Open University M373 2002, pdf p. 9).
- Bobot sebaiknya dihitung oleh algoritma yang dapat diverifikasi, bukan disetel secara manual [synthesis].

### Algoritmanya

Israel & Lund (1999, pdf p. 1) merumuskan aturan tersebut sebagai LP tersendiri:

> Algoritma ini berlaku untuk model aliran jaringan atau model berbasis pemrograman linier mana pun. Algoritma ini pertama-tama disajikan secara konseptual dalam bentuk aturan, lalu sebagai program linier (LP) yang berfungsi sebagai prapemroses bagi model NFP. Setelah contoh penerapan pada sistem Truckee Carson, formulasinya digeneralisasi berdasarkan matriks konektivitas sistem dan vektor prioritas penggunaan. *(terjemahan dari Israel et al. 1999, pdf p. 1)*

**LP prapemroses yang menghitung koefisien penalti untuk model utama** (Israel et al. 1999, pdf p. 1). Untuk aplikasi federal, sebuah LP bantu menghitung bobot pemerataan yang dapat dipertanggungjawabkan dari matriks konektivitas (pulau mana dapat bertransaksi dengan pulau mana) dan vektor prioritas (peringkat kebutuhan yang ditetapkan undang-undang) [synthesis]. Ini adalah **konstruksi rumus dua tahap** yang sepenuhnya dapat direplikasi — selaras dengan aturan Haque et al. (2026, pdf p. 78) bahwa setiap pejabat maupun warga negara biasa harus dapat menduplikasi perhitungannya dengan mudah (lihat [[Federation Research/Translating Political Constraints to Algorithmic Rules]]).

## Fungsi penalti yang dipadukan dengan algoritma genetika

**Khasnabis & Mathew (2006, pdf p. 1)** menunjukkan cara standar menangani kendala anggaran di dalam GA:

> Persoalan berkendala diubah menjadi persoalan tak berkendala yang ekuivalen menggunakan metode fungsi penalti dan diselesaikan dengan algoritma genetika. *(terjemahan dari Khasnabis et al. 2006, pdf p. 1)*

Dengan struktur pendanaan federal yang ditulis ke dalam himpunan kendala:

> Di AS, Pemerintah Federal menyediakan sebagian besar dana modal yang dibutuhkan untuk mengganti armada transit yang menua, dengan syarat dukungan dana pendamping minimum (biasanya 20%) dari sumber non-federal. *(terjemahan dari Khasnabis et al. 2006, pdf p. 1)*

**Syarat dana pendamping 20% berfungsi sebagai batas bawah upaya pendapatan sendiri dalam bentuk miniatur** — aturan anti-ketergantungan dari [[Federation Research/Systemic Risks & Failure Modes in Developing Federations]] (F5) yang dimodelkan sebagai kendala porsi anggaran keras [synthesis].

## Trik LP yang mengimplementasikan pola kebijakan

Dari **AIMMS (1993, pdf p. 5, 8)** — reformulasi standar untuk fungsi objektif berbentuk kebijakan:

- **Nilai mutlak** (keadilan sebagai minimisasi deviasi): keberadaan nilai mutlak dalam fungsi objektif membuat pemrograman linier tidak dapat diterapkan secara langsung, sehingga setiap `x_j` dan `|x_j|` diganti dengan `x_j = x_j^+ - x_j^-` dan `|x_j| = x_j^+ + x_j^-` dengan `x_j^+, x_j^- >= 0` (AIMMS 1993, pdf p. 5) — sehingga meminimalkan deviasi absolut dari porsi per kapita yang setara menjadi sebuah LP [synthesis].
- **Objektif fraksional** (rasio efisiensi): fungsi objektif berupa rasio dua suku linier yang lazim muncul dalam model perencanaan keuangan seperti tingkat pengembalian, rasio perputaran, dan rasio produktivitas (AIMMS 1993, pdf p. 8) — transformasi Charnes-Cooper mengembalikannya menjadi LP (AIMMS 1993, pdf p. 8), berguna ketika objektifnya adalah belanja per unit kebutuhan yang terlayani alih-alih biaya mentah [synthesis].
- **Goal programming** — beberapa target sekaligus dengan penalti deviasi [external]; kasus banyak-sasaran-lunak untuk perencanaan federal multi-objektif [synthesis].

## Kendala horizon waktu: waktu diskret vs. kontinu

**Floudas & Lin (2005, pdf p. 1)** mengklasifikasikan model penjadwalan berdasarkan representasi waktu — model waktu diskret dan waktu kontinu beserta kekuatan dan keterbatasannya — yang menjadi analog langsung bagi perencanaan anggaran multi-tahun: periode anggaran diskret dibandingkan peristiwa waktu kontinu [synthesis].

## Sintesis: katalog kendala federal

| # | Kendala/penalti | Jenis | Sumber | Pengodean dalam model |
|---|---|---|---|---|
| C1 | Total dana tetap | Keras | Nevat et al. 2022, pdf p. 15 (`sum_k α_k = 1`) | Kendala kesamaan anggaran [synthesis] |
| C2 | Setiap provinsi berporsi positif | Keras | Bearman et al. 2023, pdf p. 4 (`sum_j X_ij = 1`) | Kendala positivitas / penugasan [synthesis] |
| C3 | Dana pendamping lokal minimum (20%) | Keras | Khasnabis et al. 2006, pdf p. 1 | Pertidaksamaan porsi anggaran [synthesis] |
| C4 | Pemerataan biaya penuh | Lunak | Trivella et al. 2021, pdf p. 2–3 | Suku penalti dalam objektif [synthesis] |
| C5 | Hierarki prioritas kebutuhan | Lunak (melalui biaya) | Israel et al. 1999, pdf p. 1 | Bobot hasil LP prapemroses [synthesis] |
| C6 | Keseimbangan portofolio konektivitas/ketahanan | Lunak | Rijoly et al. 2026 | Multi-objektif / front Pareto [synthesis] |
| C7 | Pertumbuhan pagu bersama pendapatan nasional | Keras (struktural) | [synthesis] — lihat Federation Research | Parameter pagu terindeks [synthesis] |

**C5 merupakan kontribusi algoritmik utama catatan ini:** penalti unit penjaga prioritas dari Israel & Lund (1999, pdf p. 1) menyediakan cara yang dapat direplikasi dan aman bagi *solver* untuk mengodekan hierarki kebutuhan ke dalam LP tanpa bobot yang disetel manual — menghindari tangga bobot naif maupun ledakan penskalaan [synthesis].

## Catatan terkait
- [[Federation Research/Translating Political Constraints to Algorithmic Rules]] — aturan politik yang dikodekan catatan ini
- [[Algorithmic Bottlenecks and NP]] — mengapa pengodean lunak dapat menjaga keterpecahan (*tractability*)
- [[Heuristics and Genetic Algorithms]] — metode fungsi penalti di dalam GA
- [[Federation Research/Systemic Risks & Failure Modes in Developing Federations]] — apa yang terjadi ketika himpunan kendala keliru
