---
audit: verified
audit_date: 2026-12-06
---
# What is LP, Why is That Matter

> Source basis: `journals/algorithm/` — MIT 15.053 Tutorial 1 (Spring 2013); Open University M373 *Linear programming – the basic ideas* (2002); Goemans 2015 (MIT 18.310A, `lpnotes310`); AIMMS *Linear Programming Tricks* (Ch. 6, 1993); Vielma 2015 (MILP formulation techniques). See [[Summary of the Algorithmic Approach]].

## Definition

**MIT 15.053 (2013, pdf p. 3)** gives the formal definition and the three components:

> "Formally, we use the term 'linear programming (LP)' to refer to an optimization problem in which the objective function is linear and each constraint is a linear inequality or equality." (MIT 2013, pdf p. 3)

> "Each optimization problem consists of three elements:
> • decision variables: describe our choices that are under our control;
> • objective function: describes a criterion that we wish to minimize (e.g., cost) or maximize (e.g., profit);
> • constraints: describe the limitations that restrict our choices for decision variables." (MIT 2013, pdf p. 3)

Non-negativity is part of the formulation, not an afterthought:

> "In most problems, the decision variables are required to be nonnegative, and this should be explicitly included in the formulation." (MIT 2013, pdf p. 9)

The complete worked LP from the same tutorial:

> "max z = 25x + 30y s.t. 50x + 24y ≤ 2400, 30x + 33y ≤ 2100, x ≥ 0, y ≥ 0." (MIT 2013, pdf p. 10)

## Why LP matters

MIT's two-part answer:

> "LP has attracted most of its attention in optimization during the last six decades for two main reasons:" (MIT 2013, pdf p. 2) — *"Applicability: There are many real-world applications that can be modeled as linear programming"* and *"Solvability: There are theoretically and practically efficient techniques for solving large-scale problems"* (MIT 2013, pdf p. 2).

**AIMMS (1993, pdf p. 4)** adds the practical corollary:

> "Since the fastest and most powerful solution methods are those for linear programming models, it is often advisable to use this format instead of solving a nonlinear or integer programming model where possible." (AIMMS 1993, pdf p. 4)

## Standard vs canonical — a naming trap

The two texts use the same two words for opposite forms. **Open University M373 (pdf p. 16, 39)** defines standard form as `Ax ⩽ b, x ≥ 0` and canonical form as `Ax = b`; **Goemans (2015, pdf p. 5)** defines canonical form as `Ax ≤ b, x ≥ 0` and standard form as `Ax = b`. M373 flags the conflict itself:

M373 itself notes that some texts confusingly refer to standard form as canonical form (Open University M373, pdf p. 16).

Reading either source, check which convention is in force before translating a formulation `[synthesis]`.

## Why formulation quality decides solvability

**Vielma (2015, pdf p. 1)** is the corpus's argument that *how* you write the LP/MIP matters as much as the model class:

> "A wide range of problems can be modeled as Mixed Integer Linear Programming (MIP) problems using standard formulation techniques. However, in some cases the resulting MIP can be either too weak or too large to be effectively solved by state of the art solvers." (Vielma 2015, pdf p. 1)

An archipelagic federation with hundreds of islands, multiple tiers, and a multi-year horizon is an example of such a large-scale instance `[synthesis]`. Connects to [[Algorithmic Bottlenecks and NP]].

## Reformulation tricks — the AIMMS toolkit

**AIMMS (1993)** Ch. 6 catalogs the standard moves that keep a model linear:

- **Free variables**: split `x_j = x⁺_j − x⁻_j`, both non-negative; then `|x_j| = x⁺_j + x⁻_j` (AIMMS 1993, pdf p. 5).
- **Minimax objective**: introduce `z` with `Σ_j c_kj x_j ≤ z ∀k` — an epigraph trick that converts a worst-case fairness objective into linear constraints (AIMMS 1993, pdf p. 7).
- **Fractional objective** (Charnes & Cooper, cited in AIMMS 1993, pdf p. 8): substitute `y_j = t·x_j` — relevant to ratio-based transfer efficiency measures (AIMMS 1993, pdf p. 8–9).
- **Range constraints**: one constraint with both upper and lower bounds `d_i ≤ Σ_j a_ij x_j ≤ e_i` (AIMMS 1993, pdf p. 9).
- **Chance constraints**: `Pr[Σ_j a_j x_j ≤ B] ≥ 1 − α` — called *"a linear probabilistic constraint or a linear chance-constraint"*, where *"α is a specified constant fraction ( ∈ [0, 1]), typically denoting the maximum error that is allowed"* (AIMMS 1993, pdf p. 13).

The chance-constraint move is the one that connects LP to the vault's uncertainty thread — see [[Modeling Federal Constraints & Penalties]] and [[Synthetic Data Generation]] `[synthesis]`.

## LP within this vault

| Note | Role of LP |
|---|---|
| [[Spatial and Location-Allocation Models]] | p-median / MCLP / fixed-charge models are LPs or MILPs |
| [[Network Flow Algorithms]] | min-cost flow is an LP with combinatorial structure |
| [[Resource Allocation with PuLP]] | PuLP + CBC is the corpus's own open LP/MILP stack |
| [[Modeling Federal Constraints & Penalties]] | transfer formula is an LP; penalties are linear terms |
| [[Operations Research vs Machine Learning]] | LP is the OR side of the comparison |
| [[Graph Modeling with NetworkX]] | graph structure feeds the LP's constraint matrix |

LP's specific virtue is **auditability**: the model is a short list of linear identities that a non-specialist can read `[synthesis]`. The simplex method — developed by George B. Dantzig in 1947 (Open University M373, pdf p. 39; Goemans 2015, pdf p. 5) — avoids brute-force vertex enumeration, which is a non-starter: even a small canonical-form problem with 36 variables and 20 equations would require solving `36!/(20!16!) = 7,307,872,110` systems of 20 equations in 20 unknowns (Open University M373, pdf p. 39).

Tractability is why the archipelagic model should stay linear wherever the politics allow it: every nonlinearity adds a cost in solver time and in public legibility (AIMMS 1993, pdf p. 4) `[synthesis]`.

## Related notes
- [[Resource Allocation with PuLP]] — implementation surface
- [[Mixed-Integer Linear Programming]] — LP + integrality
- [[Algorithmic Bottlenecks and NP]] — the large-scale reading
- [[Modeling Federal Constraints & Penalties]] — hard vs soft constraint logic

## Sources
- AIMMS 1993 — *AIMMS Modeling Guide: Linear Programming Tricks* (Ch. 6) — `journals/algorithm/AIMMS3OM_LinearProgrammingTricks.pdf`
- Goemans 2015 — *Linear Programming (18.310A Lecture Notes)* — `journals/algorithm/lpnotes310.pdf`
- MIT 15.053 (2013) — *Linear Programming (Tutorial 1, Spring 2013)* — `journals/algorithm/c1de066ab3ec192e5c1e74d398978e5a_MIT15_053S13_tut01.pdf`
- Open University M373 (2002) — *Linear programming – the basic ideas* — `journals/algorithm/Linear programming – the basic ideas_m373.pdf`
- Vielma 2015 — *Mixed Integer Linear Programming Formulation Techniques* — `journals/algorithm/Mixed-Integer-Linear-Programming-Formulation-Techniques.pdf`

---

# Bahasa Indonesia

# Apa Itu LP, dan Mengapa Itu Penting

## Definisi

**MIT 15.053 (2013, pdf p. 3)** memberikan definisi formal dan tiga komponennya:

> Secara formal, kita menggunakan istilah "pemrograman linear (LP)" untuk merujuk pada persoalan optimasi di mana fungsi tujuannya bersifat linear dan setiap kendalanya merupakan pertidaksamaan atau persamaan linear. *(terjemahan dari MIT 2013, pdf p. 3)*

> Setiap persoalan optimasi terdiri atas tiga unsur:
> • variabel keputusan: menggambarkan pilihan-pilihan yang berada di bawah kendali kita;
> • fungsi tujuan: menggambarkan kriteria yang ingin kita minimalkan (misalnya biaya) atau maksimalkan (misalnya laba);
> • kendala: menggambarkan batasan-batasan yang mempersempit pilihan kita atas variabel keputusan. *(terjemahan dari MIT 2013, pdf p. 3)*

Syarat non-negativitas merupakan bagian dari formulasi, bukan tambahan belakangan:

> Dalam sebagian besar persoalan, variabel keputusan disyaratkan bernilai non-negatif, dan hal ini harus dicantumkan secara eksplisit dalam formulasi. *(terjemahan dari MIT 2013, pdf p. 9)*

Contoh LP lengkap dari tutorial yang sama:

> `max z = 25x + 30y s.t. 50x + 24y ≤ 2400, 30x + 33y ≤ 2100, x ≥ 0, y ≥ 0.` (MIT 2013, pdf p. 10)

## Mengapa LP penting

Jawaban dua bagian dari MIT:

> LP menarik sebagian besar perhatian dalam optimasi selama enam dekade terakhir karena dua alasan utama: *(terjemahan dari MIT 2013, pdf p. 2)* — *"Keterterapan: terdapat banyak aplikasi dunia nyata yang dapat dimodelkan sebagai pemrograman linear"* dan *"Keterpecahan: terdapat teknik-teknik yang efisien secara teoretis maupun praktis untuk menyelesaikan persoalan berskala besar"* *(terjemahan dari MIT 2013, pdf p. 2)*.

**AIMMS (1993, pdf p. 4)** menambahkan konsekuensi praktisnya:

> Karena metode penyelesaian tercepat dan terkuat adalah metode untuk model pemrograman linear, sering kali disarankan untuk menggunakan format ini alih-alih menyelesaikan model pemrograman nonlinear atau integer apabila memungkinkan. *(terjemahan dari AIMMS 1993, pdf p. 4)*

## Bentuk standar vs kanonik — jebakan penamaan

Dua teks dalam korpus memakai dua istilah yang sama untuk bentuk yang berlawanan. **Open University M373 (pdf p. 16, 39)** mendefinisikan bentuk standar (*standard form*) sebagai `Ax ⩽ b, x ≥ 0` dan bentuk kanonik sebagai `Ax = b`; sebaliknya, **Goemans (2015, pdf p. 5)** mendefinisikan bentuk kanonik sebagai `Ax ≤ b, x ≥ 0` dan bentuk standar sebagai `Ax = b`. M373 sendiri menandai kebingungan ini:

> Agak membingungkan, bentuk standar disebut sebagai bentuk kanonik dalam beberapa buku teks (lihat Subbagian 1.3). *(terjemahan dari Open University M373, pdf p. 16)*

Saat membaca salah satu sumber, periksa konvensi mana yang berlaku sebelum menerjemahkan formulasi `[synthesis]`.

## Mengapa kualitas formulasi menentukan keterpecahan

**Vielma (2015, pdf p. 1)** menjadi argumen utama dalam korpus bahwa *cara* menuliskan LP/MIP sama pentingnya dengan kelas modelnya:

> Beragam persoalan dapat dimodelkan sebagai persoalan Mixed Integer Linear Programming (MIP) menggunakan teknik formulasi standar. Namun, dalam beberapa kasus MIP yang dihasilkan dapat terlalu lemah atau terlalu besar untuk diselesaikan secara efektif oleh solver mutakhir. *(terjemahan dari Vielma 2015, pdf p. 1)*

Federasi kepulauan dengan ratusan pulau, beberapa tingkatan pemerintahan, dan horison multi-tahun adalah contoh instans berskala besar tersebut `[synthesis]`. Terhubung dengan [[Algorithmic Bottlenecks and NP]].

## Trik reformulasi — perangkat AIMMS

**AIMMS (1993)** Bab 6 merangkum langkah-langkah standar agar model tetap linear:

- **Variabel bebas (*free variables*)**: pecah `x_j = x⁺_j − x⁻_j`, keduanya non-negatif; maka `|x_j| = x⁺_j + x⁻_j` (AIMMS 1993, pdf p. 5).
- **Fungsi tujuan minimax**: perkenalkan `z` dengan `Σ_j c_kj x_j ≤ z ∀k` — trik epigraf yang mengubah tujuan keadilan kasus terburuk menjadi kendala linear (AIMMS 1993, pdf p. 7).
- **Fungsi tujuan fraksional** (Charnes & Cooper, dikutip dalam AIMMS 1993, pdf p. 8): substitusi `y_j = t·x_j` — relevan untuk ukuran efisiensi transfer berbasis rasio (AIMMS 1993, pdf p. 8–9).
- **Kendala rentang (*range constraints*)**: satu kendala dengan batas atas dan bawah sekaligus `d_i ≤ Σ_j a_ij x_j ≤ e_i` (AIMMS 1993, pdf p. 9).
- **Kendala peluang (*chance constraints*)**: `Pr[Σ_j a_j x_j ≤ B] ≥ 1 − α` — disebut *"kendala probabilistik linear atau chance-constraint linear"*, dengan *"α adalah pecahan konstan tertentu ( ∈ [0, 1]), yang umumnya menyatakan galat maksimum yang diizinkan"* *(terjemahan dari AIMMS 1993, pdf p. 13)*.

Langkah *chance-constraint* inilah yang menghubungkan LP dengan benang merah ketidakpastian di vault — lihat [[Modeling Federal Constraints & Penalties]] dan [[Synthetic Data Generation]] `[synthesis]`.

## LP di dalam vault ini

| Catatan | Peran LP |
|---|---|
| [[Spatial and Location-Allocation Models]] | model p-median / MCLP / fixed-charge adalah LP atau MILP |
| [[Network Flow Algorithms]] | *min-cost flow* adalah LP dengan struktur kombinatorial |
| [[Resource Allocation with PuLP]] | PuLP + CBC adalah tumpukan LP/MILP terbuka dalam korpus |
| [[Modeling Federal Constraints & Penalties]] | rumus transfer adalah LP; penalti adalah suku linear |
| [[Operations Research vs Machine Learning]] | LP berada di sisi OR dalam perbandingan |
| [[Graph Modeling with NetworkX]] | struktur graf memasok matriks kendala LP |

Keunggulan spesifik LP adalah **keterauditan**: model berupa daftar singkat identitas linear yang dapat dibaca oleh non-spesialis `[synthesis]`. Metode simpleks — yang dikembangkan George B. Dantzig pada 1947 (Open University M373, pdf p. 39; Goemans 2015, pdf p. 5) — menghindari enumerasi seluruh titik sudut (*vertex*) secara naif, yang mustahil dilakukan: bahkan persoalan kecil dalam bentuk kanonik dengan 36 variabel dan 20 persamaan akan memerlukan penyelesaian `36!/(20!16!) = 7.307.872.110` sistem dari 20 persamaan dengan 20 variabel tak diketahui (Open University M373, pdf p. 39).

Keterpecahan (*tractability*) inilah alasan model kepulauan sebaiknya dipertahankan linear sejauh dinamika politik mengizinkannya: setiap nonlinearitas menambah biaya waktu komputasi solver dan mengurangi keterbacaan publik `[synthesis]`.

## Catatan terkait
- [[Resource Allocation with PuLP]] — permukaan implementasi
- [[Mixed-Integer Linear Programming]] — LP + integralitas
- [[Algorithmic Bottlenecks and NP]] — pembacaan skala besar
- [[Modeling Federal Constraints & Penalties]] — logika kendala keras vs lunak
