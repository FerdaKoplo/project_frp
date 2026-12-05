---
audit: verified
audit_date: 2026-12-06
---
# Synthetic Data Generation

> Source basis: Willigen 2023 (Wageningen MSc, location-allocation); Bearman et al. 2023 (anonymised sample); Gonçalves et al. 2009 (randomly generated RCMPSP instances); Yao 2023 (real-or-simulated validation standard); Ling et al. 2024 (six MILP benchmarks); Juedes et al. n.d. (simulation evaluation). See [[Summary of the Algorithmic Approach]].

Before a model can be trusted it must run on test instances (Yao 2023, pdf p. 8). For the archipelagic model there is no ready dataset, so **instance generation is part of the methodology** — and this corpus contains a documented method for doing it `[synthesis]`.

## The corpus's master example: Willigen (2023)

Building instances for a multi-commodity capacitated location-allocation model with no prior dataset, Willigen (2023, pdf p. 27) documents every construction choice:

**Data created because the model is new:**

> "This model with the inclusion of production lines is not earlier used in research. Therefore, new data sets are specifically made for the tests. The data is based on geographical information focused on the Netherlands. The data sets are created and fine tuned by trial and error with short test runs with the Gurobi solver. Aiming to achieve 70% production costs (equation 17a) and 30% transport costs (equation 17b + 17c)." (Willigen 2023, pdf p. 27)

Note both the *geographic grounding* (real Netherlands coordinates) and the *calibration loop* (solver test runs feeding back into instance design, targeting a 70% production / 30% transport cost split) (Willigen 2023, pdf p. 27).

**Demand seeded on real geography — with a distributional mechanism:**

> "Assumed is that facilities can be opened in large Dutch cities, e.g. if the dataset contains I = 20 the geographical coordinates (latitude and longitude) of the 20 largest cities in the Netherlands are retrieved from the Central Bureau of Statistics and used [...]. To create the coordinates for clients (denotes as J) a list is created for every municipality in the Netherlands with the number of Albert Heijn’s [...], a major supermarket chain in the Netherlands, in that municipality. It is assumed that the more Albert Heijn’s in a municipality, the more people live there. Based on the number of J, random coordinates from a municipality are retrieved from the list, the more Albert Heijn’s the higher the chance of that municipality being picked, thereby preserving a distribution." (Willigen 2023, pdf p. 27)

**The methodological pattern:** supermarket counts are used as a **proxy for population density** so clients are sampled where people live, giving instances spatial structure without personal data (Willigen 2023, pdf p. 27). For the archipelagic model the analogue is to sample island demand proportional to a real proxy (such as village counts, port calls, or census households) `[synthesis]`.

**Cost synthesis with a calibration factor:**

> "To create the Cij and CC qr parameters the Euclidean distance is calculated and multiplied by a factor of 1,2 to compensate for the fact that streets are not straight lines between locations. [...] The cost per kilometer is €0,35 and a truck has to return so the distance is doubled. Additionally, a fixed cost of €50 is added to drive the truck." (Willigen 2023, pdf p. 27)

Every constant is documented: detour factor 1.2, €0.35/km, doubling for return legs, and €50 fixed cost per trip (Willigen 2023, pdf p. 27). **This is the standard the archipelagic instance generation should meet** — each parameter justified, none hidden `[synthesis]`.

## Generation as a first-class research object

Other corpus sources show synthetic instance generation is standard practice (Gonçalves et al. 2009, pdf p. 1; Yao 2023, pdf p. 8; Ling et al. 2024, pdf p. 2; Juedes et al. n.d., pdf p. 1):

- **Gonçalves et al. (2009, pdf p. 1)** — benchmark generation as part of algorithm publication: `"a set of randomly generated problems"` (Gonçalves et al. 2009, pdf p. 1).
- **Yao (2023, pdf p. 8)** — the community's validation standard: `"validated in optimization solvers with either real-world data or simulated data"` (Yao 2023, pdf p. 8).
- **Ling et al. (2024, pdf p. 2)** — ML-for-solvers work rests on `"six challenging MILP problem benchmarks"`, i.e., standardized instance suites that make results comparable across papers (Ling et al. 2024, pdf p. 2).
- **Juedes et al. (n.d., pdf p. 1)** — heuristic algorithms are `"presented and evaluated via simulation"` using generated scenarios as the testbench (Juedes et al. n.d., pdf p. 1).

## The archipelagic analogue: generation plan `[synthesis]`

Combining the method of Willigen (2023, pdf p. 27) with the federal formula's inputs (`need`, `capacity`, `effort`, dispersion, connectivity) `[synthesis]`:

| Input | Proxy / synthesis method | Corpus anchor |
|---|---|---|
| Island coordinates | real coordinates of inhabited islands (statistical agency) `[synthesis]` | Willigen 2023, pdf p. 27 (CBS city coordinates) |
| Population/demand on each island | sampling weighted by a real density proxy (port calls, village count) `[synthesis]` | Willigen 2023, pdf p. 27 (Albert Heijn-weighted sampling) |
| Transport cost `c_ij` | Euclidean × detour factor (≈1.2 for sea routes), × €/km, ×2 for return, + fixed port cost `[synthesis]` | Willigen 2023, pdf p. 27 (cost synthesis) |
| Own-revenue capacity | correlated with population + noise (agglomeration/tax-base mechanism) `[synthesis]` | Anisyah et al. 2026 |
| `Need` index | population + dispersion index + connectivity cost `[synthesis]` | Rijoly et al. 2026 |
| Instance size sweep | small (5–10 islands, LP-feasible), large (50+ islands, NP-hard regime) `[synthesis]` | Ling et al. 2024, pdf p. 2; Willigen 2023, pdf p. 27 |
| Calibration loop | short solver runs; target realistic cost shares (analogous to 70/30) `[synthesis]` | Willigen 2023, pdf p. 27 |

**Why this matters for the paper's credibility:** the model is a policy proposal `[synthesis]`. A synthetic but **documented and calibrated** instance set lets reviewers rerun everything, matching the replicability standard Haque et al. (2026, pdf p. 78) state for fiscal formulas: `"Any official or private citizen must be able to easily duplicate calculations done by the NFC Secretariat."` (Haque et al. 2026, pdf p. 78). Documented synthetic data with real geographic grounding is the transparent substitute when national fiscal microdata is unavailable `[synthesis]`.

## Confidentiality pattern

**Bearman et al. (2023, pdf p. 5)** provide the companion approach when real data is confidential (student locations): an **anonymised and randomised sample** is released:

> "A sample data set will be provided with anonymised and randomised data which can be used to demonstrate the usefulness of the app and library developments." (Bearman et al. 2023, pdf p. 5)

Together: Willigen (2023, pdf p. 27) shows how to *build* synthetic instances; Bearman et al. (2023, pdf p. 5) show how to *release* safe samples alongside confidential real data `[synthesis]`.

## Honest limits

- Synthetic results **do not estimate real-world magnitudes** — they test internal consistency, scalability, and mechanism behaviour, not policy outcomes [synthesis]. The paper must state this explicitly (see [[Federation Research/Future Improvement]] Gap 4: cost-of-provision measurement remains an empirical gap) [synthesis].
- Calibration against real aggregate statistics (total budget, population totals, and known fiscal disparities such as Anisyah et al. 2026) is the mitigating discipline `[synthesis]`.

## Related notes
- [[Spatial and Location-Allocation Models]] — the models the instances feed
- [[Resource Allocation with PuLP]] — the solver pipeline
- [[Vector Math with NumPy]] — the numerical layer for generation
- [[Federation Research/Future Improvement]] — where the empirical gap is registered

## Sources
- Anisyah et al. 2026 — *Fiscal Independence and Transfer Dependency Disparities among Indonesia's Archipelagic Provinces during the Early Implementation of the HKPD Framework* — `federation/3377-Article Text-11994-1-10-20260813.pdf`
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `algorithm/300535.pdf`
- Gonçalves et al. 2009 — *A Genetic Algorithm for the Resource Constrained Multi-Project Scheduling Problem* — `algorithm/garcmpsp.pdf`
- Haque et al. 2026 — *Strengthening Fiscal Federalism in Pakistan* — `federation/P507205-d279e611-c636-411a-949c-875c1a4c8c30.pdf`
- Juedes et al. n.d. — *Heuristic Resource Allocation Algorithms for Maximizing Allowable Workload in Dynamic, Distributed Real-Time Systems* — `algorithm/E00-2096080927.pdf`
- Ling et al. 2024 — *Learning to Stop Cut Generation for Efficient Mixed-Integer Linear Programming* — `algorithm/05826-AAAI24.LingH.pdf`
- Rijoly et al. 2026 — *When connectivity fails: climate exposure, delivered prices and poverty risk in island regions* — `federation/When connectivity fails  climate exposure  delivered prices and poverty risk in island regions.pdf`
- Willigen 2023 — *The Multi-commodity Capacitated Discrete Location-allocation Model* — `algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`
- Yao 2023 — *A Mixed-Integer Linear Programming Model for University Course Timetabling Problems* — `algorithm/mixed_integer_linear_programming_model_for_univer-groen_kennisnet_637835.pdf`

---

# Bahasa Indonesia

# Pembangkitan Data Sintetis

> Basis sumber: Willigen 2023 (Tesis MSc Wageningen, lokasi-alokasi); Bearman et al. 2023 (sampel teranonimisasi); Gonçalves et al. 2009 (instans RCMPSP acak); Yao 2023 (standar validasi data nyata atau simulasi); Ling et al. 2024 (enam tolok ukur MILP); Juedes et al. n.d. (evaluasi via simulasi). Lihat [[Summary of the Algorithmic Approach]].

Sebelum sebuah model dapat dipercaya, model tersebut harus dijalankan pada instans uji (Yao 2023, pdf p. 8). Untuk model kepulauan belum tersedia himpunan data siap pakai, sehingga **pembangkitan instans merupakan bagian dari metodologi** — dan korpus ini memuat metode terdokumentasi untuk melakukannya `[synthesis]`.

## Contoh utama dalam korpus: Willigen (2023)

Saat membangun instans untuk model lokasi-alokasi berkapasitas multi-komoditas tanpa himpunan data sebelumnya, Willigen (2023, pdf p. 27) mendokumentasikan setiap pilihan konstruksinya:

**Data dibuat karena modelnya baru:**

> Model ini dengan penyertaan lini produksi belum pernah digunakan sebelumnya dalam penelitian. Oleh karena itu, himpunan data baru dibuat khusus untuk pengujian. Data tersebut didasarkan pada informasi geografis yang berfokus di Belanda. Himpunan data dibuat dan disetel melalui uji coba berulang dengan eksekusi singkat menggunakan *solver* Gurobi, dengan target mencapai 70% biaya produksi (persamaan 17a) dan 30% biaya transportasi (persamaan 17b + 17c). *(terjemahan dari Willigen 2023, pdf p. 27)*

Perhatikan baik *pijakan geografis* (koordinat nyata di Belanda) maupun *lingkar kalibrasi* (eksekusi uji *solver* yang memberi umpan balik pada desain instans, menargetkan rasio biaya produksi 70% dan transportasi 30%) (Willigen 2023, pdf p. 27).

**Permintaan disemai pada geografi nyata — dengan mekanisme distribusi:**

> Diasumsikan bahwa fasilitas dapat dibuka di kota-kota besar Belanda, misalnya jika himpunan data memuat I = 20, koordinat geografis (lintang dan bujur) dari 20 kota terbesar di Belanda diambil dari Badan Pusat Statistik [...]. Untuk membuat koordinat klien (dilambangkan J), dibuat daftar untuk setiap munisipalitas di Belanda berisi jumlah gerai Albert Heijn [...], jaringan supermarket besar di Belanda, di munisipalitas tersebut. Diasumsikan bahwa semakin banyak gerai Albert Heijn di suatu munisipalitas, semakin banyak penduduk yang tinggal di sana. Berdasarkan jumlah J, koordinat acak dari suatu munisipalitas diambil dari daftar tersebut; semakin banyak gerai Albert Heijn, semakin tinggi peluang munisipalitas tersebut terpilih, sehingga sebaran distribusi tetap terjaga. *(terjemahan dari Willigen 2023, pdf p. 27)*

**Pola metodologis:** jumlah supermarket digunakan sebagai **proksi kepadatan penduduk** agar klien disampel di tempat penduduk benar-benar tinggal, sehingga instans memiliki struktur spasial tanpa data pribadi (Willigen 2023, pdf p. 27). Untuk model kepulauan, analoginya adalah menyampel permintaan pulau secara proporsional terhadap proksi nyata (seperti jumlah desa, kunjungan pelabuhan, atau rumah tangga sensus) `[synthesis]`.

**Sintesis biaya dengan faktor kalibrasi:**

> Untuk membentuk parameter `Cij` dan `CCqr`, jarak Euklides dihitung lalu dikalikan faktor 1,2 untuk mengompensasi kenyataan bahwa jalan tidak berupa garis lurus antar lokasi. [...] Biaya per kilometer adalah €0,35 dan truk harus kembali sehingga jaraknya digandakan. Selain itu, biaya tetap sebesar €50 ditambahkan untuk mengoperasikan truk. *(terjemahan dari Willigen 2023, pdf p. 27)*

Setiap konstanta didokumentasikan: faktor belokan (*detour*) 1,2, €0,35/km, penggandaan untuk perjalanan pulang, dan biaya tetap €50 per perjalanan (Willigen 2023, pdf p. 27). **Inilah standar yang harus dipenuhi oleh pembangkitan instans kepulauan** — setiap parameter dijelaskan alasannya, tidak ada yang disembunyikan `[synthesis]`.

## Pembangkitan sebagai objek riset utama

Sumber-sumber korpus lain menunjukkan bahwa pembangkitan instans sintetis adalah praktik standar (Gonçalves et al. 2009, pdf p. 1; Yao 2023, pdf p. 8; Ling et al. 2024, pdf p. 2; Juedes et al. n.d., pdf p. 1):

- **Gonçalves et al. (2009, pdf p. 1)** — pembangkitan tolok ukur sebagai bagian dari publikasi algoritma: sekumpulan masalah yang dibangkitkan secara acak (*"a set of randomly generated problems"*, Gonçalves et al. 2009, pdf p. 1).
- **Yao (2023, pdf p. 8)** — standar validasi komunitas: divalidasi dalam *solver* optimasi menggunakan data dunia nyata maupun data simulasi (Yao 2023, pdf p. 8).
- **Ling et al. (2024, pdf p. 2)** — riset ML-untuk-*solver* bertumpu pada enam tolok ukur MILP yang menantang, yakni rangkaian instans terstandar agar hasil antar-makalah dapat dibandingkan (Ling et al. 2024, pdf p. 2).
- **Juedes et al. (n.d., pdf p. 1)** — algoritma heuristik disajikan dan dievaluasi melalui simulasi menggunakan skenario yang dibangkitkan sebagai bangku uji (Juedes et al. n.d., pdf p. 1).

## Analog kepulauan: rencana pembangkitan `[synthesis]`

Menggabungkan metode Willigen (2023, pdf p. 27) dengan masukan rumus federal (`need`, `capacity`, `effort`, dispersi, konektivitas) `[synthesis]`:

| Masukan | Metode proksi / sintesis | Jangkar korpus |
|---|---|---|
| Koordinat pulau | koordinat nyata pulau berpenghuni (badan statistik) `[synthesis]` | Willigen 2023, pdf p. 27 (koordinat kota CBS) |
| Populasi/permintaan tiap pulau | penyampelan berbobot proksi kepadatan nyata (kunjungan pelabuhan, jumlah desa) `[synthesis]` | Willigen 2023, pdf p. 27 (sampel berbobot Albert Heijn) |
| Biaya transportasi `c_ij` | Euklides × faktor belokan (≈1,2 untuk rute laut), × €/km, ×2 untuk pulang-pergi, + biaya tetap pelabuhan `[synthesis]` | Willigen 2023, pdf p. 27 (sintesis biaya) |
| Kapasitas pendapatan sendiri | berkorelasi dengan populasi + derau (mekanisme aglomerasi/basis pajak) `[synthesis]` | Anisyah et al. 2026 |
| Indeks `Need` | populasi + indeks dispersi + biaya konektivitas `[synthesis]` | Rijoly et al. 2026 |
| Sapuan ukuran instans | kecil (5–10 pulau, layak LP), besar (50+ pulau, rezim NP-hard) `[synthesis]` | Ling et al. 2024, pdf p. 2; Willigen 2023, pdf p. 27 |
| Lingkar kalibrasi | eksekusi *solver* singkat; targetkan pangsa biaya realistis (analog 70/30) `[synthesis]` | Willigen 2023, pdf p. 27 |

**Mengapa ini penting bagi kredibilitas makalah:** model ini adalah usulan kebijakan `[synthesis]`. Himpunan instans sintetis yang **terdokumentasi dan terkalibrasi** memungkinkan penelaah menjalankan ulang semuanya, memenuhi standar replikabilitas yang dinyatakan Haque et al. (2026, pdf p. 78) untuk rumus fiskal: setiap pejabat atau warga negara biasa harus dapat dengan mudah menduplikasi perhitungan yang dilakukan oleh Sekretariat NFC (Haque et al. 2026, pdf p. 78). Data sintetis terdokumentasi dengan pijakan geografis nyata adalah pengganti yang transparan ketika mikrodata fiskal nasional belum tersedia `[synthesis]`.

## Pola kerahasiaan

**Bearman et al. (2023, pdf p. 5)** memberikan pendekatan pendamping ketika data asli bersifat rahasia (lokasi mahasiswa): **sampel yang dianonimkan dan diacak** dirilis ke publik:

> Sebuah himpunan data sampel akan disediakan dengan data yang dianonimkan dan diacak yang dapat digunakan untuk mendemonstrasikan kegunaan aplikasi dan pengembangan pustaka. *(terjemahan dari Bearman et al. 2023, pdf p. 5)*

Secara bersama-sama: Willigen (2023, pdf p. 27) menunjukkan cara *membangun* instans sintetis; Bearman et al. (2023, pdf p. 5) menunjukkan cara *merilis* sampel aman di samping data nyata yang rahasia `[synthesis]`.

## Batasan yang jujur

- Hasil sintetis **tidak mengestimasi besaran dunia nyata** — hasil tersebut menguji konsistensi internal, skalabilitas, dan perilaku mekanisme, bukan dampak kebijakan; makalah harus menyatakan hal ini secara eksplisit (lihat [[Federation Research/Future Improvement]] Gap 4: pengukuran biaya penyediaan layanan masih menjadi kesenjangan empiris) `[synthesis]`.
- Kalibrasi terhadap statistik agregat nyata (total anggaran, total populasi, dan ketimpangan fiskal yang diketahui seperti pada Anisyah et al. 2026) adalah disiplin mitigasi yang diperlukan `[synthesis]`.

## Catatan terkait
- [[Spatial and Location-Allocation Models]] — model yang menerima instans ini
- [[Resource Allocation with PuLP]] — jalur *solver*
- [[Vector Math with NumPy]] — lapisan numerik untuk pembangkitan
- [[Federation Research/Future Improvement]] — tempat kesenjangan empiris dicatat
