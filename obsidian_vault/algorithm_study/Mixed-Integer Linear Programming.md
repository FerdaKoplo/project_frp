---
audit: verified
audit_date: 2026-12-06
---
# Mixed-Integer Linear Programming

> Source basis: Vielma 2015, *SIAM Review* 57(1) (BEST SOURCE); Nordström 2024 (SLOPPY'24 tutorial); Floudas & Lin 2005, *Annals of Operations Research* 139; Ling, Wang & Wang 2024, AAAI-24; Yao 2023, Wageningen MSc; Willigen 2023, Wageningen MSc; Bearman et al. 2023; Luna et al. 2022; Ishimatsu et al. 2013. See [[Summary of the Algorithmic Approach]].

**Mixed-Integer Linear Programming (MILP/MIP)** is the workhorse model class of this vault: a linear objective, linear constraints, and the requirement that **some** decision variables take integer (usually 0/1) values (Ling et al. 2024, pdf p. 1; Floudas et al. 2005, pdf p. 1). The integer variables encode *decisions* — open or closed, assigned or not, built or skipped — which is what public planning needs `[synthesis]`.

## The standard form

**Ling, Wang & Wang (Ling et al. 2024, pdf p. 1)** state it compactly: a standard MILP takes the form $\min_x \{c^T x \mid Ax \le b, x_j \in \mathbb{Z}, \forall j \in I\}$, where $x \in \mathbb{R}^n$ collects the decision variables and $I \subseteq \{1, 2, \dots, n\}$ marks the integer subset.

Read against the federal problem in [[Federation Research/What is Resources Planning]]: `x` collects the planning instruments (transfer amounts, facility openings, assignment indicators), `c^T x` is the disparity or cost objective, `Ax <= b` holds the budget, capacity, and constitutional constraints, and the integrality subset `I` marks which instruments are discrete decisions `[synthesis]`.

## Why MILP dominates practical planning

**Floudas & Lin (Floudas et al. 2005, pdf p. 1)** give the reason scheduling and allocation became MILP territory:

> "Mathematical programming, especially Mixed Integer Linear Programming (MILP), because of its rigorousness, flexibility and extensive modeling capability, has become one of the most widely explored methods for process scheduling problems." (Floudas et al. 2005, pdf p. 1)

And they are blunt about what the integer variables buy — and cost:

> "These process scheduling problems are inherently combinatorial in nature because of the many discrete decisions involved, such as equipment assignment and task allocation over time. They belong to the set of NP-complete problems (Garey and Johnson, 1979), which means that the solution time scales exponentially as the problem size increases in the worst case." (Floudas et al. 2005, pdf p. 2)

## Formulation quality is the whole game

The corpus's central methodological lesson, from **Vielma (2015, pdf p. 1)** — the strongest single source in this vault:

> "A wide range of problems can be modeled as Mixed Integer Linear Programming (MIP) problems using standard formulation techniques. However, in some cases the resulting MIP can be either too weak or too large to be effectively solved by state of the art solvers. In this survey we review advanced MIP formulation techniques that result in stronger and/or smaller formulations for a wide class of problems." (Vielma 2015, pdf p. 1)

Two properties decide whether a formulation solves:

> "there are two aspects of an MIP formulation that usually have a strong impact on both simple branch-and-bound algorithms and state-of-the-art solvers: the size and strength of the LP relaxation, and the effect of branching on the formulation." (Vielma 2015, pdf p. 5)

**LP relaxation** — drop the integrality requirement; solve the remaining LP:

> "The first step in solving MIP formulation (2.7) with a branch-and-bound algorithm is to solve the LP relaxation of (2.7) obtained by dropping all integrality requirements. The resulting LP problem ... is known as the root LP relaxation and can be solved efficiently both in theory and in practice." (Vielma 2015, pdf p. 5)

**Sharp formulations** — the best possible relaxation bound:

> "Jeroslow and Lowe [90, 113] denoted those formulations that achieve this best possible LP relaxation bound as sharp." (Vielma 2015, pdf p. 6)

**Why this matters for the paper:** the same real-world system can be written as a solvable MILP or an unsolvable one depending purely on *how* the modeller writes the constraints (Vielma 2015, pdf p. 1, 5) `[synthesis]`. Two analysts modelling the same equalization rule can get one model that solves in seconds and another that never finishes `[synthesis]`. Formulation skill is not an implementation detail; it is part of the science. See [[Algorithmic Bottlenecks and NP]].

## How a modern solver actually works

**Nordström (2024, pdf p. 11)** (SLOPPY'24 tutorial) gives the four-stage pipeline — and it is *not* pure branch-and-bound:

> "MIP Solving at a High Level: 1 Preprocessing (called presolving); 2 Linear programming + branch-and-bound; 3 Add cutting planes ruling out infeasible LP-solutions (branch-and-cut method going back to [Gom58]); 4 Heuristics for quickly finding good feasible solutions." (Nordström 2024, pdf p. 11)

The solver landscape he describes:

> "E.g., CPLEX [CPL] (historically), Gurobi [Gur], and FICO Xpress [FIC]; Academic solvers like SCIP [SCI] and HiGHS [HiG] are excellent but not as good." (Nordström 2024, pdf p. 9)

Corpus reality check: applied papers in this vault use solvers across these commercial and open-source families — Gurobi (Willigen 2023, pdf p. 18, 24), FICO Xpress (Yao 2023, pdf p. 27), CBC via PuLP (Bearman et al. 2023, pdf p. 5), LINGO (Luna et al. 2022, pdf p. 6), and MATLAB `cplexlp` (Ishimatsu et al. 2013, pdf p. 11).

## MILP in this corpus: three applied templates

| Application | Integer decision | Source |
|---|---|---|
| University timetabling — "two objectives and 21 constraints", FICO Xpress | assignment of courses to rooms/timeslots | Yao 2023, pdf p. 1, 27 |
| Multi-commodity capacitated location-allocation — "The uncapacitated facility location problems (UFLP) are NP-hard, and thus the model used in this thesis is also NP-hard since it includes the UFLP" | open a facility or not | Willigen 2023, pdf p. 6 |
| Capacitated p-median school placement — solved with PuLP/CBC in 0.2 s for 19 students × 38 schools | `Y_j = 1 if school j selected`, `X_ij = 1 if student i assigned to j` | Bearman et al. 2023, pdf p. 5 |

**Yao (2023, pdf p. 8)** states the hard/soft translation rule that public-sector MILP lives by:

> "the hard constraints of a timetabling problem are transformed into the constraints in the mathematical integer programming model, while the soft constraints are usually embedded in the objective function in that model (MirHassani & Habibi, 2013)." (Yao 2023, pdf p. 8)

That rule — **hard constraints as constraints, soft preferences as penalty terms in the objective** — is the direct bridge to [[Modeling Federal Constraints & Penalties]] `[synthesis]`.

## Where MILP meets its limit, and ML lends a hand

**Ling, Wang & Wang (Ling et al. 2024, pdf p. 1)** document a key bottleneck in the pipeline — *when to stop adding cutting planes* — and an ML fix:

> "Cutting planes (cuts) play an important role in solving mixed-integer linear programs (MILPs), as they significantly tighten the dual bounds and improve the solving performance. A key problem for cuts is when to stop cuts generation ... many modern MILP solvers employ hard-coded heuristics to tackle this problem, which tends to neglect underlying patterns among MILPs from certain applications." (Ling et al. 2024, pdf p. 1)

> "we formulate the cuts generation stopping problem as a reinforcement learning problem and propose a novel hybrid graph representation model (HYGRO) ... achieving up to 31% improvement, on six challenging MILP problem benchmarks compared to eight competitive baselines" (Ling et al. 2024, pdf p. 1)

See [[Operations Research vs Machine Learning]] for the full discussion.

## Related notes
- [[What is Operations Research]] — the discipline MILP sits inside
- [[Algorithmic Bottlenecks and NP]] — why integrality costs
- [[Resource Allocation with PuLP]] — the open-source implementation route
- [[Modeling Federal Constraints & Penalties]] — hard/soft constraint translation

## Sources
- Bearman et al. 2023 — *Enhancing spatial optimization in Python (`spopt`)* — `journals/algorithm/300535.pdf`
- Floudas & Lin 2005 — *Mixed Integer Linear Programming in Process Scheduling: Modeling, Algorithms, and Applications* — `journals/algorithm/Mixed-Integer-Linear-Programming-in-Process-Scheduling.pdf`
- Ishimatsu et al. 2013 — *Generalized Multi-Commodity Network Flows: Case Studies in Space Logistics and Complex Infrastructure Systems* — `journals/algorithm/ishimatsu2013.pdf`
- Ling, Wang & Wang 2024 — *Learning to Stop Cut Generation for Efficient Mixed-Integer Linear Programming* — `journals/algorithm/05826-AAAI24.LingH.pdf`
- Luna et al. 2022 — *Multi-objective Optimization for Facility Location* — `journals/algorithm/pdf.pdf`
- Nordström 2024 — *Pseudo-Boolean and Mixed Integer Linear Programming (SLOPPY'24 Tutorial)* — `journals/algorithm/SLOPPY24_Tutorial_4_PBandMIP.pdf`
- Vielma 2015 — *Mixed Integer Linear Programming Formulation Techniques* — `journals/algorithm/Mixed-Integer-Linear-Programming-Formulation-Techniques.pdf`
- Willigen 2023 — *Multicommodity Capacitated Discrete Location-Allocation* — `journals/algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`
- Yao 2023 — *Mixed Integer Linear Programming Model for University Course Timetabling* — `journals/algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

---

# Bahasa Indonesia

# Pemrograman Linear Bilangan Bulat Campuran (MILP)

**Pemrograman Linear Bilangan Bulat Campuran (Mixed-Integer Linear Programming / MILP/MIP)** adalah kelas model andalan dalam vault ini: fungsi tujuan linear, kendala linear, serta syarat bahwa **sebagian** variabel keputusan bernilai bilangan bulat (biasanya 0/1) (Ling et al. 2024, pdf p. 1; Floudas et al. 2005, pdf p. 1). Variabel bilangan bulat mengodekan *keputusan diskret* — buka atau tutup, ditugaskan atau tidak, dibangun atau dilewati — yang merupakan kebutuhan utama perencanaan publik `[synthesis]`.

## Bentuk standar

**Ling, Wang & Wang (Ling et al. 2024, pdf p. 1)** merumuskannya secara ringkas: MILP standar berbentuk $\min_x \{c^T x \mid Ax \le b, x_j \in \mathbb{Z}, \forall j \in I\}$, di mana $x \in \mathbb{R}^n$ menghimpun variabel keputusan dan $I \subseteq \{1, 2, \dots, n\}$ menandai himpunan bagian variabel bilangan bulat.

Dibaca terhadap persoalan federal dalam [[Federation Research/What is Resources Planning]]: `x` menghimpun instrumen perencanaan (besaran transfer, pembukaan fasilitas, indikator penugasan), `c^T x` adalah fungsi tujuan disparitas atau biaya, `Ax <= b` menampung kendala anggaran, kapasitas, dan konstitusional, sedangkan himpunan integralitas `I` menandai instrumen mana yang berupa keputusan diskret `[synthesis]`.

## Mengapa MILP mendominasi perencanaan praktis

**Floudas & Lin (Floudas et al. 2005, pdf p. 1)** menjelaskan mengapa penjadwalan dan alokasi menjadi wilayah MILP:

> Pemrograman matematis, khususnya Mixed Integer Linear Programming (MILP), karena ketelitian, fleksibilitas, dan kemampuan pemodelannya yang luas, telah menjadi salah satu metode yang paling banyak dieksplorasi untuk persoalan penjadwalan proses. *(terjemahan dari Floudas et al. 2005, pdf p. 1)*

Mereka juga menegaskan harga yang harus dibayar atas variabel bilangan bulat tersebut:

> Persoalan penjadwalan proses ini secara inheren bersifat kombinatorial karena banyaknya keputusan diskret yang terlibat, seperti penugasan peralatan dan alokasi tugas sepanjang waktu. Persoalan ini termasuk dalam himpunan persoalan NP-complete (Garey dan Johnson, 1979), yang berarti waktu penyelesaiannya meningkat secara eksponensial seiring bertambahnya ukuran persoalan pada kasus terburuk. *(terjemahan dari Floudas et al. 2005, pdf p. 2)*

## Kualitas formulasi menentukan segalanya

Pelajaran metodologis utama korpus ini, dari **Vielma (2015, pdf p. 1)** — sumber tunggal terkuat di vault ini:

> Beragam persoalan dapat dimodelkan sebagai persoalan Mixed Integer Linear Programming (MIP) menggunakan teknik formulasi standar. Namun, dalam beberapa kasus MIP yang dihasilkan dapat terlalu lemah atau terlalu besar untuk diselesaikan secara efektif oleh solver mutakhir. Dalam survei ini kami mengulas teknik formulasi MIP tingkat lanjut yang menghasilkan formulasi yang lebih kuat dan/atau lebih kecil untuk kelas persoalan yang luas. *(terjemahan dari Vielma 2015, pdf p. 1)*

Dua sifat menentukan apakah suatu formulasi dapat diselesaikan:

> terdapat dua aspek dari formulasi MIP yang biasanya berdampak besar baik pada algoritma branch-and-bound sederhana maupun solver mutakhir: ukuran dan kekuatan relaksasi LP-nya, serta efek pencabangan (branching) pada formulasi tersebut. *(terjemahan dari Vielma 2015, pdf p. 5)*

**Relaksasi LP** — melepaskan syarat integralitas lalu menyelesaikan LP yang tersisa:

> Langkah pertama dalam menyelesaikan formulasi MIP (2.7) dengan algoritma branch-and-bound adalah menyelesaikan relaksasi LP dari (2.7) yang diperoleh dengan melepaskan seluruh syarat integralitas. Persoalan LP yang dihasilkan ... dikenal sebagai relaksasi LP akar (root LP relaxation) dan dapat diselesaikan secara efisien baik secara teori maupun praktik. *(terjemahan dari Vielma 2015, pdf p. 5)*

**Formulasi tajam (*sharp formulations*)** — batas relaksasi terbaik yang mungkin dicapai:

> Jeroslow dan Lowe [90, 113] menyebut formulasi yang mencapai batas relaksasi LP terbaik yang mungkin ini sebagai formulasi tajam (sharp). *(terjemahan dari Vielma 2015, pdf p. 6)*

**Mengapa ini penting bagi penelitian ini:** sistem dunia nyata yang sama dapat ditulis sebagai MILP yang mudah dipecahkan atau yang tidak pernah selesai bergantung semata pada *bagaimana* pemodel menuliskan kendalanya (Vielma 2015, pdf p. 1, 5) `[synthesis]`. Dua analis yang memodelkan aturan pemerataan yang sama dapat menghasilkan satu model yang selesai dalam hitungan detik dan model lain yang tak kunjung rampung `[synthesis]`. Keterampilan formulasi bukan sekadar detail implementasi; ia adalah bagian dari sainsnya. Lihat [[Algorithmic Bottlenecks and NP]].

## Bagaimana solver modern bekerja

**Nordström (2024, pdf p. 11)** (tutorial SLOPPY'24) memaparkan alur empat tahap — dan itu *bukan* sekadar *branch-and-bound* murni:

> Penyelesaian MIP secara garis besar: 1 Prapemrosesan (disebut presolving); 2 Pemrograman linear + branch-and-bound; 3 Penambahan bidang potong (cutting planes) untuk menyingkirkan solusi LP yang tak layak (metode branch-and-cut yang berakar pada [Gom58]); 4 Heuristika untuk menemukan solusi layak yang baik secara cepat. *(terjemahan dari Nordström 2024, pdf p. 11)*

Lanskap solver yang ia gambarkan:

> Misalnya CPLEX [CPL] (secara historis), Gurobi [Gur], dan FICO Xpress [FIC]; solver akademik seperti SCIP [SCI] dan HiGHS [HiG] sangat baik namun belum sebaik itu. *(terjemahan dari Nordström 2024, pdf p. 9)*

Pemeriksaan realitas korpus: makalah terapan dalam vault ini menggunakan solver dari keluarga komersial maupun sumber terbuka tersebut — Gurobi (Willigen 2023, pdf p. 18, 24), FICO Xpress (Yao 2023, pdf p. 27), CBC melalui PuLP (Bearman et al. 2023, pdf p. 5), LINGO (Luna et al. 2022, pdf p. 6), dan MATLAB `cplexlp` (Ishimatsu et al. 2013, pdf p. 11).

## MILP dalam korpus ini: tiga templat terapan

| Aplikasi | Keputusan bilangan bulat | Sumber |
|---|---|---|
| Penjadwalan universitas — "dua fungsi tujuan dan 21 kendala", FICO Xpress | penugasan mata kuliah ke ruang/slot waktu | Yao 2023, pdf p. 1, 27 |
| Lokasi-alokasi berkapasitas multi-komoditas — "Persoalan lokasi fasilitas tak berkapasitas (UFLP) bersifat NP-hard, sehingga model dalam tesis ini juga NP-hard karena memuat UFLP" | membuka fasilitas atau tidak | Willigen 2023, pdf p. 6 |
| Penempatan sekolah p-median berkapasitas — diselesaikan dengan PuLP/CBC dalam 0,2 detik untuk 19 siswa × 38 sekolah | `Y_j = 1 jika sekolah j dipilih`, `X_ij = 1 jika siswa i ditugaskan ke j` | Bearman et al. 2023, pdf p. 5 |

**Yao (2023, pdf p. 8)** merumuskan aturan penerjemahan kendala keras/lunak yang menjadi pegangan MILP sektor publik:

> kendala keras dari persoalan penjadwalan ditransformasikan menjadi kendala dalam model pemrograman bilangan bulat matematis, sedangkan kendala lunak biasanya disematkan ke dalam fungsi tujuan pada model tersebut (MirHassani & Habibi, 2013). *(terjemahan dari Yao 2023, pdf p. 8)*

Aturan tersebut — **kendala keras sebagai kendala, preferensi lunak sebagai suku penalti di fungsi tujuan** — menjadi jembatan langsung ke [[Modeling Federal Constraints & Penalties]] `[synthesis]`.

## Batas MILP, dan bagaimana ML membantu

**Ling, Wang & Wang (Ling et al. 2024, pdf p. 1)** mendokumentasikan salah satu hambatan utama dalam alur solver — *kapan menghentikan penambahan bidang potong* — serta solusi berbasis ML:

> Bidang potong (cuts) berperan penting dalam menyelesaikan program linear bilangan bulat campuran (MILP), karena secara signifikan memperketat batas dual dan meningkatkan kinerja penyelesaian. Persoalan kunci pada cuts adalah kapan menghentikan pembangkitan cuts ... banyak solver MILP modern memakai heuristika berkode tetap untuk menangani persoalan ini, yang cenderung mengabaikan pola dasar di antara MILP dari aplikasi tertentu. *(terjemahan dari Ling et al. 2024, pdf p. 1)*

> kami memformalkan persoalan penghentian pembangkitan cuts sebagai persoalan reinforcement learning dan mengusulkan model representasi graf hibrida baru (HYGRO) ... mencapai peningkatan hingga 31% pada enam tolok ukur MILP yang menantang dibandingkan delapan baseline kompetitif. *(terjemahan dari Ling et al. 2024, pdf p. 1)*

Lihat [[Operations Research vs Machine Learning]] untuk pembahasan lengkapnya.

## Catatan terkait
- [[What is Operations Research]] — disiplin tempat MILP berada
- [[Algorithmic Bottlenecks and NP]] — mengapa integralitas mahal secara komputasi
- [[Resource Allocation with PuLP]] — jalur implementasi sumber terbuka
- [[Modeling Federal Constraints & Penalties]] — penerjemahan kendala keras/lunak
