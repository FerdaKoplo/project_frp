---
audit: verified
audit_date: 2026-12-06
---
# Network Flow Algorithms

> Source basis: Goldberg, Tardos & Tarjan 1990 (Springer, *Algorithms and Combinatorics* 9) — BEST source; Stanford CME 305 lecture; Park 2015 (Stanford CS 97SI slides); Swanson & Woolsey (out-of-kilter tutorial); Ishimatsu et al. 2013 (AIAA, generalized MCNF); Trdlička & Hanzálek (distributed MCNF); Trivella et al. 2021 & Karsten et al. 2015 (liner shipping MCNF); Israel & Lund 1999 (penalty-based flow).

**A network flow model is an LP that happens to look like a graph** — nodes, arcs, capacities, and conservation of flow (Swanson et al. n.d., pdf p. 1; Ishimatsu et al. 2013, pdf p. 6). Because of that structure it solves far faster than a general LP (Swanson et al. n.d., pdf p. 1), and for the federal model it is a natural language for *anything that moves*: money between tiers, goods between islands, services between facilities `[synthesis]`.

## Why flow structure is worth exploiting

**Swanson & Woolsey (Swanson et al. n.d., pdf p. 1)** (INFORMS Education Series) make the case bluntly:

> "Network flow algorithms have been developed to handle a special class of linear programming problems. These problems may each be described by a network whose links carry flow. Network algorithms take advantage of this special structure to produce an optimal solution much more quickly, with less storage required, and with virtually no round off error in comparison with general linear programming codes." (Swanson et al. n.d., pdf p. 1)

**Goldberg, Tardos & Tarjan (Goldberg et al. 1990, pdf p. 1)** open the survey with the field's self-placement:

> "Network flow problems are central problems in operations research, computer science, and engineering and they arise in many real world applications. Starting with early work in linear programming and spurred by the classic book of Ford and Fulkerson [26], the study of such problems has led to continuing improvements in the efficiency of network flow algorithms." (Goldberg et al. 1990, pdf p. 1)

**Ishimatsu et al. (2013, pdf p. 11)** state the modelling pay-off — LP solves fast and certifiably:

> "One advantage of the LP formulation is that it can be quickly solved and that if solved, the solution is guaranteed to be optimal. This advantage of LP allows us to solve a number of instances." (Ishimatsu et al. 2013, pdf p. 11)

## The minimum-cost flow formulation

**Ishimatsu et al. (2013, pdf p. 6)** — the canonical form:

> Minimize `J = Σ_(i,j)∈A c_ij x_ij` (1)
> subject to `Σ_(j:(i,j)∈A) x_ij − Σ_(j:(j,i)∈A) x_ji <= b_i  ∀ i ∈ N` (2a)
> `l_ij <= x_ij <= u_ij  ∀ (i,j) ∈ A` (2b)
> "where u_ij denotes a capacity and l_ij denotes a lower bound, which is zero in most applications. We refer to the constraints in Eqs. (2a) and (2b) as **mass balance constraints** and **flow bound constraints**, respectively." (Ishimatsu et al. 2013, pdf p. 6)

Read in federal terms: arcs = transfer channels and freight routes between tiers/islands; `c_ij` = unit cost (or penalty — see [[Modeling Federal Constraints & Penalties]]); `b_i` = net supply at node *i* (a rich province emits, a poor province absorbs); `u_ij` = capacity of a shipping lane or a capped transfer window `[synthesis]`.

## Max flow and the max-flow/min-cut theorem

From the **Stanford CME 305** lecture:

> "Corollary 1 (Max-Flow/Min-Cut) The minimum cut value in a network is the same as the maximum flow value. Corollary 2 (Integral Flow) If all edge capacities in a network are non-negative integers, then there exists an integral maximum flow." (Stanford CME 305, pdf p. 4)

And the residual-network idea that powers Ford–Fulkerson:

> "The advantage of the residual network R(N, f) is that any path P from s to t in R(N, f) gives a path along which we can increase the flow, including ones that reverse previously assigned flow. Building the residual network and augmenting along an s-t path forms the core of Ford-Fulkerson algorithm." (Stanford CME 305, pdf p. 3)

**Min-cut's federal meaning:** the cheapest set of arcs whose removal disconnects source from sink is also the maximum flow (Stanford CME 305, pdf p. 4). If the archipelago is connected to the mainland by three ports, no allocation scheme can move more than those ports carry — **the min cut is the physical upper bound on equalization-by-transport**, and infrastructure investment is the act of raising the min cut `[synthesis]`.

## The complexity ladder

**Goldberg, Tardos & Tarjan (Goldberg et al. 1990, pdf p. 2)** give the canonical progression:

> "The first pseudopolynomial algorithm for the maximum flow problem is the augmenting path algorithm of Ford and Fulkerson [27, 26]. Dinic [21] and Edmonds and Karp [22] independently obtained polynomial versions of the augmenting path algorithm." (Goldberg et al. 1990, pdf p. 2)

> "The first pseudopolynomial algorithm for the minimum-cost circulation problem is the out-of-kilter method, which was developed independently by Yakovleva [105], Minty [77], and Fulkerson [32]. The first polynomial algorithm for the minimum-cost circulation problem is due to Edmonds and Karp [22]." (Goldberg et al. 1990, pdf p. 2)

> "The first strongly polynomial algorithm for the minimum-cost circulation problem was designed by Tardos [96]." (Goldberg et al. 1990, pdf p. 2)

With: `"An algorithm is strongly polynomial if its running time has a bound that is polynomial in n and m."` (Goldberg et al. 1990, pdf p. 2)

**Park (2015, pdf p. 13)** (Stanford CS 97SI slides) makes pseudopolynomiality concrete:

> "If the max-flow is f*, the time complexity is O((n + m) f*) — 'Bad' in that it depends on the output of the algorithm — Nonetheless, easy to code and works well in practice" (Park 2015, pdf p. 13)

Full complexity detail: [[Algorithmic Bottlenecks and NP]].

## Multi-commodity flows: the archipelagic case

Single commodity = one good, one source-sink pair; real logistics is **multi-commodity** — many goods, many origins and destinations — and this is where the corpus concentrates `[synthesis]`.

**Trdlička & Hanzálek (Trdlička et al. n.d., pdf p. 1)** formalize the multi-commodity routing problem as LP:

> "The routing problem is described as a minimum-cost multi-commodity network flow problem by Linear programming. Based on the convex programming theory we use the dual decomposition theorem to derive the distributed algorithm." (Trdlička et al. n.d., pdf p. 1)

**Karsten et al. (2015, pdf p. 3)** draw the complexity line:

> "The MCF problem can be formulated as a linear programming problem which can be solved in polynomial time ... In order to include the transit time constraint one has to solve an extended version of the problem, the time constrained MCF problem, which is NP-hard. This is easily shown by reduction from the shortest weight constrained path problem." (Karsten et al. 2015, pdf p. 3)

**Ishimatsu et al. (2013, pdf p. 1)** push the model to a **generalized** MCNF (flows transform at nodes — propellant produced from regolith) and demonstrate the engineering pay-off: `"The solution saves 67.5% from the Mars DRA 5.0 reference scenario in terms of the initial mass in low-Earth orbit (IMLEO)"` (Ishimatsu et al. 2013, pdf p. 1).

**Federal reading:** money is closer to a **single commodity** than to multi-commodity freight — a transfer unit is fungible. But *service delivery* to islands is genuinely multi-commodity (health, education, fuel, water each with own origins and destinations), which is why the archipelagic model needs both layers `[synthesis]`.

## Distributed computation of flows — the federal deep link

**Trdlička & Hanzálek (Trdlička et al. n.d., pdf p. 1)** (sensor networks) compute the optimum **without a central node**:

> "The algorithm computes the energy optimal routing in the network without any central node or the knowledge about the whole network structure. Each node only needs to know the flow which it is supposed to send or receive and the costs and capacities of the neighboring links." (Trdlička et al. n.d., pdf p. 1)

The technique is **dual decomposition** (Trdlička et al. n.d., pdf p. 1) — the centre broadcasts dual variables (shadow prices) and each node optimizes locally. **This is a mathematical analogue of "decentralized but coordinated" federal planning**: provinces hold their own information (true local costs, local preferences — see [[Federation Research/What is Federation]]), the centre sets prices/transfers, and the system reaches the same optimum a central planner would `[synthesis]`.

## Penalty-based flow — the bridge to the constraint note

**Israel & Lund (Israel et al. 1999, pdf p. 1)** use cost coefficients to encode legal priorities inside a min-cost flow (Truckee-Carson water rights). Their lesson and the scaling warning are in [[Modeling Federal Constraints & Penalties]]:

> "The overarching principle for setting unit penalties for priority-based operations is that senior unit penalties must exceed the combined junior unit penalties for any feasible competing space-time path through the system." (Israel et al. 1999, pdf p. 1)

## Where flows sit in this vault `[synthesis]`

| Need | Model | Note |
|---|---|---|
| Money between tiers | min-cost flow with penalties | this note + [[Modeling Federal Constraints & Penalties]] |
| Goods/services across islands | multi-commodity flow | this note |
| Facility siting | p-median / covering | [[Spatial and Location-Allocation Models]] |
| Fairness hard constraint | LSCP (covering model) `[synthesis]` | [[Spatial and Location-Allocation Models]] |

## Related notes
- [[Algorithmic Bottlenecks and NP]] — the complexity classes above
- [[Graph Modeling with NetworkX]] — the (absent) Python graph layer these models need
- [[Modeling Federal Constraints & Penalties]] — penalties as flow costs
- [[Federation Research/What is Resources Planning]] — the policy chain this formalizes

## Sources
- Goldberg, Tardos & Tarjan 1990 — *Network Flow Algorithms* — `journals/algorithm/Network.Flow.Algorithms.pdf`
- Ishimatsu et al. 2013 — *Generalized Multi-Commodity Network Flows: Case Studies in Space Logistics and Complex Infrastructure Systems* — `journals/algorithm/ishimatsu2013.pdf`
- Israel & Lund 1999 — *Priority Preserving Unit Penalties in Network Flow Modeling* — `journals/algorithm/PriorityPenaltyPaper.pdf`
- Karsten et al. 2015 — *The Time Constrained Multi-Commodity Network Flow Problem and Its Application to Liner Shipping Network Design* — `journals/algorithm/thetime.pdf`
- Park 2015 — *Network Flow Problems (Stanford CS 97SI Slides)* — `journals/algorithm/08-network-flow-problems.pdf`
- Stanford CME 305 — *Discrete Mathematics and Algorithms (Max-Flow / Min-Cut Lecture)* — `journals/algorithm/3.pdf`
- Swanson & Woolsey n.d. — *The Out-of-Kilter Algorithm* — `journals/algorithm/1216978.1216980.pdf`
- Trdlička & Hanzálek n.d. — *Distributed Multi-Commodity Network Flow Algorithm* — `journals/algorithm/Hanzalek10_172685.pdf`
- Trivella et al. 2021 — *Liner Shipping Network Design with Empty Container Repositioning* — `journals/algorithm/1_s2.0_S1366554521001137_main.pdf`

---

# Bahasa Indonesia

# Algoritma Aliran Jaringan (*Network Flow*)

**Model aliran jaringan adalah LP yang berbentuk graf** — simpul (*nodes*), busur (*arcs*), kapasitas, dan kekekalan aliran (Swanson et al. n.d., pdf p. 1; Ishimatsu et al. 2013, pdf p. 6). Berkat struktur tersebut, model ini dapat diselesaikan jauh lebih cepat daripada LP umum (Swanson et al. n.d., pdf p. 1), dan bagi model federal ia menjadi bahasa alami untuk *segala sesuatu yang bergerak*: uang antartingkatan, barang antarpulau, serta layanan antarfasilitas `[synthesis]`.

## Mengapa struktur aliran layak dimanfaatkan

**Swanson & Woolsey (Swanson et al. n.d., pdf p. 1)** (Seri Pendidikan INFORMS) menyatakannya secara lugas:

> Algoritma aliran jaringan dikembangkan untuk menangani kelas khusus dari persoalan pemrograman linear. Persoalan-persoalan ini masing-masing dapat digambarkan oleh sebuah jaringan yang tautannya membawa aliran. Algoritma jaringan memanfaatkan struktur khusus tersebut untuk menghasilkan solusi optimal jauh lebih cepat, dengan kebutuhan penyimpanan lebih sedikit, dan hampir tanpa galat pembulatan dibandingkan kode pemrograman linear umum. *(terjemahan dari Swanson et al. n.d., pdf p. 1)*

**Goldberg, Tardos & Tarjan (Goldberg et al. 1990, pdf p. 1)** membuka survei mereka dengan menempatkan bidang ini di pusat optimasi:

> Persoalan aliran jaringan merupakan persoalan sentral dalam riset operasi, ilmu komputer, dan rekayasa, serta muncul dalam banyak aplikasi dunia nyata. Dimulai dari karya awal pemrograman linear dan dipicu oleh buku klasik Ford dan Fulkerson [26], kajian atas persoalan semacam ini terus menghasilkan peningkatan efisiensi algoritma aliran jaringan. *(terjemahan dari Goldberg et al. 1990, pdf p. 1)*

**Ishimatsu et al. (2013, pdf p. 11)** menegaskan manfaat pemodelannya — LP selesai cepat dan terjamin optimal:

> Salah satu keunggulan formulasi LP adalah bahwa ia dapat diselesaikan dengan cepat dan apabila selesai, solusinya dijamin optimal. Keunggulan LP ini memungkinkan kita menyelesaikan banyak instans. *(terjemahan dari Ishimatsu et al. 2013, pdf p. 11)*

## Formulasi *minimum-cost flow*

**Ishimatsu et al. (2013, pdf p. 6)** — bentuk kanonik:

> Minimalkan `J = Σ_(i,j)∈A c_ij x_ij` (1)
> dengan kendala `Σ_(j:(i,j)∈A) x_ij − Σ_(j:(j,i)∈A) x_ji <= b_i  ∀ i ∈ N` (2a)
> `l_ij <= x_ij <= u_ij  ∀ (i,j) ∈ A` (2b)
> di mana `u_ij` menyatakan kapasitas dan `l_ij` menyatakan batas bawah, yang bernilai nol pada sebagian besar aplikasi. Kendala pada Pers. (2a) dan (2b) masing-masing disebut **kendala keseimbangan massa** (*mass balance constraints*) dan **kendala batas aliran** (*flow bound constraints*). *(terjemahan dari Ishimatsu et al. 2013, pdf p. 6)*

Dibaca dalam konteks federal: busur = kanal transfer dan rute angkutan antartingkatan/antarpulau; `c_ij` = biaya satuan (atau penalti — lihat [[Modeling Federal Constraints & Penalties]]); `b_i` = pasokan neto di simpul *i* (provinsi kaya menyalurkan, provinsi miskin menyerap); `u_ij` = kapasitas jalur pelayaran atau batas pagu kanal transfer `[synthesis]`.

## Aliran maksimum dan teorema *max-flow/min-cut*

Dari kuliah **Stanford CME 305**:

> Akibat 1 (Max-Flow/Min-Cut): Nilai potongan minimum (minimum cut) dalam suatu jaringan sama dengan nilai aliran maksimum. Akibat 2 (Integral Flow): Jika seluruh kapasitas sisi dalam jaringan merupakan bilangan bulat non-negatif, maka terdapat aliran maksimum yang bernilai bilangan bulat. *(terjemahan dari Stanford CME 305, pdf p. 4)*

Serta gagasan jaringan residual (*residual network*) yang menggerakkan algoritma Ford–Fulkerson:

> Keunggulan jaringan residual R(N, f) adalah bahwa setiap lintasan P dari s ke t di dalam R(N, f) memberikan jalur untuk meningkatkan aliran, termasuk jalur yang membalikkan aliran yang telah ditetapkan sebelumnya. Membangun jaringan residual dan menambah aliran sepanjang lintasan s-t membentuk inti algoritma Ford-Fulkerson. *(terjemahan dari Stanford CME 305, pdf p. 3)*

**Makna *min-cut* bagi negara federal:** himpunan busur termurah yang pemutusannya memisahkan sumber dari tujuan sekaligus merupakan aliran maksimum (Stanford CME 305, pdf p. 4). Jika suatu kepulauan terhubung ke daratan utama oleh tiga pelabuhan, tidak ada skema alokasi yang dapat memindahkan barang melebihi kapasitas ketiga pelabuhan tersebut — ***min-cut* adalah batas atas fisik bagi pemerataan berbasis transportasi**, dan investasi infrastruktur adalah upaya menaikkan nilai *min-cut* `[synthesis]`.

## Tangga kompleksitas

**Goldberg, Tardos & Tarjan (Goldberg et al. 1990, pdf p. 2)** memaparkan perkembangan kanoniknya:

> Algoritma pseudopolinomial pertama untuk persoalan aliran maksimum adalah algoritma lintasan penambah (augmenting path) oleh Ford dan Fulkerson [27, 26]. Dinic [21] serta Edmonds dan Karp [22] secara terpisah memperoleh versi polinomial dari algoritma lintasan penambah tersebut. *(terjemahan dari Goldberg et al. 1990, pdf p. 2)*

> Algoritma pseudopolinomial pertama untuk persoalan sirkulasi biaya minimum adalah metode out-of-kilter, yang dikembangkan secara terpisah oleh Yakovleva [105], Minty [77], dan Fulkerson [32]. Algoritma polinomial pertama untuk persoalan sirkulasi biaya minimum berasal dari Edmonds dan Karp [22]. *(terjemahan dari Goldberg et al. 1990, pdf p. 2)*

> Algoritma strongly polynomial pertama untuk persoalan sirkulasi biaya minimum dirancang oleh Tardos [96]. *(terjemahan dari Goldberg et al. 1990, pdf p. 2)*

Dengan definisi: suatu algoritma disebut *strongly polynomial* apabila waktu berjalannya memiliki batas yang polinomial terhadap `n` dan `m` (Goldberg et al. 1990, pdf p. 2).

**Park (2015, pdf p. 13)** (salindia Stanford CS 97SI) menjelaskan makna konkret pseudopolinomialitas:

> Jika aliran maksimum adalah f*, kompleksitas waktunya adalah O((n + m) f*) — "Buruk" karena bergantung pada keluaran algoritma — Namun demikian, mudah dikodekan dan bekerja baik dalam praktik. *(terjemahan dari Park 2015, pdf p. 13)*

Rincian kompleksitas selengkapnya: [[Algorithmic Bottlenecks and NP]].

## Aliran multi-komoditas: kasus kepulauan

Komoditas tunggal = satu jenis barang, satu pasangan sumber-tujuan; logistik nyata bersifat **multi-komoditas** — banyak barang, banyak asal dan tujuan — dan di sinilah korpus ini berfokus `[synthesis]`.

**Trdlička & Hanzálek (Trdlička et al. n.d., pdf p. 1)** memformalkan perutean multi-komoditas sebagai LP:

> Persoalan perutean digambarkan sebagai persoalan aliran jaringan multi-komoditas biaya minimum melalui Pemrograman Linear. Berdasarkan teori pemrograman konveks, kami menggunakan teorema dekomposisi dual untuk menurunkan algoritma terdistribusi. *(terjemahan dari Trdlička et al. n.d., pdf p. 1)*

**Karsten et al. (2015, pdf p. 3)** menarik garis batas kompleksitasnya:

> Persoalan MCF dapat diformalkan sebagai persoalan pemrograman linear yang dapat diselesaikan dalam waktu polinomial ... Untuk menyertakan kendala waktu tempuh, seseorang harus menyelesaikan versi diperluasnya, yakni persoalan MCF berkendala waktu (time constrained MCF), yang bersifat NP-hard. Hal ini mudah ditunjukkan melalui reduksi dari persoalan shortest weight constrained path. *(terjemahan dari Karsten et al. 2015, pdf p. 3)*

**Ishimatsu et al. (2013, pdf p. 1)** mendorong model ke MCNF **tergeneralisasi** (aliran bertransformasi di simpul) dan mencatat penghematan 67,5% dari skenario rujukan Mars DRA 5.0 dalam hal massa awal di orbit Bumi rendah (IMLEO) (Ishimatsu et al. 2013, pdf p. 1).

**Pembacaan federal:** uang lebih dekat ke **komoditas tunggal** dibanding angkutan multi-komoditas — satu unit transfer bersifat *fungible*. Namun *penyediaan layanan* ke pulau-pulau benar-benar bersifat multi-komoditas (kesehatan, pendidikan, bahan bakar, air masing-masing dengan asal dan tujuannya sendiri), sehingga model kepulauan memerlukan kedua lapisan `[synthesis]`.

## Komputasi aliran terdistribusi — tautan mendalam ke federalisme

**Trdlička & Hanzálek (Trdlička et al. n.d., pdf p. 1)** (jaringan sensor) menghitung optimum **tanpa simpul pusat**:

> Algoritma menghitung perutean optimal energi dalam jaringan tanpa simpul pusat maupun pengetahuan tentang keseluruhan struktur jaringan. Setiap simpul hanya perlu mengetahui aliran yang harus dikirim atau diterimanya serta biaya dan kapasitas tautan tetangganya. *(terjemahan dari Trdlička et al. n.d., pdf p. 1)*

Tekniknya adalah **dekomposisi dual** (Trdlička et al. n.d., pdf p. 1) — pusat menyiarkan variabel dual (harga bayangan / *shadow prices*) dan setiap simpul mengoptimalkan secara lokal. **Ini adalah analog matematis dari perencanaan federal yang "terdesentralisasi namun terkoordinasi"**: provinsi memegang informasinya sendiri (biaya lokal nyata, preferensi lokal — lihat [[Federation Research/What is Federation]]), pusat menetapkan harga/transfer, dan sistem mencapai optimum yang sama seperti perencana terpusat `[synthesis]`.

## Aliran berbasis penalti — jembatan ke catatan kendala

**Israel & Lund (Israel et al. 1999, pdf p. 1)** menggunakan koefisien biaya untuk mengodekan prioritas hukum di dalam *min-cost flow* (hak air Truckee-Carson):

> Prinsip utama dalam menetapkan penalti satuan untuk operasi berbasis prioritas adalah bahwa penalti satuan senior harus melampaui gabungan penalti satuan junior untuk setiap lintasan ruang-waktu yang layak dan saling bersaing dalam sistem. *(terjemahan dari Israel et al. 1999, pdf p. 1)*

## Posisi aliran dalam vault ini `[synthesis]`

| Kebutuhan | Model | Catatan |
|---|---|---|
| Uang antartingkatan | *min-cost flow* dengan penalti | catatan ini + [[Modeling Federal Constraints & Penalties]] |
| Barang/layanan antarpulau | aliran multi-komoditas | catatan ini |
| Penentuan lokasi fasilitas | *p-median* / *covering* | [[Spatial and Location-Allocation Models]] |
| Kendala keras keadilan | LSCP (model cakupan) `[synthesis]` | [[Spatial and Location-Allocation Models]] |

## Catatan terkait
- [[Algorithmic Bottlenecks and NP]] — kelas kompleksitas di atas
- [[Graph Modeling with NetworkX]] — lapisan graf Python yang belum tersedia di korpus
- [[Modeling Federal Constraints & Penalties]] — penalti sebagai biaya aliran
- [[Federation Research/What is Resources Planning]] — rantai kebijakan yang diformalkan
