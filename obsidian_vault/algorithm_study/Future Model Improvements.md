---
audit: verified
audit_date: 2026-12-06
---
# Future Model Improvements

> Known evidence gaps and next collection targets for the Model Research half, written from the 42-file algorithm corpus coverage assessment [synthesis]. Counterpart: [[federation_study/Future Improvement]].

## Gap 1: Three corpus-ABSENT topics (integration layer)

| Topic | Status | Action |
|---|---|---|
| **Graph Modeling with NetworkX** | ABSENT as library `[external]`; graph *math* is present (CME 305 n.d., pdf p. 4; Goldberg et al. 1990, pdf p. 1; Ishimatsu et al. 2013, pdf p. 6) | Verify NetworkX API externally; decide whether sea-lane shortest paths replace Euclidean ×1.2 distances `[synthesis]` |
| **Go Integration Strategy** | ABSENT `[external]` | Decide in-paper scope; conservative option is to declare Python-only and move Go to future work `[synthesis]` |
| **Svelte Visualization Data Contract** | ABSENT `[external]` | Contract schema is corpus-anchored (Bearman et al. 2023, pdf p. 5; Luna et al. 2022, pdf p. 5); Svelte itself is external and out of scope unless an application becomes a deliverable `[synthesis]` |

**Principle applied in this vault:** none of the three is load-bearing in the paper's argument `[synthesis]`. The model, the formula, and the solver stack are anchored in the corpus (Bearman et al. 2023, pdf p. 5; Willigen 2023, pdf p. 27); deployment technology is not `[synthesis]`.

## Gap 2: No fiscal-federalism application of OR in the corpus

No corpus paper models equalization grants, shared taxes, or transfer formulas as such `[synthesis]`. The bridge in [[Modeling Federal Constraints & Penalties]] stands on four analogues `[synthesis]`:

- Israel et al. (1999, pdf p. 1–2) — water-rights priorities as LP unit penalties (**strongest**)
- Khasnabis et al. (2006, pdf p. 1) — transit fleet replacement with federal 20% matching requirement
- Trivella et al. (2021, pdf p. 2) — soft transit-time penalties in liner shipping
- Yao (2023, pdf p. 8) — hard vs. soft constraint classification

**Collect:** OR applications to intergovernmental fiscal design — budget-allocation MILPs in multi-tier governments, optimization of grant formulas, and spatial optimization of public spending `[synthesis]`. If none exist, the paper's bridge is itself a contribution (stated as such, not hidden) `[synthesis]`.

## Gap 3: No measured cost-of-provision index

The synthesis formula's core innovation — a need index carrying dispersion, connectivity, and climate exposure — has **no measured implementation** anywhere in the corpus `[synthesis]`. Willigen (2023, pdf p. 27) provides a *construction method* (documented constants, 1.2 detour factor, €0.35/km) but for freight logistics, not public service cost.

**Collect:**
- Real cost-of-service studies for archipelagic/small-island service delivery (health and education logistics) `[synthesis]`
- Connection to the Federation Research side's Gap 4 (Australia CGC methodology in [[federation_study/Future Improvement]]) — the two vaults share this gap [synthesis]

## Gap 4: Empirical validation infrastructure

The model currently runs only on synthetic instances ([[Synthetic Data Generation]]) `[synthesis]`. What would make it empirical:

- **Indonesian DAU/HKPD data** — the 8 archipelagic provinces' actual own-source revenue, fiscal autonomy, and transfer dependency (Anisyah et al. 2026, pdf p. 1, 5, 7, using DJPK Ministry of Finance data for 2023–2025). This would let the formula be back-tested: does the computed `T_i` track the actual DAU allocation, and where does it differ and why? `[synthesis]`
- **Coverage data** — which islands have which facilities (ports, clinics, schools) `[synthesis]`
- **Transport cost observations** — actual inter-island freight rates to validate the 1.2 detour factor and €/km constants adapted from Willigen (2023, pdf p. 27) `[synthesis]`

## Gap 5: Multi-objective method choice is open

The corpus offers three distinct routes for the α-weight problem `[synthesis]`:
1. **Weighted-sum LP** — simple, deterministic, one α at a time (AIMMS 1993, pdf p. 5; the synthesis formula [synthesis])
2. **Pareto frontier enumeration** — weighted-sum Pareto frontier exploration (Luna et al. 2022, pdf p. 5)
3. **AHP/entropy-weighted GA** — weights derived from pairwise comparisons and information entropy (Yan et al. 2026, pdf p. 1–3)

The paper must pick and defend one — currently the weighted-sum LP on determinism/replicability grounds — **or show the sweep across α as the deliverable** [synthesis]. The α-sweep parallels Simandjuntak (2018, pdf p. 11–12) on Indonesia's DAU: doubling the water-area weight increases transfers to archipelagic regions while decreasing transfers to terrestrial regions under a zero-sum pool [synthesis].

## Gap 6: Solver-scale evidence for the full model

Corpus evidence is small-scale: Bearman et al. (2023, pdf p. 5) solve 19 students × 38 schools in 0.2 s, and Willigen (2023, pdf p. 27, 32–35) tests Dutch city/municipal freight instances. The combined transfer + facility model at national archipelagic scale (hundreds of islands, multi-year horizon, multi-commodity services) is unsized `[synthesis]`.

**Action:** build the instance-size sweep with benchmark discipline (Ling et al. 2024, pdf p. 6); report CBC vs. Gurobi scaling; mark the NP-hard regime boundary — cf. Karsten et al.'s (2015, pdf p. 3) observation that adding transit-time constraints flipped polynomial MCF to NP-hard `[synthesis]`.

## Gap 7: Citation verification (carried from corpus profile)

Marked `"identification uncertain"` in `.corpus/registry.json` — venues/authors not resolvable from the extracted text:
- `3.4buildingsimplex.pdf` (slides), `3.pdf` (CME 305 lecture), `attendance5-1.pdf` (lecture notes), `c1de066ab3ec192e5c1e74d398978e5a_MIT15_053S13_tut01.pdf` (MIT 15.053 tutorial) — cite as course materials
- `Analysis-of-Optimizing-Regional-Economic-Resource-Allocation-Efficiency-Using-Genetic-Algorithm.pdf` (Chu n.d. — venue not stated)
- `E00-2096080927.pdf` (Juedes et al. n.d. — report number only)
- `Hanzalek10_172685.pdf` (Trdlička et al. n.d. — reprint reference, venue not in extraction)

## Related notes
- [[Summary of the Algorithmic Approach]] — what is complete
- [[federation_study/Future Improvement]] — the policy-side gaps
- [[Synthetic Data Generation]] — the current validation route

## Sources
- AIMMS B.V. 1993 — *AIMMS Modeling Guide - Linear Programming Tricks* — `journals/algorithm/AIMMS3OM_LinearProgrammingTricks.pdf`
- Anisyah et al. 2026 — *Fiscal Independence and Transfer Dependency Disparities among Indonesia's Archipelagic Provinces during the Early Implementation of the HKPD Framework* — `journals/federation/3377-Article Text-11994-1-10-20260813.pdf`
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `journals/algorithm/300535.pdf`
- CME 305 n.d. — *CME 305: Discrete Mathematics and Algorithms - Lecture 3* (identification uncertain) — `journals/algorithm/3.pdf`
- Goldberg et al. 1990 — *Network Flow Algorithms* — `journals/algorithm/Network.Flow.Algorithms.pdf`
- Ishimatsu et al. 2013 — *A Generalized Multi-Commodity Network Flow Model for Space Exploration Logistics* — `journals/algorithm/ishimatsu2013.pdf`
- Israel et al. 1999 — *PRIORITY PRESERVING UNIT PENALTIES IN NETWORK FLOW MODELING* — `journals/algorithm/PriorityPenaltyPaper.pdf`
- Karsten et al. 2015 — *The time constrained multi-commodity network flow problem and its application to liner shipping network design* — `journals/algorithm/thetime.pdf`
- Khasnabis et al. 2006 — *A Single-Stage Genetic Algorithm Model for Transit Fleet Resource Allocation* — `journals/algorithm/w78-2006-tf144.pdf`
- Ling et al. 2024 — *Learning to Stop Cut Generation for Efficient Mixed-Integer Linear Programming* — `journals/algorithm/05826-AAAI24.LingH.pdf`
- Luna et al. 2022 — *A multiobjective location-allocation model for day-care facilities planning* — `journals/algorithm/pdf.pdf`
- Simandjuntak 2018 — *A Special Law for Archipelagic Provinces: Is it Necessary for Kepri?* — `journals/federation/ISEAS_Perspective_2018_10@50.pdf`
- Trivella et al. 2021 — *The multi-commodity network flow problem with soft transit time constraints: Application to liner shipping* — `journals/algorithm/1_s2.0_S1366554521001137_main.pdf`
- Willigen 2023 — *The Multi-commodity Capacitated Discrete Location-allocation Model* — `journals/algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`
- Yan et al. 2026 — *Construction of Multi-objective Resource Optimization Model Based on Improved Genetic Algorithm: A Case Study of Regional Water Resources Management* — `journals/algorithm/3821966.3822019.pdf`
- Yao 2023 — *A Mixed-Integer Linear Programming Model for University Course Timetabling Problems* — `journals/algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

## To verify
- `[external]` NetworkX API, Go integration scope, and Svelte frontend — absent from the corpus.

---

# Bahasa Indonesia

# Perbaikan Model di Masa Mendatang

> Kesenjangan bukti yang diketahui dan target pengumpulan berikutnya untuk paruh *Model Research*, disusun dari penilaian cakupan korpus algoritma berisi 42 berkas `[synthesis]`. Pasangannya: [[federation_study/Future Improvement]].

## Kesenjangan 1: Tiga topik yang ABSEN dari korpus (lapisan integrasi)

| Topik | Status | Tindakan |
|---|---|---|
| **Pemodelan Graf dengan NetworkX** | ABSEN sebagai pustaka `[external]`; *matematika* graf kuat (CME 305 n.d., pdf p. 4; Goldberg et al. 1990, pdf p. 1; Ishimatsu et al. 2013, pdf p. 6) | Verifikasi API NetworkX secara eksternal; putuskan apakah jalur terpendek laut menggantikan jarak Euklides ×1,2 `[synthesis]` |
| **Strategi Integrasi Go** | ABSEN `[external]` | Putuskan cakupan di dalam makalah; opsi konservatif adalah menyatakan hanya Python dan memindahkan Go ke pekerjaan lanjutan `[synthesis]` |
| **Kontrak Data Visualisasi Svelte** | ABSEN `[external]` | Skema kontrak berjangkar pada korpus (Bearman et al. 2023, pdf p. 5; Luna et al. 2022, pdf p. 5); Svelte sendiri bersifat eksternal dan di luar cakupan kecuali aplikasi menjadi luaran wajib `[synthesis]` |

**Prinsip yang diterapkan di brankas ini:** tidak satu pun dari ketiganya menjadi penopang utama argumen makalah `[synthesis]`. Model, formula, dan tumpukan *solver* seluruhnya berjangkar pada korpus (Bearman et al. 2023, pdf p. 5; Willigen 2023, pdf p. 27); teknologi *deployment* tidak `[synthesis]`.

## Kesenjangan 2: Tidak ada penerapan OR untuk federalisme fiskal di korpus

Tidak ada makalah korpus yang memodelkan hibah pemerataan, pajak bersama, atau formula transfer secara langsung `[synthesis]`. Jembatan pada [[Modeling Federal Constraints & Penalties]] bertumpu pada empat analogi `[synthesis]`:

- Israel et al. (1999, pdf p. 1–2) — prioritas hak air sebagai penalti satuan LP (**terkuat**)
- Khasnabis et al. (2006, pdf p. 1) — peremajaan armada transit dengan syarat dana pendamping federal 20%
- Trivella et al. (2021, pdf p. 2) — penalti waktu transit lunak pada pelayaran terjadwal
- Yao (2023, pdf p. 8) — klasifikasi kendala keras vs. lunak

**Kumpulkan:** penerapan OR pada desain fiskal antarpemerintah — MILP alokasi anggaran di pemerintahan multi-tingkat, optimasi formula hibah, dan optimasi spasial belanja publik `[synthesis]`. Jika tidak ada, jembatan makalah ini sendiri merupakan kontribusi (dinyatakan demikian, bukan disembunyikan) `[synthesis]`.

## Kesenjangan 3: Tidak ada indeks biaya penyediaan yang terukur

Inovasi inti formula sintesis — indeks kebutuhan yang memuat dispersi, konektivitas, dan paparan iklim — **belum memiliki implementasi terukur** di mana pun dalam korpus `[synthesis]`. Willigen (2023, pdf p. 27) menyediakan *metode konstruksi* (konstanta terdokumentasi, faktor *detour* 1,2, €0,35/km), tetapi untuk logistik barang, bukan biaya layanan publik.

**Kumpulkan:**
- Studi biaya layanan nyata untuk penyediaan layanan di wilayah kepulauan/pulau kecil (logistik kesehatan dan pendidikan) `[synthesis]`
- Keterhubungan dengan Kesenjangan 4 pada sisi *Federation Research* (metodologi CGC Australia pada [[federation_study/Future Improvement]]) — kedua brankas berbagi kesenjangan ini `[synthesis]`

## Kesenjangan 4: Infrastruktur validasi empiris

Model saat ini hanya berjalan pada instans sintetis ([[Synthetic Data Generation]]) `[synthesis]`. Hal yang akan menjadikannya empiris:

- **Data DAU/HKPD Indonesia** — pendapatan asli daerah, kemandirian fiskal, dan ketergantungan transfer aktual dari 8 provinsi kepulauan (Anisyah et al. 2026, pdf p. 1, 5, 7, menggunakan data DJPK Kementerian Keuangan 2023–2025). Ini memungkinkan pengujian balik (*back-testing*) formula: apakah `T_i` terhitung mengikuti alokasi DAU aktual, serta di mana dan mengapa keduanya berbeda? `[synthesis]`
- **Data cakupan** — pulau mana yang memiliki fasilitas apa (pelabuhan, klinik, sekolah) `[synthesis]`
- **Observasi biaya transportasi** — tarif angkutan antarpulau aktual untuk memvalidasi faktor *detour* 1,2 dan konstanta €/km yang diadaptasi dari Willigen (2023, pdf p. 27) `[synthesis]`

## Kesenjangan 5: Pilihan metode multi-tujuan masih terbuka

Korpus menawarkan tiga rute berbeda untuk persoalan bobot α `[synthesis]`:
1. **LP jumlah berbobot (*weighted-sum*)** — sederhana, deterministik, satu α pada satu waktu (AIMMS Modeling Guide 1993, pdf p. 5; formula sintesis `[synthesis]`)
2. **Enumerasi batas Pareto** — eksplorasi batas Pareto berbasis jumlah berbobot (Luna et al. 2022, pdf p. 5)
3. **GA berbobot AHP/entropi** — bobot diturunkan dari perbandingan berpasangan dan entropi informasi (Yan et al. 2026, pdf p. 1–3)

Makalah harus memilih dan mempertahankan satu pendekatan — saat ini LP jumlah berbobot atas dasar determinisme/replikabilitas — **atau menampilkan sapuan sepanjang α sebagai luaran utama** `[synthesis]`. Sapuan α ini sejajar dengan pengamatan Simandjuntak (2018, pdf p. 11–12) atas DAU Indonesia: menggandakan bobot luas wilayah perairan menaikkan transfer ke daerah kepulauan sekaligus menurunkan transfer ke daerah daratan dalam dana *zero-sum* `[synthesis]`.

## Kesenjangan 6: Bukti skala *solver* untuk model lengkap

Bukti korpus berskala kecil: Bearman et al. (2023, pdf p. 5) menyelesaikan 19 mahasiswa × 38 sekolah dalam 0,2 detik, dan Willigen (2023, pdf p. 27, 32–35) menguji instans kota/kotamadya di Belanda. Model gabungan transfer + fasilitas pada skala kepulauan nasional (ratusan pulau, horizon multi-tahun, layanan multi-komoditas) belum diukur skalanya `[synthesis]`.

**Tindakan:** bangun sapuan ukuran instans dengan disiplin tolok ukur (Ling et al. 2024, pdf p. 6); laporkan penskalaan CBC vs. Gurobi; tandai batas rezim NP-hard — bdk. pengamatan Karsten et al. (2015, pdf p. 3) bahwa penambahan kendala waktu transit mengubah MCF polinomial menjadi NP-hard `[synthesis]`.

## Kesenjangan 7: Verifikasi sitasi (dibawa dari profil korpus)

Ditandai `"identification uncertain"` di `.corpus/registry.json` — tempat publikasi/penulis tidak dapat dipastikan dari teks hasil ekstraksi:
- `3.4buildingsimplex.pdf` (salindia), `3.pdf` (kuliah CME 305), `attendance5-1.pdf` (catatan kuliah), `c1de066ab3ec192e5c1e74d398978e5a_MIT15_053S13_tut01.pdf` (tutorial MIT 15.053) — kutip sebagai materi kuliah
- `Analysis-of-Optimizing-Regional-Economic-Resource-Allocation-Efficiency-Using-Genetic-Algorithm.pdf` (Chu n.d. — tempat publikasi tidak disebutkan)
- `E00-2096080927.pdf` (Juedes et al. n.d. — hanya nomor laporan)
- `Hanzalek10_172685.pdf` (Trdlička et al. n.d. — referensi cetak ulang, tempat publikasi tidak ada dalam ekstraksi)

## Catatan terkait
- [[Summary of the Algorithmic Approach]] — apa yang sudah lengkap
- [[federation_study/Future Improvement]] — kesenjangan di sisi kebijakan
- [[Synthetic Data Generation]] — rute validasi saat ini
