---
audit: verified
audit_date: 2026-12-06
---
# Vector Math with NumPy

> The federal allocation model is an **optimization algorithm**, not a machine learning model `[synthesis]`. There is no training, no learned weights, no fitting to data `[synthesis]`. The "vectors" are the LP's input data and decision variables — NumPy is how the algorithm assembles them, JSON is how they enter and leave `[external]`. See [[Summary of the Algorithmic Approach]] and [[Go Integration Strategy]].

## The mental model

```
input.json  →  [Go adapter]  →  [Python: NumPy + PuLP]  →  output.json
```

- **JSON in** — provinces, need, capacity, effort, pool, α `[synthesis]`. No database, no server; the algorithm is a pure function over one document `[external]`.
- **Python** — builds the LP's `A`, `b`, `c` as arrays (NumPy), hands them to PuLP/CBC to solve `[external]` (note: Bearman et al. 2023, pdf p. 5 similarly use Python with `NumPy` and `PuLP`'s default solver `CBC` for location-allocation).
- **JSON out** — the allocation `T`, the objective value, the duals `[synthesis]`.
- **Go** — the adapter: owns the HTTP boundary, JSON validation, batching the α-sweep, and feeding instances to Python [external]. Python never talks to the outside world [external].

This is load-bearing architecture, not a style choice — see [[Go Integration Strategy]]: Go owns the boundary, Python owns the solve `[external]`.

## What NumPy actually does here

Four jobs, nothing more `[external]`:

| Job | Code | Why it's on NumPy |
|---|---|---|
| Hold the instance | `need = np.array(d["provinces"]["need"])` | one vector, one province per element `[external]` |
| Build LP inputs | `A = np.vstack([need, cap]); b = np.array([pool])` | `Ax ≤ b` is array assembly `[external]` |
| Vectorize the formula [synthesis] | `T = a*need + (1-a)*(cap_std - cap) - effort` | every province in one expression [synthesis] |
| Distances for siting | `np.linalg.norm(p - q)` for the cost matrix `c_ij` | Euclidean distance basis, analogous to `Cij` in Willigen (2023, pdf p. 27) `[external]` |

That's the full scope. No heavy numerical linear algebra — **CBC/Gurobi do that internally** (Bearman et al. 2023, pdf p. 5 use PuLP's CBC and `gurobipy`; Willigen 2023, pdf p. 27 uses Gurobi). NumPy's role here is formula transparency: the code reads as the formula, so a reviewer audits the line, not a loop `[synthesis]`.

## The algorithm, not a model

The distinction that keeps this note honest `[synthesis]`:

| | ML (what this is NOT) | OR algorithm (what this IS) |
|---|---|---|
| Data role | training set to learn from | **parameters of a fixed formula** `[synthesis]` |
| Numbers | learned weights | objective coefficients, constraint RHS `[synthesis]` |
| Output | predictions | one optimal allocation (Ishimatsu et al. 2013, pdf p. 11) |
| Determinism | no | **yes — same JSON in, same JSON out** `[synthesis]` |

The formula `T = α·need + (1−α)·(cap_std − cap) − effort` is arithmetic over published vectors `[synthesis]`. Haque et al.'s (2026, pdf p. 78) replicability requirement applies directly:

> "Any official or private citizen must be able to easily duplicate calculations done by the NFC Secretariat." (Haque et al. 2026, pdf p. 78)

A deterministic algorithm over a versioned JSON snapshot is directly duplicable: git-diffable input plus deterministic output forms an auditable trail `[synthesis]`.

## Why JSON, not a database

- **Stateless** — the algorithm carries no state between runs; nothing to persist `[external]`
- **Reproducible** — the input file ships with the run; anyone re-runs it `[external]`
- **Diffable** — a change in province data is a git diff, not a migration `[external]`
- **Portable** — Go reads/writes JSON natively; the contract in [[Svelte Visualization Data Contract]] is already JSON-shaped `[external]`

A DB adds lifecycle, migrations, and state for zero algorithmic benefit `[external]`. The data contract is a document, so it stays documents `[external]`.

## The scaling footnote

One real numerical caution appears twice in the corpus:

- **Open University M373 (pdf p. 9)** notes that the simplex method involves solving systems of linear equations based on the linear constraints, and warns that `"badly scaled systems can lead to poor numerical solutions"` (Open University M373, pdf p. 9).

This is **solver conditioning**, not data preprocessing: if `need` is in billions and `effort` in percent, the LP is badly conditioned before anything is solved `[synthesis]`. Normalize the units when building the arrays (Open University M373, pdf p. 9 advises simple scaling of the objective function and constraints to avoid very large or very small coefficients while keeping them dimensionally consistent). A footnote-level concern, not a design driver `[synthesis]`.

- **Israel et al. (1999, pdf p. 1)** likewise note that selecting arbitrarily large unit-cost coefficients, resulting in a large range across coefficients, `"may induce scaling problems in some optimization algorithms"` (Israel et al. 1999, pdf p. 1).

## Related notes
- [[Go Integration Strategy]] — the adapter that owns the JSON boundary
- [[Resource Allocation with PuLP]] — where the arrays become a solved model
- [[Svelte Visualization Data Contract]] — the output JSON schema
- [[Synthetic Data Generation]] — where the input JSON comes from

## Sources
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `algorithm/300535.pdf`
- Haque et al. 2026 — *Strengthening Fiscal Federalism in Pakistan* — `federation/P507205-d279e611-c636-411a-949c-875c1a4c8c30.pdf`
- Ishimatsu et al. 2013 — *A Generalized Multi-Commodity Network Flow Model for Space Exploration Logistics* — `algorithm/ishimatsu2013.pdf`
- Israel et al. 1999 — *PRIORITY PRESERVING UNIT PENALTIES IN NETWORK FLOW MODELING* — `algorithm/PriorityPenaltyPaper.pdf`
- *"Linear programming – the basic ideas"* (M373/Unit, Optimization), The Open University — `algorithm/Linear programming – the basic ideas_m373.pdf`
- Willigen 2023 — *The Multi-commodity Capacitated Discrete Location-allocation Model* — `algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`

## To verify
- [external] Specific NumPy API calls (`np.array`, `np.vstack`, `np.linalg.norm`) and the Go/JSON adapter architecture are implementation details not covered in the corpus; verify against NumPy documentation and the Go service specification.

---

# Bahasa Indonesia

# Matematika Vektor dengan NumPy

> Model alokasi federal adalah **algoritma optimasi**, bukan model *machine learning* `[synthesis]`. Tidak ada proses pelatihan, tidak ada bobot yang dipelajari, dan tidak ada pencocokan kurva ke data `[synthesis]`. "Vektor" di sini adalah data masukan dan variabel keputusan LP — NumPy digunakan algoritma untuk menyusunnya, dan JSON adalah format masuk-keluarnya `[external]`. Lihat [[Summary of the Algorithmic Approach]] dan [[Go Integration Strategy]].

## Model mental

```
input.json  →  [Adaptor Go]  →  [Python: NumPy + PuLP]  →  output.json
```

- **JSON masuk** — provinsi, kebutuhan (*need*), kapasitas, upaya (*effort*), pagu (*pool*), α `[synthesis]`. Tanpa basis data, tanpa server; algoritma berupa fungsi murni atas satu dokumen `[external]`.
- **Python** — menyusun `A`, `b`, `c` milik LP sebagai larik (NumPy), lalu menyerahkannya ke PuLP/CBC untuk diselesaikan `[external]` (catatan: Bearman et al. 2023, pdf p. 5 juga menggunakan Python dengan `NumPy` dan *solver* bawaan `PuLP` yaitu `CBC` untuk masalah lokasi-alokasi).
- **JSON keluar** — alokasi `T`, nilai objektif, dan variabel dual `[synthesis]`.
- **Go** — adaptor yang memegang batas HTTP, validasi JSON, pemrosesan *batch* untuk sapuan α, dan pengiriman instans ke Python; Python tidak pernah berkomunikasi langsung dengan dunia luar `[external]`.

Ini adalah arsitektur penopang utama, bukan sekadar pilihan gaya — lihat [[Go Integration Strategy]]: Go memegang batas sistem, Python menjalankan penyelesaian `[external]`.

## Apa yang sebenarnya dilakukan NumPy di sini

Empat tugas, tidak lebih `[external]`:

| Tugas | Kode | Mengapa memakai NumPy |
|---|---|---|
| Menampung instans | `need = np.array(d["provinces"]["need"])` | satu vektor, satu elemen per provinsi `[external]` |
| Menyusun masukan LP | `A = np.vstack([need, cap]); b = np.array([pool])` | `Ax ≤ b` adalah penyusunan larik `[external]` |
| Memvektorkan rumus | `T = a*need + (1-a)*(cap_std - cap) - effort` | seluruh provinsi dalam satu ekspresi `[synthesis]` |
| Jarak untuk penentuan lokasi | `np.linalg.norm(p - q)` untuk matriks biaya `c_ij` | dasar jarak Euklides, analog dengan `Cij` pada Willigen (2023, pdf p. 27) `[external]` |

Itulah seluruh cakupannya. Tidak ada aljabar linear numerik berat — **CBC/Gurobi mengerjakannya secara internal** (Bearman et al. 2023, pdf p. 5 memakai CBC bawaan PuLP dan `gurobipy`; Willigen 2023, pdf p. 27 memakai Gurobi). Peran NumPy di sini adalah transparansi rumus: kode terbaca langsung seperti rumusnya, sehingga penelaah mengaudit baris rumus, bukan perulangan `[synthesis]`.

## Algoritma, bukan model

Pembedaan yang menjaga catatan ini tetap jujur `[synthesis]`:

| | ML (bukan ini) | Algoritma OR (inilah yang dipakai) |
|---|---|---|
| Peran data | set latih untuk dipelajari | **parameter dari rumus tetap** `[synthesis]` |
| Angka | bobot hasil belajar | koefisien objektif, ruas kanan (*RHS*) kendala `[synthesis]` |
| Keluaran | prediksi | satu alokasi optimal (Ishimatsu et al. 2013, pdf p. 11) |
| Determinisme | tidak | **ya — JSON masuk sama, JSON keluar sama** `[synthesis]` |

Rumus `T = α·need + (1−α)·(cap_std − cap) − effort` adalah aritmetika atas vektor-vektor yang dipublikasikan `[synthesis]`. Persyaratan replikabilitas Haque et al. (2026, pdf p. 78) berlaku langsung:

> Setiap pejabat atau warga negara biasa harus dapat dengan mudah menduplikasi perhitungan yang dilakukan oleh Sekretariat NFC. *(terjemahan dari Haque et al. 2026, pdf p. 78)*

Algoritma deterministik atas *snapshot* JSON berversi dapat diduplikasi secara langsung: masukan yang dapat di-*diff* dengan Git ditambah keluaran deterministik membentuk jejak audit yang jelas `[synthesis]`.

## Mengapa JSON, bukan basis data

- **Tanpa status (*stateless*)** — algoritma tidak menyimpan status antar-eksekusi; tidak ada yang perlu dipersistensikan `[external]`
- **Reprodusibel** — berkas masukan ikut dikirim bersama eksekusi; siapa pun dapat menjalankannya ulang `[external]`
- **Dapat di-*diff*** — perubahan data provinsi menjadi *git diff*, bukan migrasi skema `[external]`
- **Portabel** — Go membaca/menulis JSON secara bawaan; kontrak di [[Svelte Visualization Data Contract]] sudah berbentuk JSON `[external]`

Basis data hanya menambah siklus hidup, migrasi, dan status tanpa manfaat algoritmik apa pun `[external]`. Kontrak datanya berupa dokumen, sehingga tetap berbentuk dokumen `[external]`.

## Catatan kaki tentang penskalaan

Satu peringatan numerik nyata muncul dua kali dalam korpus:

- **Open University M373 (pdf p. 9)** mencatat bahwa metode simpleks melibatkan penyelesaian sistem persamaan linear berdasarkan kendala linear, dan memperingatkan bahwa sistem yang berskala buruk dapat menghasilkan solusi numerik yang buruk (*badly scaled systems can lead to poor numerical solutions*, Open University M373, pdf p. 9).

Ini adalah **pengondisian *solver*** (*solver conditioning*), bukan prapemrosesan data: jika `need` bernilai miliaran dan `effort` dalam persen, LP sudah terkondisi buruk sebelum diselesaikan `[synthesis]`. Lakukan normalisasi satuan saat menyusun larik (Open University M373, pdf p. 9 menyarankan penskalaan sederhana pada fungsi objektif dan kendala agar terhindar dari koefisien yang terlalu besar atau terlalu kecil dengan tetap menjaga konsistensi dimensi). Ini adalah catatan kaki teknis, bukan penentu arsitektur `[synthesis]`.

- **Israel et al. (1999, pdf p. 1)** juga mencatat bahwa pemilihan koefisien biaya satuan yang terlalu besar secara arbitrer, sehingga menghasilkan rentang koefisien yang lebar, dapat menimbulkan masalah penskalaan pada sebagian algoritma optimasi (*may induce scaling problems in some optimization algorithms*, Israel et al. 1999, pdf p. 1).

## Catatan terkait
- [[Go Integration Strategy]] — adaptor yang memegang batas JSON
- [[Resource Allocation with PuLP]] — tempat larik menjadi model yang diselesaikan
- [[Svelte Visualization Data Contract]] — skema JSON keluaran
- [[Synthetic Data Generation]] — dari mana JSON masukan berasal
