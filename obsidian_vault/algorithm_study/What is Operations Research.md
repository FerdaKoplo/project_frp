---
audit: verified
audit_date: 2026-12-06
---
# What is Operations Research

> Source basis: Goemans 2015 (MIT 18.310A); MIT 15.053 tutorial (2013); Swanson & Woolsey (INFORMS Education Series); Goldberg, Tardos & Tarjan 1990; Steiguer et al. 2003 (USDA NE-307); Open University M373 (2002). See [[Summary of the Algorithmic Approach]].

**Operations research (OR)** is the discipline that formalizes decisions as mathematical models — an objective to maximize or minimize, a set of constraints that limit the choices — and then solves them with algorithms, serving as a mathematical backbone for planning in management, engineering, and public resource allocation (MIT 2013, pdf p. 2–3; Goemans 2015, pdf p. 1; Steiguer et al. 2003, pdf p. 2) `[synthesis]`.

## Origins: from war to planning

The discipline's roots are military. **Steiguer et al. (2003, pdf p. 2)**, annotating multi-criteria decision models (MCDM) in natural resources, locate the wartime origin:

> "First developed during World War II by the U.S. military for strategic decisionmaking, MCDM have since been applied to such diverse fields as energy and financial planning, manufacturing, real estate investment, reservoir control, solid waste management, and water distribution." (Steiguer et al. 2003, pdf p. 2)

The same period produced the core solver: **"In 1947, George B. Dantzig developed a technique to solve linear programs.This technique is referred to as the simplex method"** (Goemans 2015, pdf p. 5).

## The three element structure of any OR problem

Every OR model, regardless of domain, has the same three parts. **MIT 15.053 (2013, pdf p. 3)** states the canonical version:

> "Each optimization problem consists of three elements: decision variables: describe our choices that are under our control; objective function: describes a criterion that we wish to minimize (e.g., cost) or maximize (e.g., profit); constraints: describe the limitations that restrict our choices for decision variables." (MIT 2013, pdf p. 3)

This three-part structure is the bridge between the political science in [[What is Resources Planning]] and the mathematics in this vault: **expenditure assignment and revenue assignment are constraints; equalization and service capacity are objectives; transfer instruments are decision variables** `[synthesis]`.

## What counts as a "real" OR problem

The MIT tutorial gives the two-part test that separated OR from the rest of applied mathematics — applicability and solvability:

> "Linear programming (LP) is a central topic in optimization." ... "LP has attracted most of its attention in optimization during the last six decades for two main reasons:" (MIT 2013, pdf p. 2) — *"Applicability: There are many real-world applications that can be modeled as linear programming"* and *"Solvability: There are theoretically and practically efficient techniques for solving large-scale problems"* (MIT 2013, pdf p. 2).

A problem is an OR problem when it can be **modeled** (objective + constraints written down) **and solved** (an algorithm terminates in practical time) (MIT 2013, pdf p. 2) `[synthesis]`. The second condition is not guaranteed; see [[Algorithmic Bottlenecks and NP]].

## Where the corpus's OR lives

**Goemans (2015, pdf p. 1)** states LP's double role — practical solver and theoretical tool:

> "Linear Programming deals with the problem of optimizing a linear objective function subject to linear equality and inequality constraints on the decision variables. Linear programming has many practical applications (in transportation, production planning). It is also the building block for combinatorial optimization. One aspect of linear programming which is often forgotten is the fact that it is also a useful proof technique." (Goemans 2015, pdf p. 1)

**Goldberg, Tardos & Tarjan (Goldberg et al. 1990, pdf p. 1)** locate network flows at OR's center:

> "Network flow problems are central problems in operations research, computer science, and engineering and they arise in many real world applications." (Goldberg et al. 1990, pdf p. 1)

**Swanson & Woolsey (Swanson et al. n.d., pdf p. 1)** (INFORMS Education Series) capture the educational posture of the corpus — OR as a skill to be transmitted, with special structure exploited for speed:

> "Network flow algorithms have been developed to handle a special class of linear programming problems. These problems may each be described by a network whose links carry flow. Network algorithms take advantage of this special structure to produce an optimal solution much more quickly, with less storage required, and with virtually no round off error in comparison with general linear programming codes." (Swanson et al. n.d., pdf p. 1)

## OR is about *doing less and gaining more*

The MIT tutorial's framing is the discipline's own self-description:

> "Optimization is an important and fascinating area of management science and operations research. It helps to do less work, but gain more." (MIT 2013, pdf p. 2)

That is the exact claim this vault tests against archipelagic federal resource planning: the equalization formula in [[Translating Political Constraints to Algorithmic Rules]] is an OR model of a political problem, and the corpus's OR half supplies the modeling discipline the political half needs `[synthesis]`.

## Sub-fields covered in this vault

| Sub-field               | Note                                                                                   | Corpus strength                                       |
| ----------------------- | -------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Linear programming      | [[What is LP, Why is That Matter]] and [[Mixed-Integer Linear Programming\|LP basics]] | STRONG (Goemans, Open University M373, MIT 15.053)    |
| Network flows           | [[Network Flow Algorithms]], [[Spatial and Location-Allocation Models]]                | STRONG (Goldberg, Tardos, Tarjan, CME 305, Ishimatsu) |
| Integer & combinatorial | [[Mixed-Integer Linear Programming]], [[Algorithmic Bottlenecks and NP]]               | STRONG (Vielma 2015, Floudas & Lin 2005)              |
| Heuristics              | [[Heuristics and Genetic Algorithms]]                                                  | STRONG (Gonçalves et al., Khasnabis & Mathew)         |
| Location science        | [[Spatial and Location-Allocation Models]]                                             | STRONG (p-median/spopt, day-care, forestry MCDM)      |
| OR + ML                 | [[Operations Research vs Machine Learning]]                                            | WEAK–MODERATE                                         |

## Related notes
- [[Mixed-Integer Linear Programming]] : the workhorse model class
- [[Summary of the Algorithmic Approach]] : how this vault's OR maps onto the federal problem
- [[What is Resources Planning]] : the policy chain that the models formalize

## Sources
- Goemans 2015 — *Linear Programming (18.310A Lecture Notes)* — `journals/algorithm/lpnotes310.pdf`
- Goldberg, Tardos & Tarjan 1990 — *Network Flow Algorithms* — `journals/algorithm/Network.Flow.Algorithms.pdf`
- MIT 15.053 (2013) — *Linear Programming (Tutorial 1, Spring 2013)* — `journals/algorithm/c1de066ab3ec192e5c1e74d398978e5a_MIT15_053S13_tut01.pdf`
- Open University M373 (2002) — *Linear programming – the basic ideas* — `journals/algorithm/Linear programming – the basic ideas_m373.pdf`
- Steiguer et al. 2003 — *Multi-Criteria Decision Models for Forestry and Natural Resources Management: An Annotated Bibliography* — `journals/algorithm/5437.pdf`
- Swanson & Woolsey n.d. — *The Out-of-Kilter Algorithm* — `journals/algorithm/1216978.1216980.pdf`

---

# Bahasa Indonesia

# Apa Itu Riset Operasi

**Riset operasi (Operations Research / OR)** adalah disiplin yang memformalkan pengambilan keputusan ke dalam model matematis — sebuah fungsi tujuan yang hendak dimaksimalkan atau diminimalkan serta sekumpulan kendala yang membatasi pilihan — lalu menyelesaikannya dengan algoritma, sehingga menjadi tulang punggung matematis bagi perencanaan di bidang manajemen, rekayasa, dan alokasi sumber daya publik (MIT 2013, pdf p. 2–3; Goemans 2015, pdf p. 1; Steiguer et al. 2003, pdf p. 2) `[synthesis]`.

## Asal-usul: dari perang ke perencanaan

Akar disiplin ini bersifat militer. **Steiguer et al. (2003, pdf p. 2)**, dalam bibliografi beranotasi mengenai model keputusan multi-kriteria (MCDM) di bidang sumber daya alam, mencatat asal-usul masa perangnya:

> Pertama kali dikembangkan pada Perang Dunia II oleh militer Amerika Serikat untuk pengambilan keputusan strategis, MCDM sejak itu telah diterapkan di berbagai bidang seperti perencanaan energi dan keuangan, manufaktur, investasi real estat, pengendalian waduk, pengelolaan limbah padat, serta distribusi air. *(terjemahan dari Steiguer et al. 2003, pdf p. 2)*

Periode yang sama melahirkan algoritma penyelesaian intinya: pada tahun 1947, George B. Dantzig mengembangkan teknik untuk menyelesaikan program linear yang dikenal sebagai metode simpleks (Goemans 2015, pdf p. 5).

## Struktur tiga unsur dalam setiap persoalan OR

Setiap model OR, apa pun domainnya, memiliki tiga bagian yang sama. **MIT 15.053 (2013, pdf p. 3)** merumuskan versi kanoniknya:

> Setiap persoalan optimasi terdiri atas tiga unsur: variabel keputusan yang menggambarkan pilihan-pilihan di bawah kendali kita; fungsi tujuan yang menggambarkan kriteria yang ingin kita minimalkan (misalnya biaya) atau maksimalkan (misalnya laba); serta kendala yang menggambarkan batasan-batasan yang mempersempit pilihan atas variabel keputusan kita. *(terjemahan dari MIT 2013, pdf p. 3)*

Struktur tiga bagian ini menjadi jembatan antara ilmu politik dalam [[What is Resources Planning]] dan matematika dalam vault ini: **pembagian urusan belanja dan pendapatan adalah kendala; pemerataan dan kapasitas layanan adalah fungsi tujuan; instrumen transfer adalah variabel keputusan** `[synthesis]`.

## Apa yang dihitung sebagai persoalan OR yang "nyata"

Tutorial MIT memberikan uji dua bagian yang memisahkan OR dari matematika terapan lainnya — keterterapan (*applicability*) dan keterpecahan (*solvability*):

> Pemrograman linear (LP) merupakan topik sentral dalam optimasi. ... LP menarik sebagian besar perhatian dalam optimasi selama enam dekade terakhir karena dua alasan utama: Keterterapan: terdapat banyak aplikasi dunia nyata yang dapat dimodelkan sebagai pemrograman linear; Keterpecahan: terdapat teknik-teknik yang efisien secara teoretis maupun praktis untuk menyelesaikan persoalan berskala besar. *(terjemahan dari MIT 2013, pdf p. 2)*

Suatu persoalan tergolong persoalan OR apabila dapat **dimodelkan** (fungsi tujuan + kendala dirumuskan) **dan diselesaikan** (algoritma berhenti dalam waktu yang praktis) (MIT 2013, pdf p. 2) `[synthesis]`. Syarat kedua tidak selalu terjamin; lihat [[Algorithmic Bottlenecks and NP]].

## Di mana OR berada dalam korpus ini

**Goemans (2015, pdf p. 1)** menyatakan peran ganda LP — sebagai pemecah masalah praktis sekaligus alat pembuktian teoretis:

> Pemrograman Linear membahas persoalan mengoptimalkan fungsi tujuan linear dengan tunduk pada kendala persamaan dan pertidaksamaan linear atas variabel keputusan. Pemrograman linear memiliki banyak aplikasi praktis (dalam transportasi, perencanaan produksi). Ia juga menjadi blok bangunan bagi optimasi kombinatorial. Satu aspek pemrograman linear yang sering dilupakan adalah bahwa ia juga merupakan teknik pembuktian yang berguna. *(terjemahan dari Goemans 2015, pdf p. 1)*

**Goldberg, Tardos & Tarjan (Goldberg et al. 1990, pdf p. 1)** menempatkan aliran jaringan (*network flows*) di pusat OR:

> Persoalan aliran jaringan merupakan persoalan sentral dalam riset operasi, ilmu komputer, dan rekayasa, serta muncul dalam banyak aplikasi dunia nyata. *(terjemahan dari Goldberg et al. 1990, pdf p. 1)*

**Swanson & Woolsey (Swanson et al. n.d., pdf p. 1)** (Seri Pendidikan INFORMS) menangkap orientasi praktis korpus ini — memanfaatkan struktur khusus demi kecepatan:

> Algoritma aliran jaringan dikembangkan untuk menangani kelas khusus dari persoalan pemrograman linear. Persoalan-persoalan ini masing-masing dapat digambarkan oleh sebuah jaringan yang tautannya membawa aliran. Algoritma jaringan memanfaatkan struktur khusus tersebut untuk menghasilkan solusi optimal jauh lebih cepat, dengan kebutuhan penyimpanan lebih sedikit, dan hampir tanpa galat pembulatan dibandingkan kode pemrograman linear umum. *(terjemahan dari Swanson et al. n.d., pdf p. 1)*

## OR adalah tentang *bekerja lebih sedikit dan memperoleh lebih banyak*

Rumusan tutorial MIT mencerminkan deskripsi diri disiplin ini:

> Optimasi adalah bidang yang penting dan menarik dalam ilmu manajemen dan riset operasi. Ia membantu kita bekerja lebih sedikit, tetapi memperoleh lebih banyak. *(terjemahan dari MIT 2013, pdf p. 2)*

Itulah klaim yang diuji oleh vault ini terhadap perencanaan sumber daya negara federal kepulauan: rumus pemerataan dalam [[Translating Political Constraints to Algorithmic Rules]] adalah model OR atas suatu persoalan politik, dan separuh OR dalam korpus ini memasok disiplin pemodelan yang dibutuhkan separuh ilmu politiknya `[synthesis]`.

## Sub-bidang yang dibahas dalam vault ini

| Sub-bidang              | Catatan                                                                                | Kekuatan korpus                                       |
| ----------------------- | -------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Pemrograman linear      | [[What is LP, Why is That Matter]] dan [[Mixed-Integer Linear Programming\|dasar LP]] | KUAT (Goemans, Open University M373, MIT 15.053)      |
| Aliran jaringan         | [[Network Flow Algorithms]], [[Spatial and Location-Allocation Models]]                | KUAT (Goldberg, Tardos, Tarjan, CME 305, Ishimatsu)   |
| Integer & kombinatorial | [[Mixed-Integer Linear Programming]], [[Algorithmic Bottlenecks and NP]]               | KUAT (Vielma 2015, Floudas & Lin 2005)                |
| Heuristika              | [[Heuristics and Genetic Algorithms]]                                                  | KUAT (Gonçalves et al., Khasnabis & Mathew)           |
| Ilmu lokasi             | [[Spatial and Location-Allocation Models]]                                             | KUAT (p-median/spopt, day-care, kehutanan MCDM)       |
| OR + ML                 | [[Operations Research vs Machine Learning]]                                            | LEMAH–SEDANG                                          |

## Catatan terkait
- [[Mixed-Integer Linear Programming]] : kelas model andalan
- [[Summary of the Algorithmic Approach]] : bagaimana OR dalam vault ini memetakan persoalan federal
- [[What is Resources Planning]] : rantai kebijakan yang diformalkan oleh model-model ini
