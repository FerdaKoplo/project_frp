---
audit: verified
audit_date: 2026-12-06
---
# Svelte Visualization Data Contract

> **Status: adopted architecture.** The corpus's notion of "output" is a paper PDF with figures. The data contract below defines what the Go adapter emits to the Svelte frontend `[external]`. See [[Go Integration Strategy]] for the broader pipeline and [[Vector Math with NumPy]] for why JSON is the right form.

## What the corpus gives as output practice

**1. Reproducible workflow.** Bearman et al. (2023, pdf p. 5):

> "Research data and code supporting this publication will be available via a GitHub repository including a reproducible example. This will be linked to a DOI generated through Zenodo. The computational workflow supporting the location-allocation work in the spopt library will be available as a Jupyter Notebook." (Bearman et al. 2023, pdf p. 5)

Their data flow is source (IOE) → App → `spopt` → result (Bearman et al. 2023, pdf p. 5). Our pipeline mirrors this structure: we call the App the Go adapter `[external]`, `spopt` is the Python solve step, and the result is a JSON document `[synthesis]`.

**2. Policy-readable numbers.** Bearman et al. (2023, pdf p. 1) report their result in concrete terms:

> "public transport travel time reduced by 891 minutes overall for an initial sample of 93 students (9.58 minutes per student)." (Bearman et al. 2023, pdf p. 1)

A UI for the federal model surfaces the same kind of policy-readable outputs: **per-province allocations, per-island coverage, and the terms of the formula** `[synthesis]`.

**3. Pareto frontiers as the contested output.** Luna Rojas & Flores de la Mota (Luna et al. 2022, pdf p. 5):

> "A solution x is Pareto optimal if it is not possible to move from that point and improve at least one objective function without detriment to another objective function." (Luna et al. 2022, pdf p. 5)

When objectives compete (efficiency vs. equity), the result is not one allocation — it is a **frontier** (Luna et al. 2022, pdf p. 5). The data contract carries the frontier so the political choice is visible rather than hidden `[synthesis]`.

## The JSON data contract

The Go adapter emits one JSON document per solve [external]. Every field traces to a corpus concept or engineering provenance requirement [synthesis]:

```json
{
  "run_id": "uuid",
  "solver": "CBC 2.10",
  "province_data_hash": "sha256-of-input",
  "solve_time_ms": 214,
  "status": "optimal",
  "gap": 0.0,
  "alpha": 0.6,
  "pool": 100.0,
  "allocations": [
    {
      "province": "a",
      "T": 12.4,
      "need": 0.8,
      "capacity": 0.5,
      "effort": 0.3,
      "capacity_gap": 0.1
    }
  ],
  "assignments": [
    {
      "facility": "port-b",
      "island": "c",
      "X_ij": 1
    }
  ],
  "frontier": [
    { "alpha": 0.0, "equity": 0.21, "efficiency": 0.89 },
    { "alpha": 0.3, "equity": 0.44, "efficiency": 0.71 },
    { "alpha": 1.0, "equity": 0.67, "efficiency": 0.52 }
  ],
  "coverage": 0.91
}
```

**Field rationale:**

| Field | Corpus anchor |
|---|---|
| `run_id`, `solver`, `province_data_hash` | provenance — enables exact re-run (Bearman et al. 2023, pdf p. 5 reproducibility) `[synthesis]` |
| `solve_time_ms`, `status`, `gap` | diagnostics — solver standard output (Willigen 2023, pdf p. 31–35; Yao 2023, pdf p. 33) |
| `allocations[]` | per-province `T_i`, formula terms — [[Vector Math with NumPy]] `[synthesis]` |
| `assignments[]` | facility-island `X_ij`, openings `Y_j` — Bearman et al. (2023, pdf p. 4) p-median model |
| `frontier[]` | (equity, efficiency) across α sweep — Pareto optimality definition (Luna et al. 2022, pdf p. 5) `[synthesis]` |
| `coverage` | fraction of islands within service radius — MCLP quantity (Bearman et al. 2023, pdf p. 2–3) `[synthesis]` |

**Auditable by design.** A reviewer with the JSON and the formula can verify every `T` in `allocations[]` by hand `[synthesis]`. This follows the Haque et al. (2026, pdf p. 78, Box 11) standard: `"any official or private citizen must be able to easily duplicate calculations"` (Haque et al. 2026, pdf p. 78).

## The Go adapter's role in this contract

Go is the only service that talks to the outside world `[external]`. It:
1. Receives the JSON instance request `[external]`
2. Validates the JSON schema (struct tags, `encoding/json`) `[external]`
3. Calls the Python solve endpoint (internal HTTP) `[external]`
4. Reads the Python solution and assembles the full contract document `[external]`
5. Signs the response with the input hash (`province_data_hash`) for provenance `[external]`
6. Serves the result to Svelte over HTTP `[external]`

Python never talks to the network; the contract is Go's artifact `[external]`.

## The two questions the UI must answer

1. **What does my province/island get?** — `allocations[]` row view `[synthesis]`
2. **Why?** — formula decomposition + frontier position (`frontier[]`) `[synthesis]`

The second is where the politics lives [synthesis]. The `T = α·need + (1−α)·(cap_std − cap) − effort` terms, decomposed per province, show *why* an island's transfer is what it is, and the frontier shows *where* that allocation sits in the equity-efficiency tradeoff [synthesis]. **This is the accountability mechanism the vault argues for — the data contract makes it a technical artifact, not a style choice** [synthesis].

## Live-solve vs. static

The contract works either way `[external]`:
- **Static** — precomputed runs committed to the repo; UI serves the JSON files (reproducible, certifiable, no runtime dependency) `[external]`.
- **Live** — Go calls Python on demand; Svelte fetches the contract from the adapter (interactive, but harder to certify) `[external]`.

**Static is the conservative default;** live is a [[Future Model Improvements]] step `[synthesis]`.

## Related notes
- [[Go Integration Strategy]] — the adapter that produces this contract
- [[Vector Math with NumPy]] — why the formula is auditable as JSON arithmetic
- [[Resource Allocation with PuLP]] — the Python side that produces the solution
- [[Synthetic Data Generation]] — where the input JSON comes from

## Sources
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `journals/algorithm/300535.pdf`
- Haque et al. 2026 — *Strengthening Fiscal Federalism in Pakistan* — `journals/federation/P507205-d279e611-c636-411a-949c-875c1a4c8c30.pdf`
- Luna et al. 2022 — *A multiobjective location-allocation model for day-care facilities planning* — `journals/algorithm/pdf.pdf`
- Willigen 2023 — *The Multi-commodity Capacitated Discrete Location-allocation Model* — `journals/algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`
- Yao 2023 — *A Mixed-Integer Linear Programming Model for University Course Timetabling Problems* — `journals/algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

## To verify
- `[external]` Svelte frontend, Go adapter HTTP service, and the JSON schema (`run_id`, `province_data_hash`, static vs. live serving) — absent from the corpus; author's engineering design.

---

# Bahasa Indonesia

# Kontrak Data Visualisasi Svelte

> **Status: arsitektur yang diadopsi.** Gagasan "keluaran" di dalam korpus adalah makalah PDF beserta gambarnya. Kontrak data di bawah ini mendefinisikan apa yang dikirimkan adaptor Go ke *frontend* Svelte `[external]`. Lihat [[Go Integration Strategy]] untuk *pipeline* yang lebih luas dan [[Vector Math with NumPy]] untuk alasan mengapa JSON merupakan format yang tepat.

## Praktik keluaran yang diberikan korpus

**1. Alur kerja yang dapat direproduksi.** Bearman et al. (2023, pdf p. 5):

> Data dan kode penelitian yang mendukung publikasi ini akan tersedia melalui repositori GitHub termasuk contoh yang dapat direproduksi. Ini akan ditautkan ke DOI yang dihasilkan melalui Zenodo. Alur kerja komputasional yang mendukung pekerjaan lokasi-alokasi pada pustaka spopt akan tersedia sebagai Jupyter Notebook. *(terjemahan dari Bearman et al. 2023, pdf p. 5)*

Alur data mereka adalah sumber (IOE) → App → `spopt` → hasil (Bearman et al. 2023, pdf p. 5). *Pipeline* kita mencerminkan struktur yang sama: App kita sebut sebagai adaptor Go `[external]`, `spopt` adalah langkah penyelesaian Python, dan hasilnya adalah dokumen JSON `[synthesis]`.

**2. Angka yang terbaca kebijakan.** Bearman et al. (2023, pdf p. 1) melaporkan hasilnya secara konkret:

> waktu tempuh transportasi umum berkurang sebesar 891 menit secara keseluruhan untuk sampel awal 93 mahasiswa (9,58 menit per mahasiswa). *(terjemahan dari Bearman et al. 2023, pdf p. 1)*

Antarmuka pengguna untuk model federal menampilkan jenis keluaran yang sama: **alokasi per provinsi, cakupan per pulau, dan suku-suku dalam formula** `[synthesis]`.

**3. Batas Pareto sebagai keluaran yang diperdebatkan.** Luna Rojas & Flores de la Mota (Luna et al. 2022, pdf p. 5):

> Suatu solusi x bersifat optimal Pareto apabila tidak mungkin berpindah dari titik tersebut dan memperbaiki setidaknya satu fungsi tujuan tanpa merugikan fungsi tujuan lainnya. *(terjemahan dari Luna et al. 2022, pdf p. 5)*

Ketika tujuan saling bersaing (efisiensi vs. pemerataan), hasilnya bukan satu alokasi tunggal — melainkan sebuah **batas (*frontier*)** (Luna et al. 2022, pdf p. 5). Kontrak data memuat batas tersebut agar pilihan politiknya tampak jelas, bukan tersembunyi `[synthesis]`.

## Kontrak data JSON

Adaptor Go mengeluarkan satu dokumen JSON per penyelesaian `[external]`. Setiap kolom merujuk pada konsep korpus atau kebutuhan asal-usul (*provenance*) rekayasa `[synthesis]`:

```json
{
  "run_id": "uuid",
  "solver": "CBC 2.10",
  "province_data_hash": "sha256-of-input",
  "solve_time_ms": 214,
  "status": "optimal",
  "gap": 0.0,
  "alpha": 0.6,
  "pool": 100.0,
  "allocations": [
    {
      "province": "a",
      "T": 12.4,
      "need": 0.8,
      "capacity": 0.5,
      "effort": 0.3,
      "capacity_gap": 0.1
    }
  ],
  "assignments": [
    {
      "facility": "port-b",
      "island": "c",
      "X_ij": 1
    }
  ],
  "frontier": [
    { "alpha": 0.0, "equity": 0.21, "efficiency": 0.89 },
    { "alpha": 0.3, "equity": 0.44, "efficiency": 0.71 },
    { "alpha": 1.0, "equity": 0.67, "efficiency": 0.52 }
  ],
  "coverage": 0.91
}
```

**Rasional kolom:**

| Kolom | Jangkar korpus |
|---|---|
| `run_id`, `solver`, `province_data_hash` | asal-usul (*provenance*) — memungkinkan eksekusi ulang yang persis sama (reproduktifitas Bearman et al. 2023, pdf p. 5) `[synthesis]` |
| `solve_time_ms`, `status`, `gap` | diagnostik — keluaran standar *solver* (Willigen 2023, pdf p. 31–35; Yao 2023, pdf p. 33) |
| `allocations[]` | `T_i` per provinsi, suku formula — [[Vector Math with NumPy]] `[synthesis]` |
| `assignments[]` | fasilitas-pulau `X_ij`, pembukaan `Y_j` — model p-median Bearman et al. (2023, pdf p. 4) |
| `frontier[]` | (pemerataan, efisiensi) sepanjang sapuan α — definisi optimalitas Pareto (Luna et al. 2022, pdf p. 5) `[synthesis]` |
| `coverage` | fraksi pulau dalam radius layanan — besaran MCLP (Bearman et al. 2023, pdf p. 2–3) `[synthesis]` |

**Dapat diaudit sejak desain.** Peninjau yang memiliki JSON dan formulanya dapat memverifikasi setiap nilai `T` dalam `allocations[]` secara manual `[synthesis]`. Ini mengikuti standar Haque et al. (2026, pdf p. 78, Box 11):

> pejabat mana pun atau warga negara biasa harus dapat dengan mudah menduplikasi perhitungan *(terjemahan dari Haque et al. 2026, pdf p. 78)*

## Peran adaptor Go dalam kontrak ini

Go adalah satu-satunya layanan yang berkomunikasi dengan dunia luar `[external]`. Tugasnya:
1. Menerima permintaan instans JSON `[external]`
2. Memvalidasi skema JSON (*struct tags*, `encoding/json`) `[external]`
3. Memanggil *endpoint* penyelesaian Python (HTTP internal) `[external]`
4. Membaca solusi Python dan menyusun dokumen kontrak lengkap `[external]`
5. Menandai respons dengan *hash* masukan (`province_data_hash`) untuk asal-usul `[external]`
6. Menyajikan hasilnya ke Svelte melalui HTTP `[external]`

Python tidak pernah berkomunikasi ke jaringan; kontrak ini adalah artefak milik Go `[external]`.

## Dua pertanyaan yang harus dijawab UI

1. **Apa yang diperoleh provinsi/pulau saya?** — tampilan baris `allocations[]` `[synthesis]`
2. **Mengapa?** — dekomposisi formula + posisi batas (`frontier[]`) `[synthesis]`

Pertanyaan kedua adalah tempat politik berada `[synthesis]`. Suku-suku `T = α·need + (1−α)·(cap_std − cap) − effort`, yang diuraikan per provinsi, menunjukkan *mengapa* transfer suatu pulau bernilai demikian, sedangkan batas Pareto menunjukkan *di mana* alokasi tersebut berada dalam pertukaran (*tradeoff*) antara pemerataan dan efisiensi `[synthesis]`. **Inilah mekanisme akuntabilitas yang diperjuangkan brankas catatan ini — kontrak data menjadikannya artefak teknis, bukan sekadar pilihan gaya** `[synthesis]`.

## Penyelesaian langsung vs. statis

Kontrak ini bekerja dengan kedua cara `[external]`:
- **Statis** — eksekusi yang telah dihitung sebelumnya disimpan ke repositori; UI menyajikan berkas JSON (dapat direproduksi, dapat disertifikasi, tanpa ketergantungan *runtime*) `[external]`.
- **Langsung (*live*)** — Go memanggil Python sesuai permintaan; Svelte mengambil kontrak dari adaptor (interaktif, tetapi lebih sulit disertifikasi) `[external]`.

**Statis adalah bawaan yang konservatif;** penyelesaian langsung merupakan langkah [[Future Model Improvements]] `[synthesis]`.

## Catatan terkait
- [[Go Integration Strategy]] — adaptor yang menghasilkan kontrak ini
- [[Vector Math with NumPy]] — mengapa formula dapat diaudit sebagai aritmetika JSON
- [[Resource Allocation with PuLP]] — sisi Python yang menghasilkan solusi
- [[Synthetic Data Generation]] — asal berkas JSON masukan
