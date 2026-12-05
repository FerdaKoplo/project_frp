---
audit: verified
audit_date: 2026-12-06
---
# Spatial and Location-Allocation Models

> Source basis: Bearman et al. 2023 (AGILE GIScience, spopt p-median); van Willigen 2023 (Wageningen MSc, multi-commodity capacitated location-allocation); Luna et al. 2022 (EMSS, day-care facilities); Nevat et al. 2022 (*Atmosphere* 13, urban climate); de Steiguer et al. 2003 (USDA NE-307, MCDM); Yan et al. 2026 (AHP + GA). See [[Summary of the Algorithmic Approach]].

If the archipelagic problem is stated in one sentence, it is this: **where do facilities go, and who is assigned to them, when demand is scattered across islands?** That is precisely the location-allocation problem class [synthesis].

## The taxonomy

**Bearman et al. (2023, pdf p. 2)** state the standard classification:

> "Location problems are commonly classified into three categories: covering-based problems, median-based problems, and other problems (Daskin, 2008). The covering-based problem can be further divided into Location Set Covering Problem (LSCP), Maximal Covering Location Problem (MCLP), and p-centre location problem. Median-based problems include two main models: p-median location problem, and fixed charge facility location problem (Daskin, 2008)." (Bearman et al. 2023, pdf p. 2)

And the domain's practical scope:

> "Location-allocation is a key element of GIS and network analysis, and it has a wide variety of applications across the public, private, and academic sectors." (Bearman et al. 2023, pdf p. 1)

| Model | Objective (Bearman et al. 2023, pdf p. 2) | Archipelagic meaning [synthesis] |
|---|---|---|
| **LSCP** | Minimize facilities covering all demand | Every island served — often infeasible under tight budgets [synthesis] |
| **MCLP** | Maximize covered demand given *p* facilities | Realistic budget-bound version [synthesis] |
| **p-centre** | Minimize worst-case distance | Minimax fairness — the equity extreme [synthesis] |
| **p-median** | Minimize total travel distance/time | Efficiency with fairness weighting [synthesis] |
| **Fixed charge** | Minimize cost including facility opening cost | Adding the capital budget constraint [synthesis] |

## The p-median model — the corpus's most transferable formulation

**Bearman et al. (2023, pdf p. 4)** give the complete capacitated p-median model, solved for UCL student-teacher placements over public transport:

Objective and constraints (transcribed from Bearman et al. 2023, pdf p. 4):

- Minimize `sum_{i=1}^n sum_{j=1}^m c_{ij} X_{ij}` (1)
- Subject to:
  - `sum_{j=1}^m X_{ij} = 1`, for all `i in I` (2)
  - `sum_{i=1}^n X_{ij} <= b_j`, for all `j in J` (3)
  - `sum_{i=1}^n X_{ij} = b_j`, when `p_j = 1` (4)
  - `X_{ij} <= Y_j`, for all `j in J` (5)

Where:

> "X_ij = 1, if student i is assigned to school j; 0, otherwise. Y_j = 1, if school j is selected; 0, otherwise." (Bearman et al. 2023, pdf p. 4)

Read constraint by constraint (Bearman et al. 2023, pdf p. 4): (2) every demand point is assigned to one slot; (3) facility capacity `b_j` is respected; (4) priority-1 pre-selected facilities (`p_j = 1`) must be fulfilled; (5) assignment is only permitted to an opened facility `Y_j`. That gives the MILP skeleton for deciding which islands receive a clinic and which island is assigned to which clinic [synthesis].

> "The p-median model is designed to minimise the total travel distance or time of customers to the nearest facility (Serra and Marianov, 1998). This model can provide an optimal solution for the placement of facilities based on the existing demand and location." (Bearman et al. 2023, pdf p. 2)

Solved with an open-source stack — PuLP's default CBC solver — with reported runtime:

> "To solve the optimisation problem, we use the default solver of pulp, which is COIN-OR Branch and Cut Solver (CBC). Take an example, when studying the business subject, there are in total 19 students and 38 schools waiting to be allocated, and 4 predefined schools that must be fulfilled. The calculation time is 0.2 seconds by using the new function in spopt, under the environment of Python 3.8.3 in macOS 10.15.5." (Bearman et al. 2023, pdf p. 5)

The Python stack includes `"pandas, geopandas, NumPy, gurobipy, spopt"` (Bearman et al. 2023, pdf p. 5), and the outcome metric is policy-readable:

> "The results ... has shown a marked improvement on public transport travel time, with public transport travel time reduced by 891 minutes overall for an initial sample of 93 students (9.58 minutes per student)." (Bearman et al. 2023, pdf p. 1)

## Multi-commodity capacitated location-allocation — the harder sibling

**van Willigen (2023, pdf p. 1, 24, 36, 39)** models multiple commodities and facility capacities simultaneously, comparing a custom four-step GA against Gurobi (`gurobipy`), finding that the custom heuristic is faster on medium-sized datasets while showing mixed results against Gurobi on large datasets. This multi-commodity structure is the template needed when different types of services (health, education, infrastructure goods) flow through the same archipelagic facility network [synthesis].

## Multi-objective public-sector location: the day-care case

**Luna et al. (2022, pdf p. 5)** state the general multiobjective problem:

> "The general multiobjective problem formulation is posed as follows:" (Luna et al. 2022, pdf p. 5)

Minimize `F(x) = [F_1(x), F_2(x), ..., F_k(x)]^T`, `x in R^n` (16), subject to `g_i(x) <= 0, i = 1,...,l` (17) and `h_i(x) = 0, i = 1,...,m` (18) (Luna et al. 2022, pdf p. 5). Because conflicting objectives cannot usually be minimized simultaneously by a single point:

> "A solution x is Pareto optimal if it is not possible to move from that point and improve at least one objective function without detriment to another objective function." (Luna et al. 2022, pdf p. 5)

Their public-sector motivation mirrors the fiscal-constraints problem:

> "One of the concerns within public organizations in Mexico is to improve the services provided to citizens, however, budget cuts have caused these institutions to seek solutions that fit their resources. Location-allocation of facilities is one of the most important decision-making problems, however, applications of this type of problem have hardly been studied in the context of the institutions in charge of social security in the Mexican public sector." (Luna et al. 2022, pdf p. 1)

Their model aims to `"minimize the cost of operation and the distance traveled by service users, while maximizing the demand covered"`, solved `"by LINGO 19.0"` (Luna et al. 2022, pdf p. 1).

**Pareto optimality is the formal version of a trade-off** — no single point improves every objective without degrading another (Luna et al. 2022, pdf p. 5); the planner chooses along the frontier, providing the mathematical language for the seven trade-offs in [[Federation Research/Tradeoff With The Federation Resources Planning]] [synthesis].

## Spatial allocation without facilities: the portfolio version

**Nevat et al. (2022, pdf p. 15)** (urban climate risk) allocate a budget across regions rather than discrete facilities — closest to the transfer-allocation problem:

> "A practical and common approach for allocating the money is to partition the physical domain into a finite number of regions, and allocate the money to each region according to some decision mechanism." (Nevat et al. 2022, pdf p. 15)

In their formulation, each region `k` receives a budget share `α_k ∈ R_+` such that `∑_{k=1}^K α_k = 1`, ensuring that the entire budget is distributed (Nevat et al. 2022, pdf p. 15). **This is structurally the equalization-transfer model of [[Federation Research/Translating Political Constraints to Algorithmic Rules]]: replace regions with island provinces and the share `α_k` with the transfer share `T_i` [synthesis].** Their use of surrogate models to make the optimization tractable is covered in [[Operations Research vs Machine Learning]].

## Multi-criteria decision models (MCDM)

**de Steiguer et al. (2003, pdf p. 2)** survey MCDM for forestry and natural resources — where goals are incommensurable and stakeholder weights matter — noting that MCDM was `"first developed during World War II by the U.S. military for strategic decisionmaking"`. MCDM provides the weight-and-score counterpart to mathematical optimization: the federal planning problem can use MCDM to decide objective weights (a political/stakeholder process) and LP/GA to optimize given those weights (a technical process) [synthesis]. **Yan et al. (2026, pdf p. 1, 3)** implement this division by pairing AHP/entropy weighting with a multi-objective GA.

## The spatial layer of the federal model — synthesis

| Question | Model from this vault |
|---|---|
| Which islands get a facility? | p-median / fixed-charge MILP (Bearman et al. 2023, pdf p. 2, 4; van Willigen 2023, pdf p. 1) [synthesis] |
| Given fixed budget, who is covered? | MCLP (Bearman et al. 2023, pdf p. 2) — incomplete coverage captures the mainland–island trade-off [synthesis] |
| How to split the budget across islands? | Portfolio/shares allocation `∑ α_k = 1` (Nevat et al. 2022, pdf p. 15) = the transfer formula [synthesis] |
| How to weigh competing objectives? | Pareto frontier + MCDM methods (Luna et al. 2022, pdf p. 5; Steiguer et al. 2003, pdf p. 2; Yan et al. 2026, pdf p. 1, 3) [synthesis] |
| Distance basis for cost indices? | Euclidean distance × detour factor (1.2 for roads in van Willigen 2023, pdf p. 27 — see [[Synthetic Data Generation]]) [synthesis] |

## Related notes
- [[Mixed-Integer Linear Programming]] — the formulation class
- [[Synthetic Data Generation]] — van Willigen's instance-construction method
- [[Federation Research/How Federation Resources Planning Affected Archipelagos Nation]] — the geographic penalty these models formalize
- [[Federation Research/Translating Political Constraints to Algorithmic Rules]] — where the cost-of-provision index enters

## Sources
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `algorithm/300535.pdf`
- Luna et al. 2022 — *A multiobjective location-allocation model for day-care facilities planning* — `algorithm/pdf.pdf`
- Nevat et al. 2022 — *Urban Climate Risk Mitigation via Optimal Spatial Resource Allocation* — `algorithm/atmosphere-13-00439-v2.pdf`
- Steiguer et al. 2003 — *Multi-Criteria Decision Models for Forestry and Natural Resources Management: An Annotated Bibliography* — `algorithm/5437.pdf`
- Willigen 2023 — *The Multi-commodity Capacitated Discrete Location-allocation Model* — `algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`
- Yan et al. 2026 — *Construction of Multi-objective Resource Optimization Model Based on Improved Genetic Algorithm: A Case Study of Regional Water Resources Management* — `algorithm/3821966.3822019.pdf`

---

# Bahasa Indonesia

# Model Spasial dan Lokasi-Alokasi

> Basis sumber: Bearman et al. 2023 (AGILE GIScience, spopt p-median); van Willigen 2023 (Tesis MSc Wageningen, lokasi-alokasi berkapasitas multi-komoditas); Luna et al. 2022 (EMSS, fasilitas penitipan anak); Nevat et al. 2022 (*Atmosphere* 13, iklim perkotaan); de Steiguer et al. 2003 (USDA NE-307, MCDM); Yan et al. 2026 (AHP + GA). Lihat [[Summary of the Algorithmic Approach]].

Jika persoalan kepulauan dirangkum dalam satu kalimat, bunyinya adalah: **di mana fasilitas ditempatkan, dan siapa dilayani oleh fasilitas mana, ketika permintaan tersebar di banyak pulau?** Itulah tepat kelas persoalan lokasi-alokasi (*location-allocation*) [synthesis].

## Taksonomi

**Bearman et al. (2023, pdf p. 2)** menyatakan klasifikasi standarnya:

> Persoalan lokasi umumnya diklasifikasikan ke dalam tiga kategori: persoalan berbasis cakupan (*covering-based*), persoalan berbasis median (*median-based*), dan persoalan lainnya (Daskin, 2008). Persoalan berbasis cakupan dapat dibagi lagi menjadi Location Set Covering Problem (LSCP), Maximal Covering Location Problem (MCLP), dan persoalan lokasi p-centre. Persoalan berbasis median mencakup dua model utama: persoalan lokasi p-median, dan persoalan lokasi fasilitas berbiaya tetap (*fixed charge*) (Daskin, 2008). *(terjemahan dari Bearman et al. 2023, pdf p. 2)*

Serta cakupan praktis bidang ini:

> Lokasi-alokasi merupakan elemen kunci dalam SIG dan analisis jaringan, serta memiliki beragam aplikasi di sektor publik, swasta, dan akademik. *(terjemahan dari Bearman et al. 2023, pdf p. 1)*

| Model | Objektif (Bearman et al. 2023, pdf p. 2) | Makna kepulauan [synthesis] |
|---|---|---|
| **LSCP** | Meminimalkan fasilitas untuk mencakup seluruh permintaan | Setiap pulau terlayani — sering kali *infeasible* di bawah anggaran ketat [synthesis] |
| **MCLP** | Memaksimalkan permintaan tercakup dengan *p* fasilitas | Versi realistis yang terikat anggaran [synthesis] |
| **p-centre** | Meminimalkan jarak kasus terburuk | Keadilan *minimax* — ekstrem pemerataan [synthesis] |
| **p-median** | Meminimalkan total jarak/waktu tempuh | Efisiensi dengan pembobotan keadilan [synthesis] |
| **Fixed charge** | Meminimalkan biaya termasuk biaya pembukaan fasilitas | Menambahkan kendala anggaran modal [synthesis] |

## Model p-median — formulasi paling mudah ditransfer dalam korpus

**Bearman et al. (2023, pdf p. 4)** menyajikan model p-median berkapasitas secara lengkap, yang diselesaikan untuk penempatan mahasiswa-guru UCL melalui transportasi umum:

Objektif dan kendala (ditranskripsikan dari Bearman et al. 2023, pdf p. 4):

- Minimalkan `sum_{i=1}^n sum_{j=1}^m c_{ij} X_{ij}` (1)
- Dengan kendala:
  - `sum_{j=1}^m X_{ij} = 1`, untuk semua `i in I` (2)
  - `sum_{i=1}^n X_{ij} <= b_j`, untuk semua `j in J` (3)
  - `sum_{i=1}^n X_{ij} = b_j`, ketika `p_j = 1` (4)
  - `X_{ij} <= Y_j`, untuk semua `j in J` (5)

Dengan definisi variabel:

> `X_ij = 1`, jika siswa `i` ditempatkan ke sekolah `j`; `0`, jika tidak. `Y_j = 1`, jika sekolah `j` dipilih; `0`, jika tidak. *(terjemahan dari Bearman et al. 2023, pdf p. 4)*

Dibaca kendala demi kendala (Bearman et al. 2023, pdf p. 4): (2) setiap titik permintaan ditempatkan ke satu slot; (3) kapasitas fasilitas `b_j` dipatuhi; (4) fasilitas prapilih berprioritas 1 (`p_j = 1`) wajib dipenuhi; (5) penugasan hanya diizinkan ke fasilitas yang dibuka `Y_j`. Ini membentuk kerangka MILP untuk menentukan pulau mana yang mendapat klinik dan pulau mana dilayani klinik mana [synthesis].

> Model p-median dirancang untuk meminimalkan total jarak atau waktu tempuh pelanggan ke fasilitas terdekat (Serra dan Marianov, 1998). Model ini dapat memberikan solusi optimal bagi penempatan fasilitas berdasarkan permintaan dan lokasi yang ada. *(terjemahan dari Bearman et al. 2023, pdf p. 2)*

Diselesaikan dengan perangkat *open-source* — *solver* bawaan PuLP, yakni CBC — dengan waktu komputasi:

> Untuk menyelesaikan persoalan optimasi, kami menggunakan solver bawaan pulp, yaitu COIN-OR Branch and Cut Solver (CBC). Sebagai contoh, pada mata pelajaran bisnis terdapat total 19 siswa dan 38 sekolah yang menunggu dialokasikan, serta 4 sekolah prapilih yang wajib dipenuhi. Waktu perhitungannya adalah 0,2 detik menggunakan fungsi baru di spopt, pada lingkungan Python 3.8.3 di macOS 10.15.5. *(terjemahan dari Bearman et al. 2023, pdf p. 5)*

Tumpukan Python-nya mencakup `pandas, geopandas, NumPy, gurobipy, spopt` (Bearman et al. 2023, pdf p. 5), dan metrik hasilnya mudah dibaca pembuat kebijakan:

> Hasilnya ... menunjukkan peningkatan nyata pada waktu tempuh transportasi umum, dengan pengurangan total waktu tempuh sebesar 891 menit untuk sampel awal 93 siswa (9,58 menit per siswa). *(terjemahan dari Bearman et al. 2023, pdf p. 1)*

## Lokasi-alokasi berkapasitas multi-komoditas — saudara yang lebih sulit

**van Willigen (2023, pdf p. 1, 24, 36, 39)** memodelkan banyak komoditas dan kapasitas fasilitas secara bersamaan, membandingkan GA kustom empat tahap dengan Gurobi (`gurobipy`), dan menemukan bahwa heuristik kustom lebih cepat pada himpunan data berukuran sedang namun menunjukkan hasil beragam terhadap Gurobi pada himpunan data besar. Struktur multi-komoditas ini menjadi templat ketika berbagai jenis layanan (kesehatan, pendidikan, barang infrastruktur) mengalir melalui jaringan fasilitas kepulauan yang sama [synthesis].

## Lokasi sektor publik multi-objektif: kasus tempat penitipan anak

**Luna et al. (2022, pdf p. 5)** menyatakan formulasi umum persoalan multi-objektif:

> Formulasi umum persoalan multi-objektif dinyatakan sebagai berikut: *(terjemahan dari Luna et al. 2022, pdf p. 5)*

Minimalkan `F(x) = [F_1(x), F_2(x), ..., F_k(x)]^T`, `x in R^n` (16), dengan kendala `g_i(x) <= 0, i = 1,...,l` (17) dan `h_i(x) = 0, i = 1,...,m` (18) (Luna et al. 2022, pdf p. 5). Karena tujuan yang saling bertentangan umumnya tidak dapat diminimalkan sekaligus oleh satu titik:

> Suatu solusi x bersifat optimal Pareto apabila tidak mungkin berpindah dari titik tersebut untuk memperbaiki setidaknya satu fungsi objektif tanpa merugikan fungsi objektif lainnya. *(terjemahan dari Luna et al. 2022, pdf p. 5)*

Motivasi sektor publik mereka mencerminkan persoalan kendala fiskal:

> Salah satu perhatian organisasi publik di Meksiko adalah meningkatkan layanan kepada warga, namun pemotongan anggaran mendorong lembaga-lembaga ini mencari solusi yang sesuai dengan sumber daya mereka. Lokasi-alokasi fasilitas merupakan salah satu persoalan pengambilan keputusan terpenting, namun penerapannya masih jarang diteliti dalam konteks lembaga jaminan sosial sektor publik Meksiko. *(terjemahan dari Luna et al. 2022, pdf p. 1)*

Model mereka bertujuan meminimalkan biaya operasional dan jarak tempuh pengguna layanan sekaligus memaksimalkan permintaan yang tercakup, diselesaikan dengan LINGO 19.0 (Luna et al. 2022, pdf p. 1).

**Optimalitas Pareto adalah bentuk formal dari *trade-off*** — tidak ada satu titik pun yang memperbaiki semua tujuan tanpa menurunkan tujuan lain (Luna et al. 2022, pdf p. 5); perencana memilih di sepanjang front Pareto, yang memberi bahasa matematis bagi tujuh *trade-off* dalam [[Federation Research/Tradeoff With The Federation Resources Planning]] [synthesis].

## Alokasi spasial tanpa fasilitas: versi portofolio

**Nevat et al. (2022, pdf p. 15)** (risiko iklim perkotaan) mengalokasikan anggaran antarwilayah alih-alih fasilitas diskret — paling dekat dengan persoalan alokasi transfer:

> Pendekatan yang praktis dan umum untuk mengalokasikan dana adalah mempartisi domain fisik menjadi sejumlah hingga wilayah, lalu mengalokasikan dana ke setiap wilayah menurut suatu mekanisme keputusan. *(terjemahan dari Nevat et al. 2022, pdf p. 15)*

Dalam formulasinya, setiap wilayah `k` memperoleh porsi anggaran `α_k ∈ R_+` sedemikian sehingga `∑_{k=1}^K α_k = 1`, yang memastikan seluruh dana terdistribusi (Nevat et al. 2022, pdf p. 15). **Secara struktural ini adalah model transfer pemerataan dari [[Federation Research/Translating Political Constraints to Algorithmic Rules]]: ganti wilayah dengan provinsi kepulauan dan porsi `α_k` dengan porsi transfer `T_i` [synthesis].** Penggunaan model pengganti (*surrogate*) mereka untuk menjaga keterpecahan optimasi dibahas dalam [[Operations Research vs Machine Learning]].

## Model keputusan multi-kriteria (MCDM)

**de Steiguer et al. (2003, pdf p. 2)** meninjau MCDM untuk kehutanan dan sumber daya alam — di mana tujuan tidak sebanding dan bobot pemangku kepentingan menentukan — dengan mencatat bahwa MCDM pertama kali dikembangkan pada Perang Dunia II oleh militer AS untuk pengambilan keputusan strategis. MCDM menyediakan pasangan pembobotan-dan-penilaian bagi optimasi matematis: perencanaan federal dapat menggunakan MCDM untuk menetapkan bobot objektif (proses politik/pemangku kepentingan) dan LP/GA untuk mengoptimalkan berdasarkan bobot tersebut (proses teknis) [synthesis]. **Yan et al. (2026, pdf p. 1, 3)** menerapkan pembagian ini dengan memasangkan pembobotan AHP/entropi bersama GA multi-objektif.

## Lapisan spasial model federal — sintesis

| Pertanyaan | Model dari *vault* ini |
|---|---|
| Pulau mana yang mendapat fasilitas? | MILP p-median / *fixed-charge* (Bearman et al. 2023, pdf p. 2, 4; van Willigen 2023, pdf p. 1) [synthesis] |
| Dengan anggaran tetap, siapa yang tercakup? | MCLP (Bearman et al. 2023, pdf p. 2) — cakupan tak penuh menangkap *trade-off* daratan–pulau [synthesis] |
| Bagaimana membagi anggaran antarpulau? | Alokasi portofolio/porsi `∑ α_k = 1` (Nevat et al. 2022, pdf p. 15) = rumus transfer [synthesis] |
| Bagaimana menimbang objektif yang bersaing? | Front Pareto + metode MCDM (Luna et al. 2022, pdf p. 5; Steiguer et al. 2003, pdf p. 2; Yan et al. 2026, pdf p. 1, 3) [synthesis] |
| Basis jarak untuk indeks biaya? | Jarak Euclidean × faktor memutar (1,2 untuk jalan dalam van Willigen 2023, pdf p. 27 — lihat [[Synthetic Data Generation]]) [synthesis] |

## Catatan terkait
- [[Mixed-Integer Linear Programming]] — kelas formulasinya
- [[Synthetic Data Generation]] — metode konstruksi instans van Willigen
- [[Federation Research/How Federation Resources Planning Affected Archipelagos Nation]] — penalti geografis yang diformalkan model-model ini
- [[Federation Research/Translating Political Constraints to Algorithmic Rules]] — tempat masuknya indeks biaya penyediaan
