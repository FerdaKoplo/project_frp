---
audit: verified
audit_date: 2026-12-06
---
# Operations Research vs Machine Learning

> Source basis: Ling et al. 2024 (AAAI-24, HYGRO) — strongest ML+OR piece; Nevat et al. 2022 (*Atmosphere* 13, surrogate models); Doostmohammadian et al. 2024 (arXiv survey, distributed MAS allocation); Yao 2023 (real vs simulated data validation); Ishimatsu et al. 2013 (LP optimality guarantee); Trdlička et al. n.d. (distributed MCNF routing). See [[Summary of the Algorithmic Approach]].

**The two cultures.** OR starts from a stated model (variables, objective, constraints) and computes an optimal decision, whereas ML starts from data and learns a predictive mapping `[synthesis]`. The corpus contains no essay contrasting them directly, but it contains **four working integrations** showing what each side contributes `[synthesis]`.

## The contrast the corpus actually draws

| | OR (optimization) | ML (learning) |
|---|---|---|
| Output | A decision (optimal allocation) (Ishimatsu et al. 2013, pdf p. 11) | A prediction or learned policy (Ling et al. 2024, pdf p. 1) |
| Guarantee | Optimality, provable: `"if solved, the solution is guaranteed to be optimal"` (Ishimatsu et al. 2013, pdf p. 11) | Statistical performance on test benchmarks — no global optimality guarantee `[synthesis]` |
| Demands | Model must be written down (objective, constraints known) (Yao 2023, pdf p. 8) | Data must exist; intractable physics/relations can be approximated via surrogate models (Nevat et al. 2022, pdf p. 4) |
| Failure mode | Intractable (NP-hard — see [[Algorithmic Bottlenecks and NP]]) `[synthesis]` | Sensitivity to out-of-distribution inputs or neglected dynamic patterns `[synthesis]` |
| Corpus instances | LP/MILP transfer and location models (Ishimatsu et al. 2013, pdf p. 11; Willigen 2023, pdf p. 27) | Cut-stop policy (Ling et al. 2024, pdf p. 1); surrogate models (Nevat et al. 2022, pdf p. 4); multi-agent allocation (Doostmohammadian et al. 2024, pdf p. 1) |

**The division of labour for the archipelagic model:** OR computes the allocation given the need index; ML **estimates the need index** from data and **tunes solver internals**; neither replaces the other `[synthesis]`.

## Integration 1: ML inside the solver (HYGRO)

**Ling et al. (2024, pdf p. 1)** use reinforcement learning to decide when to stop cut generation in branch-and-cut:

> "Cutting planes (cuts) play an important role in solving mixed-integer linear programs (MILPs), as they significantly tighten the dual bounds and improve the solving performance. A key problem for cuts is when to stop cuts generation, which is important for the efficiency of solving MILPs. However, many modern MILP solvers employ hard-coded heuristics to tackle this problem, which tends to neglect underlying patterns among MILPs from certain applications." (Ling et al. 2024, pdf p. 1)

> "Recently, using machine learning (ML) to improve the cutting plane method in modern MILP solvers has been an active topic of significant interest." (Ling et al. 2024, pdf p. 1)

> "we formulate the cuts generation stopping problem as a reinforcement learning problem and propose a novel hybrid graph representation model (HYGRO) to learn effective stopping strategies." (Ling et al. 2024, pdf p. 1)

Incorporated into the open-source solver SCIP, HYGRO `"achieving up to 31% improvement, on six challenging MILP problem benchmarks compared to eight competitive baselines"` (Ling et al. 2024, pdf p. 2).

**Lesson:** ML does not replace the exact solver — it **makes it faster** (Ling et al. 2024, pdf p. 2). The optimality guarantee is preserved by keeping the solver in charge; ML only picks a stopping point `[synthesis]`. For a public transfer formula this is the acceptable kind of ML use: **the output is still computed by a verifiable algorithm** `[synthesis]`.

## Integration 2: ML as a surrogate for an intractable model

**Nevat et al. (2022, pdf p. 4)** need closed-form equations to make their spatial allocation framework tractable, so they replace the underlying physics with a learned model:

> "In order to be able to develop such a tractable mathematical framework for resource allocation, we need to be able to express the OTC equations in closed form. This can be obtained by using a machine learning technique known as surrogate models. Surrogate models refers to a model of a model; that is, instead of using the original model, we replace it by a simpler and mathematically tractable one." (Nevat et al. 2022, pdf p. 4)

**Lesson:** when the true model (e.g. a climate-exposure response surface) cannot be written as closed-form constraints, learn a tractable surrogate and optimize over **that** (Nevat et al. 2022, pdf p. 4). This is the credible route for the climate layer of the archipelagic model (Rijoly et al. 2026's connectivity/agglomeration channels — [[Federation Research/Tradeoff With The Federation Resources Planning]]), where the underlying relationships are empirical rather than axiomatic `[synthesis]`.

## Integration 3: Learning + distributed optimization in multi-agent systems

**Doostmohammadian et al. (2024, pdf p. 11)** survey distributed resource allocation over multi-agent systems, where the optimization is convex and agents reach the optimum via consensus/dual methods:

> "For convex objective functions, it is proved that the optimal solution x* = [x*_1; ...; x*_n] to problem (2) satisfies ... with 1_n representing the vector of all 1s ... This directly follows from the well-known Karush-Kahn-Tucker (KKT) condition and the method of Lagrange multipliers." (Doostmohammadian et al. 2024, pdf p. 11)

**Lesson:** distributed optimization keeps exactness while removing the central node — cf. Trdlička et al. (n.d., pdf p. 1) on distributed MCNF routing where `"each node only needs to know the flow which it is supposed to send or receive"` (Trdlička et al. n.d., pdf p. 1). In federal terms: **provinces can compute their own optimal local plans given shadow prices (dual variables) broadcast by the centre** — the LP dual is the theoretical basis for decentralized-but-coordinated planning `[synthesis]`. (The related corpus RL papers — UAV allocation, weapon-target assignment, smart-grid MAS — are telecom/control applications with no LP formulation; they show learning-based allocation exists but are not used as methodological sources here `[synthesis]`.)

## Integration 4: Data validation discipline

**Yao (2023, pdf p. 8)** states the standard the field expects:

> "validated in optimization solvers with either real-world data or simulated data" (Yao 2023, pdf p. 8)

**Lesson:** OR and ML share the same empirical discipline — a model is only trusted after it runs on real or honestly-synthesized instances ([[Synthetic Data Generation]]) `[synthesis]`.

## The synthesis rule for this vault `[synthesis]`

```
   political design                data layer                solver layer
  (Federation Research)  →  (ML: need/cost estimation)  →  (OR: LP/MILP allocation)
                              surrogate models              PuLP/CBC, Gurobi
                              (Nevat et al. 2022)          (Bearman et al.; Willigen)
                                                                      ↑
                                              ML inside solver (Ling et al. 2024)
```

1. **Politics sets the objective and the hard constraints** — [[Federation Research/Translating Political Constraints to Algorithmic Rules]] `[synthesis]`
2. **ML estimates the inputs** (cost-of-provision index, climate exposure) via surrogate models (Nevat et al. 2022, pdf p. 4) `[synthesis]`
3. **OR computes the allocation** — guaranteeing feasibility and optimality *given the estimates* (Ishimatsu et al. 2013, pdf p. 11) `[synthesis]`
4. **ML optionally tunes solver behaviour** (Ling et al. 2024, pdf p. 2) — transparent, performance-only role `[synthesis]`

**The honesty point:** because the final allocation is an LP output, it remains **replicable** — rerunning with the same inputs reproduces the result (unlike a stochastic GA policy, cf. [[Heuristics and Genetic Algorithms]]) `[synthesis]`. That distinction carries the paper's transparency claim (Haque et al. 2026, pdf p. 78).

## Related notes
- [[Algorithmic Bottlenecks and NP]] — what ML inside solvers is attacking
- [[Mixed-Integer Linear Programming]] — the solver pipeline ML is improving
- [[Synthetic Data Generation]] — shared empirical discipline
- [[Federation Research/Translating Political Constraints to Algorithmic Rules]] — the politics-to-model chain

## Sources
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `algorithm/300535.pdf`
- Doostmohammadian et al. 2024 — *Survey of Distributed Algorithms for Resource Allocation over Multi-Agent Systems* — `algorithm/2401.15607v1.pdf`
- Haque et al. 2026 — *Strengthening Fiscal Federalism in Pakistan* — `federation/P507205-d279e611-c636-411a-949c-875c1a4c8c30.pdf`
- Ishimatsu et al. 2013 — *A Generalized Multi-Commodity Network Flow Model for Space Exploration Logistics* — `algorithm/ishimatsu2013.pdf`
- Ling et al. 2024 — *Learning to Stop Cut Generation for Efficient Mixed-Integer Linear Programming* — `algorithm/05826-AAAI24.LingH.pdf`
- Nevat et al. 2022 — *Urban Climate Risk Mitigation via Optimal Spatial Resource Allocation* — `algorithm/atmosphere-13-00439-v2.pdf`
- Rijoly et al. 2026 — *When connectivity fails: climate exposure, delivered prices and poverty risk in island regions* — `federation/When connectivity fails  climate exposure  delivered prices and poverty risk in island regions.pdf`
- Trdlička et al. n.d. — *Distributed Algorithm for Energy Optimal Multi-Commodity Network Flow Routing in Sensor Networks* — `algorithm/Hanzalek10_172685.pdf`
- Willigen 2023 — *The Multi-commodity Capacitated Discrete Location-allocation Model* — `algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`
- Yao 2023 — *A Mixed-Integer Linear Programming Model for University Course Timetabling Problems* — `algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

---

# Bahasa Indonesia

# Riset Operasi vs Pembelajaran Mesin

> Basis sumber: Ling et al. 2024 (AAAI-24, HYGRO) — rujukan terkuat ML+OR; Nevat et al. 2022 (*Atmosphere* 13, model surogat); Doostmohammadian et al. 2024 (survei arXiv, alokasi terdistribusi multi-agen); Yao 2023 (standar validasi data nyata vs simulasi); Ishimatsu et al. 2013 (jaminan optimalitas LP); Trdlička et al. n.d. (perutean MCNF terdistribusi). Lihat [[Summary of the Algorithmic Approach]].

**Dua budaya.** Riset Operasi (OR) berangkat dari model yang dinyatakan secara eksplisit (variabel, fungsi objektif, kendala) dan menghitung keputusan optimal, sedangkan Pembelajaran Mesin (ML) berangkat dari data dan mempelajari pemetaan prediktif `[synthesis]`. Korpus ini tidak memuat esai pembanding keduanya secara langsung, tetapi memuat **empat integrasi nyata** yang menunjukkan kontribusi masing-masing `[synthesis]`.

## Pembedaan yang ditarik korpus

| | OR (optimasi) | ML (pembelajaran) |
|---|---|---|
| Keluaran | Keputusan (alokasi optimal) (Ishimatsu et al. 2013, pdf p. 11) | Prediksi atau kebijakan terlatih (Ling et al. 2024, pdf p. 1) |
| Jaminan | Optimalitas yang dapat dibuktikan: jika terselesaikan, solusinya dijamin optimal (Ishimatsu et al. 2013, pdf p. 11) | Kinerja statistik pada tolok ukur uji — tanpa jaminan optimalitas global `[synthesis]` |
| Kebutuhan | Model harus dituliskan (objektif dan kendala diketahui) (Yao 2023, pdf p. 8) | Data harus tersedia; relasi fisika yang tak tertangani dapat didekati lewat model surogat (Nevat et al. 2022, pdf p. 4) |
| Mode kegagalan | Tak tertangani (*NP-hard* — lihat [[Algorithmic Bottlenecks and NP]]) `[synthesis]` | Sensitif terhadap masukan di luar distribusi atau pola dinamis yang terabaikan `[synthesis]` |
| Contoh di korpus | Model transfer dan lokasi LP/MILP (Ishimatsu et al. 2013, pdf p. 11; Willigen 2023, pdf p. 27) | Kebijakan penghentian *cut* (Ling et al. 2024, pdf p. 1); model surogat (Nevat et al. 2022, pdf p. 4); alokasi multi-agen (Doostmohammadian et al. 2024, pdf p. 1) |

**Pembagian kerja untuk model kepulauan:** OR menghitung alokasi berdasarkan indeks kebutuhan; ML **mengestimasi indeks kebutuhan** dari data dan **menyetel internal *solver***; keduanya tidak saling menggantikan `[synthesis]`.

## Integrasi 1: ML di dalam *solver* (HYGRO)

**Ling et al. (2024, pdf p. 1)** menggunakan *reinforcement learning* untuk memutuskan kapan menghentikan pembangkitan *cutting plane* dalam *branch-and-cut*:

> *Cutting planes* (*cuts*) berperan penting dalam menyelesaikan program linear bilangan bulat campuran (MILP), karena secara signifikan memperketat batas dual dan meningkatkan kinerja penyelesaian. Masalah utama pada *cuts* adalah kapan menghentikan pembangkitan *cuts*, yang penting bagi efisiensi penyelesaian MILP. Namun, banyak *solver* MILP modern memakai heuristik tetap (*hard-coded*), yang cenderung mengabaikan pola mendasar di antara MILP dari aplikasi tertentu. *(terjemahan dari Ling et al. 2024, pdf p. 1)*

> Akhir-akhir ini, penggunaan *machine learning* (ML) untuk memperbaiki metode *cutting plane* pada *solver* MILP modern menjadi topik aktif yang sangat diminati. *(terjemahan dari Ling et al. 2024, pdf p. 1)*

> Kami memformulasikan masalah penghentian pembangkitan *cuts* sebagai masalah *reinforcement learning* dan mengusulkan model representasi graf hibrida baru (HYGRO) untuk mempelajari strategi penghentian yang efektif. *(terjemahan dari Ling et al. 2024, pdf p. 1)*

Diintegrasikan ke dalam *solver* sumber terbuka SCIP, HYGRO mencapai peningkatan hingga 31% pada enam tolok ukur MILP yang menantang dibandingkan delapan *baseline* kompetitif (Ling et al. 2024, pdf p. 2).

**Pelajaran:** ML tidak menggantikan *solver* eksak — ML **membuatnya lebih cepat** (Ling et al. 2024, pdf p. 2). Jaminan optimalitas tetap terjaga karena *solver* tetap memegang kendali; ML hanya memilih titik berhenti `[synthesis]`. Untuk rumus transfer publik, inilah penggunaan ML yang dapat diterima: **keluarannya tetap dihitung oleh algoritma yang dapat diverifikasi** `[synthesis]`.

## Integrasi 2: ML sebagai surogat untuk model yang tak tertangani

**Nevat et al. (2022, pdf p. 4)** memerlukan persamaan bentuk tertutup agar kerangka alokasi spasialnya dapat ditangani secara matematis, sehingga mereka mengganti model fisika aslinya dengan model terlatih:

> Agar dapat mengembangkan kerangka matematis yang tertangani untuk alokasi sumber daya, kita perlu menyatakan persamaan OTC dalam bentuk tertutup. Hal ini dapat diperoleh dengan teknik *machine learning* yang dikenal sebagai model surogat. Model surogat merujuk pada model dari sebuah model; artinya, alih-alih memakai model asli, kita menggantinya dengan model yang lebih sederhana dan tertangani secara matematis. *(terjemahan dari Nevat et al. 2022, pdf p. 4)*

**Pelajaran:** ketika model sejati (misalnya permukaan respons paparan iklim) tidak dapat ditulis sebagai kendala bentuk tertutup, latihlah surogat yang tertangani lalu optimalkan di atasnya (Nevat et al. 2022, pdf p. 4). Ini adalah jalur yang kredibel untuk lapisan iklim dalam model kepulauan (jalur konektivitas/aglomerasi Rijoly et al. 2026 — [[Federation Research/Tradeoff With The Federation Resources Planning]]), tempat hubungan dasarnya bersifat empiris, bukan aksiomatis `[synthesis]`.

## Integrasi 3: Pembelajaran + optimasi terdistribusi dalam sistem multi-agen

**Doostmohammadian et al. (2024, pdf p. 11)** meninjau alokasi sumber daya terdistribusi pada sistem multi-agen, di mana optimasinya bersifat konveks dan agen mencapai optimum melalui metode konsensus/dual:

> Untuk fungsi objektif konveks, terbukti bahwa solusi optimal `x* = [x*_1; ...; x*_n]` untuk masalah (2) memenuhi ... dengan `1_n` menyatakan vektor yang seluruh elemennya 1 ... Hal ini langsung mengikuti kondisi Karush-Kuhn-Tucker (KKT) yang terkenal dan metode pengali Lagrange. *(terjemahan dari Doostmohammadian et al. 2024, pdf p. 11)*

**Pelajaran:** optimasi terdistribusi menjaga keakuratan sekaligus menghilangkan simpul pusat — bandingkan dengan Trdlička et al. (n.d., pdf p. 1) pada perutean MCNF terdistribusi di mana setiap simpul hanya perlu mengetahui aliran yang harus dikirim atau diterimanya (Trdlička et al. n.d., pdf p. 1). Dalam istilah federal: **provinsi dapat menghitung rencana lokal optimalnya sendiri berdasarkan harga bayangan (*shadow prices* / variabel dual) yang disiarkan pusat** — dual LP adalah dasar teoretis bagi perencanaan terdesentralisasi namun terkoordinasi `[synthesis]`. (Makalah RL lain di korpus — alokasi UAV, penugasan senjata-target, MAS jaringan listrik pintar — adalah aplikasi telekomunikasi/kontrol tanpa formulasi LP; makalah tersebut menunjukkan adanya alokasi berbasis pembelajaran, tetapi tidak dijadikan sumber metodologis di sini `[synthesis]`.)

## Integrasi 4: Disiplin validasi data

**Yao (2023, pdf p. 8)** menyatakan standar yang diharapkan bidang ini:

> divalidasi dalam *solver* optimasi dengan data dunia nyata maupun data simulasi *(terjemahan dari Yao 2023, pdf p. 8)*

**Pelajaran:** OR dan ML berbagi disiplin empiris yang sama — sebuah model baru dipercaya setelah dijalankan pada instans nyata atau instans sintetis yang disusun secara jujur ([[Synthetic Data Generation]]) `[synthesis]`.

## Aturan sintesis untuk *vault* ini `[synthesis]`

```
   desain politik                lapisan data                 lapisan solver
  (Federation Research)  →  (ML: estimasi need/biaya)  →  (OR: alokasi LP/MILP)
                              model surogat                 PuLP/CBC, Gurobi
                              (Nevat et al. 2022)          (Bearman et al.; Willigen)
                                                                      ↑
                                              ML di dalam solver (Ling et al. 2024)
```

1. **Politik menetapkan objektif dan kendala keras** — [[Federation Research/Translating Political Constraints to Algorithmic Rules]] `[synthesis]`
2. **ML mengestimasi masukan** (indeks biaya penyediaan, paparan iklim) melalui model surogat (Nevat et al. 2022, pdf p. 4) `[synthesis]`
3. **OR menghitung alokasi** — menjamin kelayakan dan optimalitas *berdasarkan estimasi tersebut* (Ishimatsu et al. 2013, pdf p. 11) `[synthesis]`
4. **ML secara opsional menyetel perilaku *solver*** (Ling et al. 2024, pdf p. 2) — peran transparan khusus kinerja `[synthesis]`

**Poin kejujuran:** karena alokasi akhir merupakan keluaran LP, hasilnya tetap **replikabel** — menjalankan ulang dengan masukan yang sama akan mereproduksi hasil yang sama (berbeda dengan kebijakan GA stokastik, lih. [[Heuristics and Genetic Algorithms]]) `[synthesis]`. Pembedaan itulah yang menopang klaim transparansi makalah ini (Haque et al. 2026, pdf p. 78).

## Catatan terkait
- [[Algorithmic Bottlenecks and NP]] — apa yang diatasi ML di dalam *solver*
- [[Mixed-Integer Linear Programming]] — jalur *solver* yang ditingkatkan oleh ML
- [[Synthetic Data Generation]] — disiplin empiris bersama
- [[Federation Research/Translating Political Constraints to Algorithmic Rules]] — rantai politik-ke-model
