---
audit: verified
audit_date: 2026-12-06
---
# Algorithmic Bottlenecks and NP

> Source basis: Floudas & Lin 2005; Karsten et al. 2015 (TR-E); Gonçalves, Mendes & Resende 2009; Willigen 2023; Goldberg, Tardos & Tarjan 1990; Stanford CME 305 lecture; Park 2015 (Stanford CS 97SI slides); Vielma 2015; Ling et al. 2024; Swanson & Woolsey n.d.; Yao 2023; Khasnabis et al. 2006; Trivella et al. 2021. See [[Summary of the Algorithmic Approach]].

Adding one word — "integer" — to a linear program moves the problem from *tractable* to *exponentially hard in the worst case* (Floudas et al. 2005, pdf p. 2) `[synthesis]`. This note collects the corpus's complexity results and the practical answers to them.

## Integrality and NP-completeness

**Floudas & Lin (Floudas et al. 2005, pdf p. 2)**, on process scheduling:

> "These process scheduling problems are inherently combinatorial in nature because of the many discrete decisions involved, such as equipment assignment and task allocation over time. They belong to the set of NP-complete problems (Garey and Johnson, 1979), which means that the solution time scales exponentially as the problem size increases in the worst case. This has important implications for the solution of scheduling problems." (Floudas et al. 2005, pdf p. 2)

**Gonçalves, Mendes & Resende (Gonçalves et al. 2009, pdf p. 3)**, on the resource-constrained multi-project scheduling problem (RCMPSP):

> "It has been shown by Blazewicz et al. (1983) that the RCPSP, as a generalization of the classical job shop scheduling problem, belongs to the class of NP-hard optimization problems (Garey and Johnson, 1979). The RCMPSP, as a generalization of the RCPSP, is therefore also NP-hard." (Gonçalves et al. 2009, pdf p. 3)

**Willigen (2023, pdf p. 6)**, on capacitated location-allocation:

> "The uncapacitated facility location problems (UFLP) are NP-hard, and thus the model used in this thesis is also NP-hard since it includes the UFLP." (Willigen 2023, pdf p. 6)

**Karsten et al. (2015, pdf p. 3)** give the sharpest contrast in the corpus:

> "The MCF problem can be formulated as a linear programming problem which can be solved in polynomial time and there are many algorithms for solving it. One of these methods is by delayed column generation ... In order to include the transit time constraint one has to solve an extended version of the problem, the time constrained MCF problem, which is NP-hard. This is easily shown by reduction from the shortest weight constrained path problem, (Garey and Johnson, 1979)." (Karsten et al. 2015, pdf p. 3)

**Lesson for the federal modeller:** a single extra constraint class (here: transit-time deadlines) flipped a polynomial problem to NP-hard (Karsten et al. 2015, pdf p. 3). In the archipelagic transfer model, adding a strict delivery deadline per island as a **hard** constraint risks the same flip — motivating **soft** penalty constraints instead, as discussed in [[Modeling Federal Constraints & Penalties]] `[synthesis]`.

## The complexity ladder (network flow evidence)

From **Goldberg, Tardos & Tarjan (Goldberg et al. 1990, pdf p. 2)** and the Stanford lecture notes:

| Class | Definition | Corpus example |
|---|---|---|
| **Pseudopolynomial** | Runtime depends on the *magnitude* of numbers in input, not just input size `[synthesis]` | Ford–Fulkerson augmenting path for max flow: `"The first pseudopolynomial algorithm for the maximum flow problem is the augmenting path algorithm of Ford and Fulkerson"` (Goldberg et al. 1990, pdf p. 2) |
| **Polynomial** | Polynomial in input size `[synthesis]` | Edmonds–Karp: `"Dinic [21] and Edmonds and Karp [22] independently obtained polynomial versions of the augmenting path algorithm"`; also `"The first polynomial algorithm for the minimum-cost circulation problem is due to Edmonds and Karp"` (Goldberg et al. 1990, pdf p. 2) |
| **Strongly polynomial** | `"An algorithm is strongly polynomial if its running time has a bound that is polynomial in n and m."` (Goldberg et al. 1990, pdf p. 2) | Tardos: `"The first strongly polynomial algorithm for the minimum-cost circulation problem was designed by Tardos"` (Goldberg et al. 1990, pdf p. 2) |

**Park (2015, pdf p. 13)** (Stanford CS 97SI slides) gives the concrete taste of pseudopolynomiality:

> "If the max-flow is f*, the time complexity is O((n + m) f*) — 'Bad' in that it depends on the output of the algorithm — Nonetheless, easy to code and works well in practice" (Park 2015, pdf p. 13)

**Why the distinctions matter for a fiscal model:** transfer formulas contain enormous monetary magnitudes. A pseudopolynomial algorithm (runtime scaling with capacity values `f*`) is risky on a national budget, whereas strongly polynomial algorithms are independent of numeric magnitudes (Goldberg et al. 1990, pdf p. 2; Park 2015, pdf p. 13) `[synthesis]`. Worst-case bounds and practical performance also diverge — Ford–Fulkerson is `"Bad"` in theory and `"works well in practice"` (Park 2015, pdf p. 13).

## The max-flow/min-cut theorem: the one proof the paper can rely on

From the **Stanford CME 305** lecture:

> "Corollary 1 (Max-Flow/Min-Cut) The minimum cut value in a network is the same as the maximum flow value. Corollary 2 (Integral Flow) If all edge capacities in a network are non-negative integers, then there exists an integral maximum flow." (Stanford CME 305, pdf p. 4)

The integral-flow corollary is a gift to the federal modeller: **when capacities are integers, an optimal integer solution exists automatically** — no explicit integrality requirement, no NP-hardness (Stanford CME 305, pdf p. 4) `[synthesis]`. Where a model can be cast as a pure network flow (transshipment of a divisible budget across a tier hierarchy), integrality comes free. Where it cannot — assignments, openings, choices — NP-hardness arrives. This is why the corpus emphasizes exploiting `"special structure"` (Swanson et al. n.d., pdf p. 1) `[synthesis]`.

## Formulation quality as the bottleneck driver

**Vielma (2015, pdf p. 1, 5)** reframes the bottleneck from problem-inherent to formulation-contingent:

> "in some cases the resulting MIP can be either too weak or too large to be effectively solved by state of the art solvers ... there are two aspects of an MIP formulation that usually have a strong impact ... the size and strength of the LP relaxation, and the effect of branching on the formulation." (Vielma 2015, pdf p. 1, 5)

## Solver internal bottlenecks

**Ling, Wang & Wang (Ling et al. 2024, pdf p. 1)**, on the cut-generation stopping problem:

> "A key problem for cuts is when to stop cuts generation, which is important for the efficiency of solving MILPs. However, many modern MILP solvers employ hard-coded heuristics to tackle this problem, which tends to neglect underlying patterns among MILPs from certain applications." (Ling et al. 2024, pdf p. 1)

## Practical answers in this corpus

| Answer | Source | Where it lands in this vault |
|---|---|---|
| Use LP/network-flow structure where possible | Swanson & Woolsey (Swanson et al. n.d., pdf p. 1): `"much more quickly, with less storage required, and with virtually no round off error"` | [[Network Flow Algorithms]] |
| Write stronger/sharper formulations | Vielma 2015, pdf p. 1, 5–6 | [[Mixed-Integer Linear Programming]] |
| Soften hard constraints into penalties | Trivella et al. 2021; Yao 2023, pdf p. 8 (hard/soft rule) | [[Modeling Federal Constraints & Penalties]] |
| Trade exactness for speed with heuristics/GA | Gonçalves et al. 2009; Khasnabis et al. 2006 | [[Heuristics and Genetic Algorithms]] |
| Let ML tune solver internals | Ling et al. 2024, pdf p. 1 (HYGRO, up to 31% improvement) | [[Operations Research vs Machine Learning]] |
| Build small synthetic instances for development | Willigen 2023 | [[Synthetic Data Generation]] |

## Honest consequence for the archipelagic model

A national archipelagic resource plan with integer assignment decisions (which islands get which facilities, which provinces are "special status") is **NP-hard by construction** (Floudas et al. 2005, pdf p. 2; Willigen 2023, pdf p. 6) `[synthesis]`. The paper's synthesis formula `T_i = α·Need(i) + (1-α)·CapacityGap(i) − Effort(i)` (see [[federation_study/Translating Political Constraints to Algorithmic Rules]]) is computationally trivial — it is the **index construction** (need, capacity, effort from heterogeneous data) that carries the difficulty, and that is a data and measurement problem, not an NP-hardness problem `[synthesis]`. Stating this distinction honestly is part of the contribution, not a weakness.

## Related notes
- [[Mixed-Integer Linear Programming]] — where integrality enters
- [[Heuristics and Genetic Algorithms]] — the standard escape hatch
- [[Modeling Federal Constraints & Penalties]] — soft constraints as complexity control

## Sources
- Floudas & Lin 2005 — *Mixed Integer Linear Programming in Process Scheduling: Modeling, Algorithms, and Applications* — `journals/algorithm/Mixed-Integer-Linear-Programming-in-Process-Scheduling.pdf`
- Goldberg, Tardos & Tarjan 1990 — *Network Flow Algorithms* — `journals/algorithm/Network.Flow.Algorithms.pdf`
- Gonçalves, Mendes & Resende 2009 — *A Genetic Algorithm for the Resource Constrained Multi-Project Scheduling Problem* — `journals/algorithm/garcmpsp.pdf`
- Karsten et al. 2015 — *The Time Constrained Multi-Commodity Network Flow Problem and Its Application to Liner Shipping Network Design* — `journals/algorithm/thetime.pdf`
- Khasnabis et al. 2006 — *Optimal Allocation of Resources in Bus Transit Operations* — `journals/algorithm/w78-2006-tf144.pdf`
- Ling, Wang & Wang 2024 — *Learning to Stop Cut Generation for Efficient Mixed-Integer Linear Programming* — `journals/algorithm/05826-AAAI24.LingH.pdf`
- Park 2015 — *Network Flow Problems (Stanford CS 97SI Slides)* — `journals/algorithm/08-network-flow-problems.pdf`
- Stanford CME 305 — *Discrete Mathematics and Algorithms (Max-Flow / Min-Cut Lecture)* — `journals/algorithm/3.pdf`
- Swanson & Woolsey n.d. — *The Out-of-Kilter Algorithm* — `journals/algorithm/1216978.1216980.pdf`
- Trivella et al. 2021 — *Liner Shipping Network Design with Empty Container Repositioning* — `journals/algorithm/1_s2.0_S1366554521001137_main.pdf`
- Vielma 2015 — *Mixed Integer Linear Programming Formulation Techniques* — `journals/algorithm/Mixed-Integer-Linear-Programming-Formulation-Techniques.pdf`
- Willigen 2023 — *Multicommodity Capacitated Discrete Location-Allocation* — `journals/algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`
- Yao 2023 — *Mixed Integer Linear Programming Model for University Course Timetabling* — `journals/algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

---

# Bahasa Indonesia

# Hambatan Algoritmik (*Algorithmic Bottlenecks*) dan NP

Menambahkan satu kata — "bilangan bulat" (*integer*) — pada program linear memindahkan persoalan dari *mudah dipecahkan* (*tractable*) menjadi *sulit secara eksponensial pada kasus terburuk* (Floudas et al. 2005, pdf p. 2) `[synthesis]`. Catatan ini menghimpun hasil-hasil kompleksitas dalam korpus beserta jawaban praktisnya.

## Integralitas dan kelengkapan NP (*NP-completeness*)

**Floudas & Lin (Floudas et al. 2005, pdf p. 2)**, mengenai penjadwalan proses:

> Persoalan penjadwalan proses ini secara inheren bersifat kombinatorial karena banyaknya keputusan diskret yang terlibat, seperti penugasan peralatan dan alokasi tugas sepanjang waktu. Persoalan ini termasuk dalam himpunan persoalan NP-complete (Garey dan Johnson, 1979), yang berarti waktu penyelesaiannya meningkat secara eksponensial seiring bertambahnya ukuran persoalan pada kasus terburuk. Hal ini memiliki implikasi penting bagi penyelesaian persoalan penjadwalan. *(terjemahan dari Floudas et al. 2005, pdf p. 2)*

**Gonçalves, Mendes & Resende (Gonçalves et al. 2009, pdf p. 3)**, mengenai persoalan penjadwalan multi-proyek berkendala sumber daya (RCMPSP):

> Telah ditunjukkan oleh Blazewicz et al. (1983) bahwa RCPSP, sebagai generalisasi dari persoalan penjadwalan job shop klasik, termasuk dalam kelas persoalan optimasi NP-hard (Garey dan Johnson, 1979). Oleh karena itu, RCMPSP, sebagai generalisasi dari RCPSP, juga bersifat NP-hard. *(terjemahan dari Gonçalves et al. 2009, pdf p. 3)*

**Willigen (2023, pdf p. 6)**, mengenai lokasi-alokasi berkapasitas:

> Persoalan lokasi fasilitas tak berkapasitas (UFLP) bersifat NP-hard, sehingga model yang digunakan dalam tesis ini juga bersifat NP-hard karena memuat UFLP. *(terjemahan dari Willigen 2023, pdf p. 6)*

**Karsten et al. (2015, pdf p. 3)** memberikan kontras paling tajam dalam korpus:

> Persoalan MCF dapat diformalkan sebagai persoalan pemrograman linear yang dapat diselesaikan dalam waktu polinomial dan terdapat banyak algoritma untuk menyelesaikannya. Salah satu metode tersebut adalah delayed column generation ... Untuk menyertakan kendala waktu tempuh, seseorang harus menyelesaikan versi diperluasnya, yakni persoalan MCF berkendala waktu (time constrained MCF), yang bersifat NP-hard. Hal ini mudah ditunjukkan melalui reduksi dari persoalan shortest weight constrained path, (Garey dan Johnson, 1979). *(terjemahan dari Karsten et al. 2015, pdf p. 3)*

**Pelajaran bagi pemodel federal:** satu kelas kendala tambahan (di sini: batas waktu tempuh) membalik persoalan polinomial menjadi *NP-hard* (Karsten et al. 2015, pdf p. 3). Dalam model transfer kepulauan, menambahkan tenggat pengiriman ketat per pulau sebagai kendala **keras** berisiko memicu lonjakan kompleksitas yang sama — yang mendorong penggunaan kendala penalti **lunak** sebagai gantinya, sebagaimana dibahas dalam [[Modeling Federal Constraints & Penalties]] `[synthesis]`.

## Tangga kompleksitas (bukti aliran jaringan)

Dari **Goldberg, Tardos & Tarjan (Goldberg et al. 1990, pdf p. 2)** dan catatan kuliah Stanford:

| Kelas | Definisi | Contoh dalam korpus |
|---|---|---|
| **Pseudopolinomial** | Waktu berjalan bergantung pada *besaran angka* masukan, bukan hanya ukuran masukan `[synthesis]` | Lintasan penambah Ford–Fulkerson untuk aliran maksimum (Goldberg et al. 1990, pdf p. 2) |
| **Polinomial** | Polinomial terhadap ukuran masukan `[synthesis]` | Edmonds–Karp dan Dinic untuk aliran maksimum, serta Edmonds–Karp untuk sirkulasi biaya minimum (Goldberg et al. 1990, pdf p. 2) |
| ***Strongly polynomial*** | Waktu berjalannya memiliki batas yang polinomial terhadap `n` dan `m` (Goldberg et al. 1990, pdf p. 2) | Algoritma Tardos untuk sirkulasi biaya minimum (Goldberg et al. 1990, pdf p. 2) |

**Park (2015, pdf p. 13)** (salindia Stanford CS 97SI) memberi gambaran konkret tentang pseudopolinomialitas:

> Jika aliran maksimum adalah f*, kompleksitas waktunya adalah O((n + m) f*) — "Buruk" karena bergantung pada keluaran algoritma — Namun demikian, mudah dikodekan dan bekerja baik dalam praktik. *(terjemahan dari Park 2015, pdf p. 13)*

**Mengapa pembedaan ini penting bagi model fiskal:** rumus transfer memuat besaran moneter yang sangat besar. Algoritma pseudopolinomial (waktu berjalan yang membesar mengikuti nilai kapasitas `f*`) berisiko pada anggaran nasional, sedangkan algoritma *strongly polynomial* tidak bergantung pada besaran numerik (Goldberg et al. 1990, pdf p. 2; Park 2015, pdf p. 13) `[synthesis]`. Batas kasus terburuk dan kinerja praktis juga kerap berbeda — Ford–Fulkerson dinilai "buruk" secara teori namun "bekerja baik dalam praktik" (Park 2015, pdf p. 13).

## Teorema *max-flow/min-cut*: bukti yang dapat diandalkan

Dari kuliah **Stanford CME 305**:

> Akibat 1 (Max-Flow/Min-Cut): Nilai potongan minimum (minimum cut) dalam suatu jaringan sama dengan nilai aliran maksimum. Akibat 2 (Integral Flow): Jika seluruh kapasitas sisi dalam jaringan merupakan bilangan bulat non-negatif, maka terdapat aliran maksimum yang bernilai bilangan bulat. *(terjemahan dari Stanford CME 305, pdf p. 4)*

Akibat aliran bilangan bulat (*integral flow*) merupakan keuntungan besar bagi pemodel federal: **ketika kapasitas bernilai bilangan bulat, solusi bilangan bulat optimal ada secara otomatis** — tanpa syarat integralitas eksplisit, tanpa *NP-hardness* (Stanford CME 305, pdf p. 4) `[synthesis]`. Selama model dapat dirumuskan sebagai aliran jaringan murni (pengaliran anggaran yang dapat dibagi melintasi hierarki tingkatan), integralitas hadir gratis. Ketika tidak dapat — penugasan, pembukaan fasilitas, pilihan diskret — *NP-hardness* muncul. Inilah alasan korpus menekankan pemanfaatan *"struktur khusus"* (Swanson et al. n.d., pdf p. 1) `[synthesis]`.

## Kualitas formulasi sebagai pemicu hambatan

**Vielma (2015, pdf p. 1, 5)** menggeser pandangan bahwa hambatan hanya berasal dari sifat bawaan persoalan menjadi bergantung pada formulasi:

> dalam beberapa kasus MIP yang dihasilkan dapat terlalu lemah atau terlalu besar untuk diselesaikan secara efektif oleh solver mutakhir ... terdapat dua aspek dari formulasi MIP yang biasanya berdampak besar ... ukuran dan kekuatan relaksasi LP-nya, serta efek pencabangan (branching) pada formulasi tersebut. *(terjemahan dari Vielma 2015, pdf p. 1, 5)*

## Hambatan internal solver

**Ling, Wang & Wang (Ling et al. 2024, pdf p. 1)**, mengenai persoalan penghentian pembangkitan bidang potong:

> Persoalan kunci pada cuts adalah kapan menghentikan pembangkitan cuts, yang penting bagi efisiensi penyelesaian MILP. Namun, banyak solver MILP modern memakai heuristika berkode tetap untuk menangani persoalan ini, yang cenderung mengabaikan pola dasar di antara MILP dari aplikasi tertentu. *(terjemahan dari Ling et al. 2024, pdf p. 1)*

## Jawaban praktis dalam korpus ini

| Jawaban | Sumber | Letaknya di vault ini |
|---|---|---|
| Gunakan struktur LP/aliran jaringan bila memungkinkan | Swanson & Woolsey (Swanson et al. n.d., pdf p. 1): jauh lebih cepat, penyimpanan lebih hemat, hampir tanpa galat pembulatan | [[Network Flow Algorithms]] |
| Tulis formulasi yang lebih kuat/tajam | Vielma 2015, pdf p. 1, 5–6 | [[Mixed-Integer Linear Programming]] |
| Lunakkan kendala keras menjadi penalti | Trivella et al. 2021; Yao 2023, pdf p. 8 (aturan keras/lunak) | [[Modeling Federal Constraints & Penalties]] |
| Tukar ketepatan demi kecepatan dengan heuristika/GA | Gonçalves et al. 2009; Khasnabis et al. 2006 | [[Heuristics and Genetic Algorithms]] |
| Biarkan ML menyetel internal solver | Ling et al. 2024, pdf p. 1 (HYGRO, peningkatan hingga 31%) | [[Operations Research vs Machine Learning]] |
| Bangun instans sintetis kecil untuk pengembangan | Willigen 2023 | [[Synthetic Data Generation]] |

## Konsekuensi jujur bagi model kepulauan

Rencana sumber daya kepulauan nasional dengan keputusan penugasan bilangan bulat (pulau mana mendapat fasilitas apa, provinsi mana berstatus "otonomi khusus") bersifat **NP-hard secara konstruksi** (Floudas et al. 2005, pdf p. 2; Willigen 2023, pdf p. 6) `[synthesis]`. Rumus sintesis makalah ini `T_i = α·Need(i) + (1-α)·CapacityGap(i) − Effort(i)` (lihat [[federation_study/Translating Political Constraints to Algorithmic Rules]]) secara komputasional bersifat trivial — bagian yang sulit adalah **konstruksi indeks** (kebutuhan, kapasitas, upaya dari data yang heterogen), dan itu merupakan persoalan data serta pengukuran, bukan persoalan *NP-hardness* `[synthesis]`. Menyatakan pembedaan ini secara jujur adalah bagian dari kontribusi, bukan kelemahan.

## Catatan terkait
- [[Mixed-Integer Linear Programming]] — tempat masuknya integralitas
- [[Heuristics and Genetic Algorithms]] — jalur keluar standar
- [[Modeling Federal Constraints & Penalties]] — kendala lunak sebagai pengendali kompleksitas
