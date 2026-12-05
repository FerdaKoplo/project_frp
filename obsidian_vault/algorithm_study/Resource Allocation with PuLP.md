---
audit: verified
audit_date: 2026-12-06
---
# Resource Allocation with PuLP

> Source basis: Bearman et al. 2023 (AGILE GIScience 4, spopt p-median) — the corpus's only PuLP file; plus van Willigen 2023, Yao 2023, Luna et al. 2022, Ishimatsu et al. 2013, Mitiku 2025, Goldberg et al. 1990, and Swanson et al. n.d. for solver comparisons. General PuLP API details not stated in Bearman et al. (2023) are tagged [external]. See [[Summary of the Algorithmic Approach]].

**PuLP** is an open-source Python LP/MILP modeller [external] — providing a lightweight path from a mathematical formulation to a solved allocation [synthesis]. In this corpus it appears in one study: the `spopt` location-allocation model (Bearman et al. 2023, pdf p. 5).

## PuLP in the corpus — the single anchor

**Bearman et al. (2023, pdf p. 5)** built a capacitated p-median school-placement model inside the **spopt** (spatial optimisation) package and solved it with PuLP's default solver:

> "To solve the optimisation problem, we use the default solver of pulp, which is COIN-OR Branch and Cut Solver (CBC). Take an example, when studying the business subject, there are in total 19 students and 38 schools waiting to be allocated, and 4 predefined schools that must be fulfilled. The calculation time is 0.2 seconds by using the new function in spopt, under the environment of Python 3.8.3 in macOS 10.15.5." (Bearman et al. 2023, pdf p. 5)

Two corpus-grounded facts: **CBC (COIN-OR Branch and Cut) is PuLP's default solver**, and a small MILP instance (19 demand points, 38 facilities) solves in **0.2 seconds** (Bearman et al. 2023, pdf p. 5). The full Python stack of that paper:

> "The work is currently being undertaken in Python, making use of the pandas, geopandas, NumPy, gurobipy, spopt, filelock, pyarrow, pyrate-limiter, and requests libraries." (Bearman et al. 2023, pdf p. 5)

And its reproducibility posture — code via GitHub + Zenodo DOI, workflow as Jupyter Notebook, and anonymised sample data because the original is confidential:

> "Research data and code supporting this publication will be available via a GitHub repository including a reproducible example. This will be linked to a DOI generated through Zenodo. The computational workflow supporting the location-allocation work in the spopt library will be available as a Jupyter Notebook. The original data we are using is confidential data from UCL IOE ... A sample data set will be provided with anonymised and randomised data which can be used to demonstrate the usefulness of the app and library developments." (Bearman et al. 2023, pdf p. 5)

**This provides a practical template for the archipelagic model's open-science packaging** — and the anonymised-sample release offers a pattern for handling confidential fiscal microdata [synthesis].

## Why PuLP is a candidate default for this vault

*(General PuLP properties below are [external] — verify against PuLP documentation.)*

| Property | Value for the federal model |
|---|---|
| Pure Python, pip-installable [external] | No commercial licence server required — aligns with the replicability rule in [[Federation Research/Translating Political Constraints to Algorithmic Rules]] [synthesis] |
| LP **and** MILP support [external] | Covers both the transfer formula (LP) and the facility-siting layer (MILP) [synthesis] |
| Multiple solver backends [external] | CBC default (Bearman et al. 2023, pdf p. 5); can also interface with Gurobi/CPLEX if available [external] |
| Model-as-code [external] | The formula is a legible artefact, auditable line by line [synthesis] |

**Alternative solvers in the corpus:** Gurobi (`gurobipy` — van Willigen 2023, pdf p. 24; Bearman et al. 2023, pdf p. 5), FICO Xpress (Yao 2023, pdf p. 6, 27), LINGO 19.0 (Luna et al. 2022, pdf p. 1), and MATLAB `cplexlp` (Ishimatsu et al. 2013, pdf p. 11, 18). For an open, replicable public formula, PuLP+CBC is the corpus's only open-source LP/MILP solver stack [synthesis].

## How an LP model maps to PuLP — the corpus-derived skeleton

The p-median formulation from **Bearman et al. (2023, pdf p. 4)** gives the algebraic structure:

- Minimize `sum_{i=1}^n sum_{j=1}^m c_{ij} X_{ij}` (1)
- Subject to:
  - `sum_{j=1}^m X_{ij} = 1`, for all `i in I` (2)
  - `sum_{i=1}^n X_{ij} <= b_j`, for all `j in J` (3)
  - `sum_{i=1}^n X_{ij} = b_j`, when `p_j = 1` (4)
  - `X_{ij} <= Y_j`, for all `j in J` (5)

With decision variables:

> "X_ij = 1, if student i is assigned to school j; 0, otherwise. Y_j = 1, if school j is selected; 0, otherwise." (Bearman et al. 2023, pdf p. 4)

In PuLP syntax (`LpProblem` with `LpMinimize`, `LpVariable.dicts` for `X_ij`/`Y_j` with `cat='Binary'`, `prob +=` for objective and constraints, `solve(PULP_CBC_CMD())`) [external], the constraint list mirrors the hard/soft distinction of Yao (2023, pdf p. 8) ([[Modeling Federal Constraints & Penalties]]): hard rules become `prob +=` constraints, while soft rules become penalty terms in the objective [synthesis].

## What PuLP does *not* cover (limits)

- **No network-flow specialization [external].** For large single-commodity transshipment, specialized network-flow algorithms are faster than general LP (see [[Network Flow Algorithms]] — Goldberg et al. 1990; Swanson et al. n.d.).
- **No native multi-objective support [external].** Approximating Pareto frontiers (Luna et al. 2022, pdf p. 5) requires weighted sums — such as the α-weight in the synthesis formula `T_i = α·Need + (1-α)·CapacityGap − Effort` — or repeated solves [synthesis].
- **Not a graph library [external].** Graph construction requires a separate library such as NetworkX, which is **absent from this corpus** (see [[Graph Modeling with NetworkX]]).

## Resource-allocation models in this corpus, by tool

| Application | Tool | Source |
|---|---|---|
| Capacitated p-median (school placement) | PuLP/CBC inside `spopt` | Bearman et al. 2023, pdf p. 5 |
| Multi-commodity location-allocation | Gurobi (`gurobipy`) + custom GA | van Willigen 2023, pdf p. 24 |
| University timetabling | FICO Xpress | Yao 2023, pdf p. 6, 27 |
| Day-care multiobjective location | LINGO 19.0 | Luna et al. 2022, pdf p. 1 |
| Space logistics MCNF | MATLAB `cplexlp` | Ishimatsu et al. 2013, pdf p. 11 |
| Assignment problem (metal workshop) | Hungarian algorithm (no solver) | Mitiku 2025, pdf p. 1 |

## Action items before the paper

1. Build a small PuLP prototype of `T_i` allocation (LP with Israel & Lund preprocessor weights — [[Modeling Federal Constraints & Penalties]]) [synthesis].
2. Verify PuLP API details (`LpProblem`, `LpVariable.dicts`, `PULP_CBC_CMD`) against official documentation [external].
3. Benchmark CBC solve time on a synthetic archipelagic instance from [[Synthetic Data Generation]] [synthesis].

## Related notes
- [[Spatial and Location-Allocation Models]] — the p-median application
- [[Modeling Federal Constraints & Penalties]] — what goes in the constraint list
- [[Synthetic Data Generation]] — test instances for the PuLP model

## Sources
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `algorithm/300535.pdf`
- Goldberg et al. 1990 — *Network Flow Algorithms* — `algorithm/Network.Flow.Algorithms.pdf`
- Ishimatsu et al. 2013 — *A Generalized Multi-Commodity Network Flow Model for Space Exploration Logistics* — `algorithm/ishimatsu2013.pdf`
- Luna et al. 2022 — *A multiobjective location-allocation model for day-care facilities planning* — `algorithm/pdf.pdf`
- Mitiku 2025 — *Optimizing Resource Utilization Using an Assignment Model in Case of Metal Workshop Operation* — `algorithm/10.22105_jarie.2024.454042.1608.pdf`
- Swanson et al. n.d. — *Education Series #4: An 'Out-of-Kilter' Network Tutorial* — `algorithm/1216978.1216980.pdf`
- Willigen 2023 — *The Multi-commodity Capacitated Discrete Location-allocation Model* — `algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`
- Yao 2023 — *A Mixed-Integer Linear Programming Model for University Course Timetabling Problems* — `algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

## To verify
- [external] PuLP API details (`LpProblem`, `LpVariable.dicts`, `PULP_CBC_CMD`, `pip` installation, solver backends, and lack of native multi-objective / network-simplex specialization) — check official PuLP documentation.
- [external] NetworkX for graph construction (corpus-absent).

---

# Bahasa Indonesia

# Alokasi Sumber Daya dengan PuLP

> Basis sumber: Bearman et al. 2023 (AGILE GIScience 4, spopt p-median) — satu-satunya berkas PuLP dalam korpus; ditambah van Willigen 2023, Yao 2023, Luna et al. 2022, Ishimatsu et al. 2013, Mitiku 2025, Goldberg et al. 1990, dan Swanson et al. n.d. untuk perbandingan *solver*. Detail API PuLP umum yang tidak tercantum dalam Bearman et al. (2023) ditandai [external]. Lihat [[Summary of the Algorithmic Approach]].

**PuLP** adalah pemodel LP/MILP Python sumber terbuka [external] — menyediakan jalur ringan dari formulasi matematis menuju alokasi terpecahkan [synthesis]. Dalam korpus ini, PuLP muncul pada satu studi: model lokasi-alokasi `spopt` (Bearman et al. 2023, pdf p. 5).

## PuLP dalam korpus — jangkar tunggal

**Bearman et al. (2023, pdf p. 5)** membangun model p-median berkapasitas untuk penempatan sekolah di dalam paket **spopt** (*spatial optimisation*) dan menyelesaikannya dengan *solver* bawaan PuLP:

> Untuk menyelesaikan persoalan optimasi, kami menggunakan solver bawaan pulp, yaitu COIN-OR Branch and Cut Solver (CBC). Sebagai contoh, pada mata pelajaran bisnis terdapat total 19 siswa dan 38 sekolah yang menunggu dialokasikan, serta 4 sekolah prapilih yang wajib dipenuhi. Waktu perhitungannya adalah 0,2 detik menggunakan fungsi baru di spopt, pada lingkungan Python 3.8.3 di macOS 10.15.5. *(terjemahan dari Bearman et al. 2023, pdf p. 5)*

Dua fakta dari korpus: **CBC (COIN-OR Branch and Cut) adalah *solver* bawaan PuLP**, dan instans MILP kecil (19 titik permintaan, 38 fasilitas) selesai dalam **0,2 detik** (Bearman et al. 2023, pdf p. 5). Tumpukan Python lengkap makalah tersebut:

> Pekerjaan ini dilakukan di Python dengan memanfaatkan pustaka pandas, geopandas, NumPy, gurobipy, spopt, filelock, pyarrow, pyrate-limiter, dan requests. *(terjemahan dari Bearman et al. 2023, pdf p. 5)*

Serta sikap replikabilitasnya — kode melalui GitHub + DOI Zenodo, alur kerja berupa Jupyter Notebook, dan sampel data teranonimkan karena data asli bersifat rahasia:

> Data penelitian dan kode pendukung publikasi ini akan tersedia melalui repositori GitHub beserta contoh yang dapat direplikasi, ditautkan ke DOI melalui Zenodo. Alur kerja komputasi pendukung lokasi-alokasi pada pustaka spopt akan tersedia sebagai Jupyter Notebook. Data asli yang kami gunakan adalah data rahasia dari UCL IOE ... Himpunan data sampel yang dianonimkan dan diacak akan disediakan untuk mendemonstrasikan kegunaan aplikasi dan pengembangan pustaka. *(terjemahan dari Bearman et al. 2023, pdf p. 5)*

**Ini memberi templat praktis untuk pengemasan sains terbuka model kepulauan** — dan rilis sampel teranonimkan memberi pola untuk menangani mikrodata fiskal yang rahasia [synthesis].

## Mengapa PuLP menjadi kandidat bawaan bagi *vault* ini

*(Sifat umum PuLP di bawah ini bersifat [external] — verifikasi terhadap dokumentasi PuLP.)*

| Sifat | Nilai bagi model federal |
|---|---|
| Python murni, dapat diinstal via `pip` [external] | Tanpa server lisensi komersial — selaras dengan aturan replikabilitas dalam [[Federation Research/Translating Political Constraints to Algorithmic Rules]] [synthesis] |
| Dukungan LP **dan** MILP [external] | Mencakup rumus transfer (LP) maupun lapisan penempatan fasilitas (MILP) [synthesis] |
| Banyak *backend solver* [external] | Bawaan CBC (Bearman et al. 2023, pdf p. 5); dapat memanggil Gurobi/CPLEX jika tersedia [external] |
| Model sebagai kode [external] | Rumus menjadi artefak yang terbaca dan dapat diaudit baris demi baris [synthesis] |

**Solver alternatif dalam korpus:** Gurobi (`gurobipy` — van Willigen 2023, pdf p. 24; Bearman et al. 2023, pdf p. 5), FICO Xpress (Yao 2023, pdf p. 6, 27), LINGO 19.0 (Luna et al. 2022, pdf p. 1), dan MATLAB `cplexlp` (Ishimatsu et al. 2013, pdf p. 11, 18). Untuk rumus publik yang terbuka dan dapat direplikasi, PuLP+CBC adalah satu-satunya tumpukan *solver* LP/MILP sumber terbuka di korpus [synthesis].

## Pemetaan model LP ke PuLP — kerangka dari korpus

Formulasi p-median dari **Bearman et al. (2023, pdf p. 4)** memberi struktur aljabarnya:

- Minimalkan `sum_{i=1}^n sum_{j=1}^m c_{ij} X_{ij}` (1)
- Dengan kendala:
  - `sum_{j=1}^m X_{ij} = 1`, untuk semua `i in I` (2)
  - `sum_{i=1}^n X_{ij} <= b_j`, untuk semua `j in J` (3)
  - `sum_{i=1}^n X_{ij} = b_j`, ketika `p_j = 1` (4)
  - `X_{ij} <= Y_j`, untuk semua `j in J` (5)

Dengan variabel keputusan:

> `X_ij = 1`, jika siswa `i` ditempatkan ke sekolah `j`; `0`, jika tidak. `Y_j = 1`, jika sekolah `j` dipilih; `0`, jika tidak. *(terjemahan dari Bearman et al. 2023, pdf p. 4)*

Dalam sintaks PuLP (`LpProblem` dengan `LpMinimize`, `LpVariable.dicts` untuk `X_ij`/`Y_j` dengan `cat='Binary'`, `prob +=` untuk objektif dan kendala, `solve(PULP_CBC_CMD())`) [external], daftar kendala mencerminkan pembedaan keras/lunak Yao (2023, pdf p. 8) ([[Modeling Federal Constraints & Penalties]]): aturan keras menjadi kendala `prob +=`, sedangkan aturan lunak menjadi suku penalti dalam objektif [synthesis].

## Apa yang *tidak* dicakup PuLP (keterbatasan)

- **Tanpa spesialisasi aliran jaringan [external].** Untuk *transshipment* komoditas tunggal berskala besar, algoritma aliran jaringan khusus jauh lebih cepat daripada LP umum (lihat [[Network Flow Algorithms]] — Goldberg et al. 1990; Swanson et al. n.d.).
- **Tanpa dukungan multi-objektif bawaan [external].** Mengaproksimasi front Pareto (Luna et al. 2022, pdf p. 5) memerlukan penjumlahan berbobot — seperti bobot `α` pada rumus sintesis `T_i = α·Need + (1-α)·CapacityGap − Effort` — atau pemecahan berulang [synthesis].
- **Bukan pustaka graf [external].** Konstruksi graf memerlukan pustaka terpisah seperti NetworkX, yang **tidak ada dalam korpus ini** (lihat [[Graph Modeling with NetworkX]]).

## Model alokasi sumber daya dalam korpus, menurut perangkat

| Aplikasi | Perangkat | Sumber |
|---|---|---|
| p-median berkapasitas (penempatan sekolah) | PuLP/CBC di dalam `spopt` | Bearman et al. 2023, pdf p. 5 |
| Lokasi-alokasi multi-komoditas | Gurobi (`gurobipy`) + GA kustom | van Willigen 2023, pdf p. 24 |
| Penjadwalan universitas | FICO Xpress | Yao 2023, pdf p. 6, 27 |
| Lokasi multi-objektif penitipan anak | LINGO 19.0 | Luna et al. 2022, pdf p. 1 |
| MCNF logistik luar angkasa | MATLAB `cplexlp` | Ishimatsu et al. 2013, pdf p. 11 |
| Persoalan penugasan (bengkel logam) | Algoritma Hungarian (tanpa *solver*) | Mitiku 2025, pdf p. 1 |

## Tindak lanjut sebelum makalah

1. Bangun prototipe PuLP kecil untuk alokasi `T_i` (LP dengan bobot prapemroses Israel & Lund — [[Modeling Federal Constraints & Penalties]]) [synthesis].
2. Verifikasi detail API PuLP (`LpProblem`, `LpVariable.dicts`, `PULP_CBC_CMD`) terhadap dokumentasi resmi [external].
3. Uji waktu komputasi CBC pada instans kepulauan sintetis dari [[Synthetic Data Generation]] [synthesis].

## Catatan terkait
- [[Spatial and Location-Allocation Models]] — aplikasi p-median
- [[Modeling Federal Constraints & Penalties]] — isi daftar kendala
- [[Synthetic Data Generation]] — instans uji untuk model PuLP
