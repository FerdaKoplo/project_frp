---
audit: verified
audit_date: 2026-12-06
---
# Go Integration Strategy

> **Status: architecture decision, adopted.** The corpus contains zero Go material — the solver stack there is Python (`pandas`, `geopandas`, `NumPy`, `gurobipy`, `spopt`, and PuLP/CBC inside `spopt`; Bearman et al. 2023, pdf p. 5), MATLAB with CPLEX (Ishimatsu et al. 2013, pdf p. 11), LINGO (Wang 1997, pdf p. 61; Luna et al. 2022, pdf p. 6), FICO Xpress (Yao 2023, pdf p. 6), and Gurobi (Willigen 2023, pdf p. 18, 24). Go enters as the **adapter layer**, not as the solver language `[external]`. Corpus facts below are cited; the adapter design is the author's architectural choice `[external]`.

## The decision

```
input.json ──▶ [Go adapter :8001] ──▶ [Python :8000] ──▶ output.json
                   │                     │
                   │ HTTP/JSON           │ NumPy → PuLP/CBC → solution
                   │ validation          │
                   │ α-sweep batching    │
                   └─────────────────────┘
                         serves to Svelte
```

Python never listens on a public port, and Go never formulates an LP [external].

## Why the split

**Python keeps the corpus's solver stack.** Bearman et al. (2023, pdf p. 5) list `"pandas, geopandas, NumPy, gurobipy, spopt"` and note that `spopt` uses PuLP's default solver, COIN-OR Branch and Cut (CBC) (Bearman et al. 2023, pdf p. 5); Willigen (2023, pdf p. 18, 24) uses Gurobi as the benchmark solver. Solvers are the computational core: CBC (open-source), Gurobi, FICO Xpress, LINGO, and CPLEX — as Nordström (2024, pdf p. 9) summarizes: `"E.g., CPLEX [CPL] (historically), Gurobi [Gur], and FICO Xpress [FIC]"` while `"Academic solvers like SCIP [SCI] and HiGHS [HiG] are excellent but not as good"`.

**Go owns the boundary.** Its strengths are the ones the pipeline actually needs `[external]`:

| Go responsibility | Why Go |
|---|---|
| Single static binary | deployment simplicity vs. a Python environment `[external]` |
| Concurrency | parallel α-sweep runs (`T_i = α·Need + (1−α)·CapacityGap − Effort` across many α), parallel GA populations `[external]` |
| HTTP + JSON | native, stdlib-only — no framework needed `[external]` |
| Request validation | the trust boundary where malformed input is rejected `[external]` |

**Python owns the formulation and solve.** NumPy assembles `A`, `b`, `c`; PuLP hands them to CBC/Gurobi (Bearman et al. 2023, pdf p. 5) `[synthesis]`.

## No database

The algorithm is a **pure function over one JSON document** `[external]`:

```
input.json  =>  algorithm  =>  output.json
```

Stateless, deterministic, git-diffable `[external]`. The input file ships with the run; the output is verifiable by anyone with the snapshot. A database would add migrations, lifecycle, and state for zero algorithmic benefit `[external]`. See [[Vector Math with NumPy]].

## The formula survives the language split

The transfer computation is `[synthesis]`:

```
T = α · need + (1−α) · (cap_std − cap) − effort
```

Five operations over published vectors — implementable identically in either language `[synthesis]`. This matters for the replicability requirement from Haque et al. (2026, pdf p. 78, Box 11):

> "Any official or private citizen must be able to easily duplicate calculations." (Haque et al. 2026, pdf p. 78)

A formula that depends on a specific solver or library is not duplicable; a formula that is arithmetic over published vectors is. **The adapter split is therefore defensible where the formula is arithmetic** — and it is genuinely needed only for the MILP facility-siting layer `[synthesis]`.

## Route for the MILP layer

**Route 1 (adopted): Go writes the instance JSON, calls a Python solver worker, reads back the solution** `[external]`. Solver of record stays CBC/Gurobi per the corpus (Bearman et al. 2023, pdf p. 5; Willigen 2023, pdf p. 24). The Go service owns the request; the Python side receives a validated instance and returns a solution document `[external]`.

**Route 2 (not adopted): Go solver bindings** (C bindings to CBC/HiGHS) `[external]`. One binary, but adds an untested dependency edge — against the corpus's own reproducibility posture (Bearman et al. 2023, pdf p. 5) `[synthesis]`.

**Decision rule:** route 1 unless there is a measured reason to move [external]. The paper's contribution is the model and the formula, not the deployment [synthesis].

## Reproducibility posture

Bearman et al. (2023, pdf p. 5) describe a workflow with GitHub, a Zenodo DOI, and a Jupyter Notebook. The adapter does not weaken this — it strengthens it, because the JSON instance is a first-class, citable artefact: a reviewer can re-run the exact instance against the exact solver and get the same allocation `[synthesis]`.

## Related notes
- [[Vector Math with NumPy]] — the NumPy layer inside Python
- [[Resource Allocation with PuLP]] — the corpus-supported implementation
- [[Svelte Visualization Data Contract]] — the JSON the adapter serves
- [[Summary of the Algorithmic Approach]] — the architecture this slots into

## Sources
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `journals/algorithm/300535.pdf`
- Haque et al. 2026 — *Strengthening Fiscal Federalism in Pakistan* — `journals/federation/P507205-d279e611-c636-411a-949c-875c1a4c8c30.pdf`
- Ishimatsu et al. 2013 — *A Generalized Multi-Commodity Network Flow Model for Space Exploration Logistics* — `journals/algorithm/ishimatsu2013.pdf`
- Luna et al. 2022 — *A multiobjective location-allocation model for day-care facilities planning* — `journals/algorithm/pdf.pdf`
- Nordström 2024 — *Tutorial on Mixed Integer Linear Programming (MIP) and Pseudo-Boolean Optimization* — `journals/algorithm/SLOPPY24_Tutorial_4_PBandMIP.pdf`
- Wang 1997 — *An integrated resource planning model for utilities with quantified outage costs* — `journals/algorithm/Wang_ISU-1997-W352.pdf`
- Willigen 2023 — *The Multi-commodity Capacitated Discrete Location-allocation Model* — `journals/algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`
- Yao 2023 — *A Mixed-Integer Linear Programming Model for University Course Timetabling Problems* — `journals/algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

## To verify
- [external] Go adapter architecture (HTTP/JSON boundary on `:8001`, stdlib `encoding/json`, static binary, α-sweep concurrency, no-database JSON pure-function design, Route 1 vs. Route 2 C-binding trade-off) — absent from the corpus; author's engineering design.

---

# Bahasa Indonesia

# Strategi Integrasi Go

> **Status: keputusan arsitektur, diadopsi.** Korpus tidak memuat materi tentang Go sama sekali — tumpukan *solver* di dalam korpus terdiri atas Python (`pandas`, `geopandas`, `NumPy`, `gurobipy`, `spopt`, serta PuLP/CBC di dalam `spopt`; Bearman et al. 2023, pdf p. 5), MATLAB dengan CPLEX (Ishimatsu et al. 2013, pdf p. 11), LINGO (Wang 1997, pdf p. 61; Luna et al. 2022, pdf p. 6), FICO Xpress (Yao 2023, pdf p. 6), dan Gurobi (Willigen 2023, pdf p. 18, 24). Go masuk sebagai **lapisan adaptor**, bukan sebagai bahasa *solver* `[external]`. Fakta korpus di bawah ini dikutip; rancangan adaptor adalah pilihan arsitektural penulis `[external]`.

## Keputusan

```
input.json ──▶ [Go adapter :8001] ──▶ [Python :8000] ──▶ output.json
                   │                     │
                   │ HTTP/JSON           │ NumPy → PuLP/CBC → solution
                   │ validation          │
                   │ α-sweep batching    │
                   └─────────────────────┘
                         serves to Svelte
```

Python tidak pernah mendengarkan pada port publik, dan Go tidak pernah memformulasikan LP `[external]`.

## Mengapa dipisah

**Python mempertahankan tumpukan *solver* korpus.** Bearman et al. (2023, pdf p. 5) menyebutkan `"pandas, geopandas, NumPy, gurobipy, spopt"` dan mencatat bahwa `spopt` menggunakan *solver* bawaan PuLP, yaitu COIN-OR Branch and Cut (CBC) (Bearman et al. 2023, pdf p. 5); Willigen (2023, pdf p. 18, 24) menggunakan Gurobi sebagai *solver* pembanding. *Solver* merupakan inti komputasional: CBC (*open-source*), Gurobi, FICO Xpress, LINGO, dan CPLEX — sebagaimana dirangkum Nordström (2024, pdf p. 9):

> Misalnya, CPLEX [CPL] (secara historis), Gurobi [Gur], dan FICO Xpress [FIC] *(terjemahan dari Nordström 2024, pdf p. 9)*

sementara:

> Solver akademik seperti SCIP [SCI] dan HiGHS [HiG] sangat baik tetapi tidak sebaik itu *(terjemahan dari Nordström 2024, pdf p. 9)*

**Go memegang batas sistem (*boundary*).** Keunggulannya adalah hal-hal yang memang dibutuhkan oleh *pipeline* `[external]`:

| Tanggung jawab Go | Alasan memilih Go |
|---|---|
| Biner statis tunggal | kesederhanaan *deployment* dibanding lingkungan Python `[external]` |
| Konkurensi | eksekusi paralel sapuan α (`T_i = α·Need + (1−α)·CapacityGap − Effort` di berbagai α), populasi GA paralel `[external]` |
| HTTP + JSON | bawaan pustaka standar — tidak memerlukan *framework* `[external]` |
| Validasi permintaan | batas kepercayaan tempat masukan yang tidak valid ditolak `[external]` |

**Python memegang formulasi dan penyelesaian.** NumPy menyusun `A`, `b`, `c`; PuLP menyerahkannya ke CBC/Gurobi (Bearman et al. 2023, pdf p. 5) `[synthesis]`.

## Tanpa basis data

Algoritma ini adalah **fungsi murni atas satu dokumen JSON** `[external]`:

```
input.json  =>  algorithm  =>  output.json
```

Tanpa status (*stateless*), deterministik, dan dapat di-*diff* dengan Git `[external]`. Berkas masukan dikirim bersama hasil eksekusi; keluarannya dapat diverifikasi oleh siapa saja yang memiliki *snapshot* tersebut. Basis data hanya akan menambah migrasi, siklus hidup, dan status tanpa manfaat algoritmik `[external]`. Lihat [[Vector Math with NumPy]].

## Formula bertahan melintasi pemisahan bahasa

Perhitungan transfer adalah `[synthesis]`:

```
T = α · need + (1−α) · (cap_std − cap) − effort
```

Lima operasi atas vektor yang dipublikasikan — dapat diimplementasikan secara identik di kedua bahasa `[synthesis]`. Hal ini penting bagi syarat replikabilitas dari Haque et al. (2026, pdf p. 78, Box 11):

> Pejabat mana pun atau warga negara biasa harus dapat dengan mudah menduplikasi perhitungan. *(terjemahan dari Haque et al. 2026, pdf p. 78)*

Formula yang bergantung pada *solver* atau pustaka tertentu tidak dapat diduplikasi; formula yang berupa aritmetika atas vektor terpublikasi dapat diduplikasi. **Oleh karena itu, pemisahan adaptor dapat dipertanggungjawabkan pada bagian formula aritmetika** — dan lapisan adaptor ini sesungguhnya hanya dibutuhkan untuk lapisan penempatan fasilitas MILP `[synthesis]`.

## Rute untuk lapisan MILP

**Rute 1 (diadopsi): Go menulis JSON instans, memanggil *worker solver* Python, lalu membaca kembali solusinya** `[external]`. *Solver* acuan tetap CBC/Gurobi sesuai korpus (Bearman et al. 2023, pdf p. 5; Willigen 2023, pdf p. 24). Layanan Go memegang permintaan; sisi Python menerima instans tervalidasi dan mengembalikan dokumen solusi `[external]`.

**Rute 2 (tidak diadopsi): *binding solver* di Go** (*binding* C ke CBC/HiGHS) `[external]`. Menghasilkan satu biner, tetapi menambah ketergantungan yang belum teruji — bertentangan dengan postur reproduktifitas korpus (Bearman et al. 2023, pdf p. 5) `[synthesis]`.

**Aturan keputusan:** gunakan rute 1 kecuali ada alasan terukur untuk berpindah `[external]`. Kontribusi makalah ini adalah model dan formulanya, bukan *deployment*-nya `[synthesis]`.

## Postur reproduktifitas

Bearman et al. (2023, pdf p. 5) menjelaskan alur kerja dengan GitHub, DOI Zenodo, dan Jupyter Notebook. Adaptor ini tidak melemahkan hal tersebut — justru memperkuatnya, karena instans JSON menjadi artefak kelas satu yang dapat dikutip: peninjau dapat menjalankan ulang instans yang persis sama terhadap *solver* yang persis sama dan memperoleh alokasi yang sama `[synthesis]`.

## Catatan terkait
- [[Vector Math with NumPy]] — lapisan NumPy di dalam Python
- [[Resource Allocation with PuLP]] — implementasi yang didukung korpus
- [[Svelte Visualization Data Contract]] — JSON yang disajikan oleh adaptor
- [[Summary of the Algorithmic Approach]] — arsitektur tempat strategi ini berada
