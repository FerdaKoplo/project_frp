---
audit: verified
audit_date: 2026-12-06
---
# Graph Modeling with NetworkX

> **Status: corpus-ABSENT topic.** Zero of the 42 algorithm PDFs mention NetworkX `[external]`. Graph *mathematics* is everywhere in the corpus; the Python *library* is nowhere `[synthesis]`. This note assembles what the corpus gives mathematically, states what NetworkX would add, and marks the library details as **external knowledge requiring verification** `[external]`.

## What the corpus gives: the graph is the model

Four corpus sources build or analyze graph models explicitly:

**Ishimatsu et al. (2013, pdf p. 1)** — the most explicit graph modeller in the corpus:

> "The objective of this paper is to develop a comprehensive graph-theoretic modeling framework to quantitatively evaluate and optimize space exploration logistics from a 'network' perspective." (Ishimatsu et al. 2013, pdf p. 1)

Their node list defines the model: `"lunar south pole (LSP), Phobos (PHOB), Deimos (DEIM)"` (Ishimatsu et al. 2013, pdf p. 4) — each candidate depot or ISRU site becomes a node; each transport leg becomes an arc with cost and capacity. **This is how an archipelago can be modelled: inhabited islands = nodes, shipping lanes = arcs, port capacity = arc bound** `[synthesis]`.

**CME 305 Lecture 3 (pdf p. 3)** — the residual network as a graph construction:

> "The advantage of the residual network R(N, f) is that any path P from s to t in R(N, f) gives a path along which we can increase the flow, including ones that reverse previously assigned flow. Building the residual network and augmenting along an s-t path forms the core of Ford-Fulkerson algorithm." (CME 305 Lecture 3, pdf p. 3)

**Park (2015, pdf p. 1)** (Stanford CS 97SI) — max flow, min cut, bipartite matching, and min-cost max-flow framed as graph problems (Park 2015, pdf p. 1).

**Goldberg et al. (1990, pdf p. 21)** — the algorithms run on adjacency structure: `n` nodes, `m` arcs, with complexity bounds `"polynomial in n and m"` (Goldberg et al. 1990, pdf p. 21).

## The gap: no Python graph code anywhere

What the corpus's applied papers use:

| Paper | Graph software | Role |
|---|---|---|
| Bearman et al. 2023 (p-median) | `pandas`, `geopandas`, `NumPy`, `gurobipy`, `spopt` (Bearman et al. 2023, pdf p. 5) | spatial data + solver; **no graph library** — the network is implicit in the cost matrix `c_ij` `[synthesis]` |
| Willigen 2023 (location-allocation) | Gurobi, custom GA (Willigen 2023, pdf p. 27) | cost matrix `Cij`, not a graph object (Willigen 2023, pdf p. 27) |
| Ishimatsu et al. 2013 | MATLAB `cplexlp` (Ishimatsu et al. 2013, pdf p. 11) | graph matrices built in MATLAB (Ishimatsu et al. 2013, pdf p. 11) |
| Trdlička et al. n.d. | distributed algorithm in-network (Trdlička et al. n.d., pdf p. 1) | the network *is* the deployment (Trdlička et al. n.d., pdf p. 1) |

**Key observation:** in these applied cases the "graph" is operationalized as a **cost/distance matrix** or incidence matrix rather than a Python graph data structure `[synthesis]`. For optimization itself this is enough — LP solvers consume matrices `[synthesis]`. A graph library becomes necessary only for **graph algorithms** (connectivity checks, shortest paths, MST, max flow) or for **model construction from geographic data** (building the network from ports and lanes before computing costs) `[external]`.

## What NetworkX would add `[external]`

| Capability | Why the archipelagic model needs it | Corpus support for the need |
|---|---|---|
| Build graph from island coordinates + port list `[external]` | constructing arcs for Ishimatsu-style network modelling `[synthesis]` | Ishimatsu et al. (2013, pdf p. 1) motivates the graph-theoretic framework; no Python code |
| Shortest paths (Dijkstra) `[external]` | distance basis for the cost-of-provision index `c_ij` `[synthesis]` | Willigen (2023, pdf p. 27) uses Euclidean × 1.2 instead ([[Synthetic Data Generation]]) — a *graph* shortest path would measure sea lanes directly `[synthesis]` |
| Connectivity analysis `[external]` | which islands can reach which — identifies the min-cut constraint `[synthesis]` | CME 305 Lecture 3 (pdf p. 3) and Park (2015, pdf p. 1) give max-flow/min-cut theory |
| Max-flow / min-cost-flow solvers `[external]` | validate LP results against specialized algorithms `[synthesis]` | Swanson et al. (n.d., pdf p. 1) on exploiting network special structure |
| Centrality / betweenness `[external]` | identify chokepoint ports for infrastructure priority `[external]` | **no corpus source** — marked as `[external]` |
| Generation of synthetic networks `[external]` | test instances with realistic topology `[synthesis]` | the synthetic-data method of Willigen (2023, pdf p. 27) is geographic, not graph-based |

**Honest framing for the paper:** NetworkX belongs to the *implementation* layer, not the scientific layer `[synthesis]`. The paper can specify the model fully (nodes, arcs, costs, capacities) without it, and name NetworkX as the intended construction tool with API details verified externally `[external]`.

## The minimal network the federal model needs `[synthesis]`

Stated graph-theoretically (derived from Ishimatsu et al. 2013, pdf p. 4 and Israel et al. 1999, pdf p. 1) `[synthesis]`:

```
G = (N, A)
  N = {islands, mainland hubs, tier capitals}          each with:
        b_i  net fiscal supply/demand                  (Ishimatsu et al. 2013 mass balance)
        need_i, capacity_i, effort_i                   (federal formula inputs)
  A = {feasible transfer/transport relations}          each with:
        c_ij  unit cost or penalty                     (Israel et al. 1999 priorities)
        u_ij  capacity (port, shipping lane, budget window)
        l_ij  lower bound (usually 0)
  solve:  min Σ c_ij x_ij
          s.t.  mass balance, flow bounds              (Ishimatsu et al. 2013 formulation)
```

That is a complete graph model of the archipelagic transfer system, with its mathematical structure anchored in the corpus `[synthesis]`. **The math is specified; only the Python glue is external** `[synthesis]`.

## Verification tasks before the paper

1. Confirm NetworkX API for graph construction, shortest paths, and centrality `[external]`.
2. Decide whether sea-lane distances replace the Euclidean × 1.2 approximation of Willigen (2023, pdf p. 27) `[synthesis]`.
3. If max flow is used to bound transport capacity, cross-check the CME 305 Lecture 3 (pdf p. 3) formulation against NetworkX documentation `[external]`.

## Related notes
- [[Network Flow Algorithms]] — the algorithms that run on this graph
- [[Spatial and Location-Allocation Models]] — where geography becomes `c_ij`
- [[Synthetic Data Generation]] — Willigen's geographic instance construction
- [[Vector Math with NumPy]] — the numerical layer underneath

## Sources
- Bearman et al. 2023 — *Developing capacitated p-median location-allocation model in the spopt library to allow UCL student teacher placements using public transport* — `algorithm/300535.pdf`
- "CME 305: Discrete Mathematics and Algorithms - Lecture 3" (Stanford; network flow lecture — identification uncertain, no author) — `algorithm/3.pdf`
- Goldberg et al. 1990 — *Network Flow Algorithms* — `algorithm/Network.Flow.Algorithms.pdf`
- Ishimatsu et al. 2013 — *A Generalized Multi-Commodity Network Flow Model for Space Exploration Logistics* — `algorithm/ishimatsu2013.pdf`
- Israel et al. 1999 — *PRIORITY PRESERVING UNIT PENALTIES IN NETWORK FLOW MODELING* — `algorithm/PriorityPenaltyPaper.pdf`
- Park 2015 — *Network Flow Problems (CS 97SI, Stanford University)* — `algorithm/08-network-flow-problems.pdf`
- Swanson et al. n.d. — *Education Series #4: An "Out-of-Kilter" Network Tutorial* — `algorithm/1216978.1216980.pdf`
- Trdlička et al. n.d. — *Distributed Algorithm for Energy Optimal Multi-Commodity Network Flow Routing in Sensor Networks* — `algorithm/Hanzalek10_172685.pdf`
- Willigen 2023 — *The Multi-commodity Capacitated Discrete Location-allocation Model* — `algorithm/multicommodity_capacitated_discrete_locationalloc-groen_kennisnet_640256.pdf`

## To verify
- [external] NetworkX Python library API (graph construction, Dijkstra shortest paths, max-flow/min-cut, betweenness centrality) — absent from corpus; verify against official NetworkX documentation.

---

# Bahasa Indonesia

# Pemodelan Graf dengan NetworkX

> **Status: topik TIDAK ADA di korpus.** Nol dari 42 PDF algoritma menyebut NetworkX `[external]`. *Matematika* graf ada di mana-mana dalam korpus; *pustaka* Python-nya tidak ada di mana pun `[synthesis]`. Catatan ini merangkum apa yang diberikan korpus secara matematis, menyatakan apa yang akan ditambahkan NetworkX, dan menandai detail pustaka tersebut sebagai **pengetahuan eksternal yang perlu diverifikasi** `[external]`.

## Apa yang diberikan korpus: graf adalah modelnya

Empat sumber korpus membangun atau menganalisis model graf secara eksplisit:

**Ishimatsu et al. (2013, pdf p. 1)** — pemodel graf paling eksplisit dalam korpus:

> Tujuan makalah ini adalah mengembangkan kerangka pemodelan berbasis teori graf yang komprehensif untuk mengevaluasi dan mengoptimalkan logistik eksplorasi antariksa secara kuantitatif dari perspektif "jaringan". *(terjemahan dari Ishimatsu et al. 2013, pdf p. 1)*

Daftar simpul mereka mendefinisikan modelnya: `"lunar south pole (LSP), Phobos (PHOB), Deimos (DEIM)"` (Ishimatsu et al. 2013, pdf p. 4) — setiap calon depot atau lokasi ISRU menjadi simpul; setiap ruas transportasi menjadi busur dengan biaya dan kapasitas. **Begitulah cara kepulauan dapat dimodelkan: pulau berpenghuni = simpul, jalur pelayaran = busur, kapasitas pelabuhan = batas busur** `[synthesis]`.

**CME 305 Lecture 3 (pdf p. 3)** — jaringan residual sebagai konstruksi graf:

> Keunggulan jaringan residual `R(N, f)` adalah bahwa setiap lintasan `P` dari `s` ke `t` di `R(N, f)` memberikan lintasan untuk menambah aliran, termasuk yang membalik aliran yang telah ditetapkan sebelumnya. Membangun jaringan residual dan melakukan augmentasi sepanjang lintasan `s-t` membentuk inti algoritma Ford-Fulkerson. *(terjemahan dari CME 305 Lecture 3, pdf p. 3)*

**Park (2015, pdf p. 1)** (Stanford CS 97SI) — aliran maksimum (*max flow*), potongan minimum (*min cut*), pencocokan bipartit, dan aliran maksimum berbiaya minimum dirumuskan sebagai masalah graf (Park 2015, pdf p. 1).

**Goldberg et al. (1990, pdf p. 21)** — algoritma berjalan pada struktur ketetanggaan (*adjacency structure*): `n` simpul, `m` busur, dengan batas kompleksitas polinomial dalam `n` dan `m` (*"polynomial in n and m"*, Goldberg et al. 1990, pdf p. 21).

## Kesenjangan: tidak ada kode graf Python di mana pun

Perangkat lunak yang digunakan makalah terapan di korpus:

| Makalah | Perangkat lunak graf | Peran |
|---|---|---|
| Bearman et al. 2023 (p-median) | `pandas`, `geopandas`, `NumPy`, `gurobipy`, `spopt` (Bearman et al. 2023, pdf p. 5) | data spasial + *solver*; **tanpa pustaka graf** — jaringan bersifat implisit di matriks biaya `c_ij` `[synthesis]` |
| Willigen 2023 (lokasi-alokasi) | Gurobi, GA kustom (Willigen 2023, pdf p. 27) | matriks biaya `Cij`, bukan objek graf (Willigen 2023, pdf p. 27) |
| Ishimatsu et al. 2013 | MATLAB `cplexlp` (Ishimatsu et al. 2013, pdf p. 11) | matriks graf dibangun di MATLAB (Ishimatsu et al. 2013, pdf p. 11) |
| Trdlička et al. n.d. | algoritma terdistribusi dalam jaringan (Trdlička et al. n.d., pdf p. 1) | jaringan itu sendiri adalah *deployment*-nya (Trdlička et al. n.d., pdf p. 1) |

**Pengamatan kunci:** pada kasus-kasus terapan ini, "graf" dioperasionalkan sebagai **matriks biaya/jarak** atau matriks insidensi, bukan struktur data graf Python `[synthesis]`. Untuk optimasi sendiri ini sudah cukup — *solver* LP mengonsumsi matriks `[synthesis]`. Pustaka graf hanya diperlukan untuk **algoritma graf** (cek konektivitas, lintasan terpendek, MST, aliran maksimum) atau untuk **konstruksi model dari data geografis** (membangun jaringan dari pelabuhan dan jalur laut sebelum menghitung biaya) `[external]`.

## Apa yang akan ditambahkan NetworkX `[external]`

| Kemampuan | Mengapa model kepulauan membutuhkannya | Dukungan korpus atas kebutuhannya |
|---|---|---|
| Membangun graf dari koordinat pulau + daftar pelabuhan `[external]` | menyusun busur untuk pemodelan jaringan ala Ishimatsu `[synthesis]` | Ishimatsu et al. (2013, pdf p. 1) memotivasi kerangka teori graf; tanpa kode Python |
| Lintasan terpendek (Dijkstra) `[external]` | dasar jarak untuk indeks biaya penyediaan `c_ij` `[synthesis]` | Willigen (2023, pdf p. 27) memakai Euklides × 1,2 ([[Synthetic Data Generation]]) — lintasan terpendek *graf* akan mengukur jalur laut secara langsung `[synthesis]` |
| Analisis konektivitas `[external]` | pulau mana dapat menjangkau pulau mana — mengidentifikasi kendala *min-cut* `[synthesis]` | CME 305 Lecture 3 (pdf p. 3) dan Park (2015, pdf p. 1) memberi teori *max-flow/min-cut* |
| *Solver* *max-flow* / *min-cost-flow* `[external]` | memvalidasi hasil LP terhadap algoritma khusus `[synthesis]` | Swanson et al. (n.d., pdf p. 1) tentang pemanfaatan struktur khusus jaringan |
| Sentralitas / *betweenness* `[external]` | mengidentifikasi pelabuhan titik sumbat (*chokepoint*) untuk prioritas infrastruktur `[external]` | **tidak ada sumber di korpus** — ditandai sebagai `[external]` |
| Pembangkitan jaringan sintetis `[external]` | instans uji dengan topologi realistis `[synthesis]` | metode data sintetis Willigen (2023, pdf p. 27) bersifat geografis, bukan berbasis graf |

**Pembingkaian yang jujur untuk makalah:** NetworkX termasuk dalam lapisan *implementasi*, bukan lapisan ilmiah `[synthesis]`. Makalah dapat menspesifikasikan model secara penuh (simpul, busur, biaya, kapasitas) tanpanya, dan menyebut NetworkX sebagai alat konstruksi yang direncanakan dengan detail API diverifikasi secara eksternal `[external]`.

## Jaringan minimal yang dibutuhkan model federal `[synthesis]`

Dinyatakan secara teori graf (diturunkan dari Ishimatsu et al. 2013, pdf p. 4 dan Israel et al. 1999, pdf p. 1) `[synthesis]`:

```
G = (N, A)
  N = {pulau, hub daratan, ibu kota tingkatan}         masing-masing dengan:
        b_i  pasokan/permintaan fiskal neto            (neraca massa Ishimatsu et al. 2013)
        need_i, capacity_i, effort_i                   (masukan rumus federal)
  A = {relasi transfer/transportasi yang layak}        masing-masing dengan:
        c_ij  biaya atau penalti satuan                (prioritas Israel et al. 1999)
        u_ij  kapasitas (pelabuhan, jalur pelayaran, pagu anggaran)
        l_ij  batas bawah (biasanya 0)
  selesaikan:  min Σ c_ij x_ij
               s.t.  neraca massa, batas aliran        (formulasi Ishimatsu et al. 2013)
```

Itu adalah model graf lengkap untuk sistem transfer kepulauan, dengan struktur matematisnya tertambat di korpus `[synthesis]`. **Matematikanya sudah ditentukan; hanya perekat Python-nya yang eksternal** `[synthesis]`.

## Tugas verifikasi sebelum makalah

1. Konfirmasi API NetworkX untuk konstruksi graf, lintasan terpendek, dan sentralitas `[external]`.
2. Putuskan apakah jarak jalur laut menggantikan aproksimasi Euklides × 1,2 milik Willigen (2023, pdf p. 27) `[synthesis]`.
3. Jika *max flow* digunakan untuk membatasi kapasitas transportasi, cocokkan formulasi CME 305 Lecture 3 (pdf p. 3) dengan dokumentasi NetworkX `[external]`.

## Catatan terkait
- [[Network Flow Algorithms]] — algoritma yang berjalan di atas graf ini
- [[Spatial and Location-Allocation Models]] — tempat geografi menjadi `c_ij`
- [[Synthetic Data Generation]] — konstruksi instans geografis ala Willigen
- [[Vector Math with NumPy]] — lapisan numerik di bawahnya
