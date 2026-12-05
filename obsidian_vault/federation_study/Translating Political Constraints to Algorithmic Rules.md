---
audit: verified
audit_date: 2026-12-06
---
# Translating Political Constraints to Algorithmic Rules

> Source basis: Haque et al. 2026; Simandjuntak 2018; Al-Samarrai et al. 2021; Hutchinson et al. 2004; Simonov n.d.; OECD 2013; Allain-Dupré 2020; Karapin 2020; Chaitkin 2022; Said et al. 2020; Rijoly et al. 2026; Arends 2020. See [[corpus_profile]].

The operational task is to translate the political constraints documented across this vault into transfer rules that a government can run, because formula design is where political economy either gets encoded or undermines implementation (Haque et al. 2026, pdf p. 73) `[synthesis]`.

## The core insight: formulas are frozen politics

Every transfer formula encodes a political settlement in numbers (Haque et al. 2026, pdf p. 73; Simandjuntak 2018, pdf p. 1) `[synthesis]`.

- **Indonesia DAU** weights (land area, population, and waters) shape which provinces win or lose (Simandjuntak 2018, pdf p. 1, 7, 12).
- **Sudan FFAMC** criteria reward own-revenue generation and budget surpluses, encoding a bias toward stronger states (Al-Samarrai et al. 2021, pdf p. 104).
- **Philippines IRA** (50% population, 25% land area, 25% category) favors simplicity over cost-of-provision differences across jurisdictions (Hutchinson et al. 2004, pdf p. 30).
- **Pakistan NFC** formula lacks "meaningful incentives for provincial revenue effort or service delivery performance" (Haque et al. 2026, pdf p. 10).

**Haque et al. (2026, pdf p. 73)** state the underlying political-economy constraint:

> "higher levels of government have strong reasons to retain control over fiscal resources... control over money enables the mobilization and maintenance of political support... predictability, strict rule-based allocation, and strong oversight can reduce discretion, contradicting political imperatives." (Haque et al. 2026, pdf p. 73)

## The template: Pakistan Box 11 as canonical algorithm

**Haque et al. (2026, pdf p. 78)** (Box 11) provide a concrete translation of anti-capture politics into a replicable algorithm:

> "The design of a fiscal equalization program for Pakistan must be simple, objective, transparent, easy to understand, and based on publicly available data verified by federal and provincial authorities. Any official or private citizen must be able to easily duplicate calculations done by the NFC Secretariat." (Haque et al. 2026, pdf p. 78)

Its proposed two-component structure separates fiscal capacity equalization (ability to raise revenue) from fiscal need equalization (cost of delivering services) (Haque et al. 2026, pdf p. 78). Complexity functions as a failure mode rather than sophistication when it enables opacity and capture, as in [[Systemic Risks & Failure Modes in Developing Federations]] (Al-Samarrai et al. 2021, pdf p. 104; Haque et al. 2026, pdf p. 78) `[synthesis]`.

## The architecture: differentiation without fragmentation

**Simonov (n.d., pdf p. 5)** (an SSRN working paper) proposes a design principle for heterogeneous regions:

> "The proposed three-level architecture combines a common federal accountability core, profile-specific modules, and project-level adaptive coordination. Its central principle is that policy unity should rest on common rules of justification, measurement, and review, whereas instruments and additional indicators should reflect the diagnosed regional problem. Under these conditions, differentiation is not a concession to fragmentation. It is a mechanism for substantive equality, institutional learning, and politically accountable federal governance." (Simonov n.d., pdf p. 5)

This common-core / regional-modules split aligns with an archipelagic federation's needs: one national accountability rulebook paired with archipelagic modules for cost of provision, connectivity, and dispersion (Simonov n.d., pdf p. 5; Rijoly et al. 2026, pdf p. 2) `[synthesis]`. As **Simonov (n.d., pdf p. 1)** notes:

> "A formally uniform policy instrument may create dissimilar incentives and may distribute benefits and costs among different constituencies. Regional heterogeneity is therefore not merely an external condition to be corrected after a policy is designed; it is part of the policy problem itself." (Simonov n.d., pdf p. 1)

## Mapping political constraints to algorithmic rules

| Political constraint | Algorithmic translation |
|---|---|
| Elite capture of complex formulas (Al-Samarrai et al. 2021, pdf p. 104) | Simplicity + full citizen replicability (Haque et al. 2026, pdf p. 78) |
| Mainland bias via population/land weights (Simandjuntak 2018, pdf p. 1, 7) | Cost-of-provision index with connectivity, dispersion, and climate exposure (Rijoly et al. 2026, pdf p. 2) |
| Transfer dependence crowding out local effort (Anisyah et al. 2026, pdf p. 4; Haque et al. 2026, pdf p. 10) | Own-revenue effort term and balanced transfer share (Haque et al. 2026, pdf p. 10, 78) |
| Fixed-pool zero-sum resistance (Simandjuntak 2018, pdf p. 12; Said et al. 2020, pdf p. 1) | Pool linked to national revenue growth; phased weight transitions `[synthesis]` |
| Veto players and political reversals (Karapin 2020, pdf p. 29) | Constitutional entrenchment + verifiable intergovernmental contracts (OECD 2013, pdf p. 89, 91) |
| Tax-base fragmentation (Haque et al. 2026, pdf p. 9; Chaitkin 2022, pdf p. 7) | Harmonized tax-base definitions and intergovernmental coordination (Haque et al. 2026, pdf p. 9) |
| Volatility pushed down the chain (Haque et al. 2026, pdf p. 69, 72) | Multi-year transfer ceilings published in advance; formula-based releases (Haque et al. 2026, pdf p. 69) |

## OECD conditionality and coordination rules

**OECD (2013, pdf p. 91)** on how rules bind across tiers:

> "Conditionalities should be evidence-based, observable, allowing for process and ex post verification. Any enforcement mechanisms must be credible, taking due account of the political and institutional realities of the situation." (OECD 2013, pdf p. 91)

> "To overcome fragmented structures and to clarify the assignment of responsibilities across levels of governments, contracts need to be not only credible, but verifiable commitments." (OECD 2013, pdf p. 91)

**Allain-Dupré (2020, pdf p. 5)** on managing coordination costs: "clarity in the assignment and objectives, trust, the establishment of adequate incentives, contractual arrangements, arbitration mechanisms, can help limit the costs and maximise the benefits of coordination." (Allain-Dupré 2020, pdf p. 5)

## Proposed synthesis algorithm

Combining the principles from **Haque et al. (2026, pdf p. 78)** (capacity + need + replicability), **Simonov (n.d., pdf p. 5)** (common core + regional modules), **Rijoly et al. (2026, pdf p. 2)** (connectivity and climate exposure), and **OECD (2013, pdf p. 91)** (verifiable commitments), this vault constructs the following schematic rule `[synthesis]`:

```
T_i = α · Need(i) + (1-α) · CapacityGap(i) − Effort(i)

  Need(i)      = f(population, dispersion_index, connectivity_cost, climate_exposure)
  CapacityGap  = standard_fiscal_capacity − own_revenue_capacity(i)
  Effort(i)    = own_revenue collection rate (rewards local effort)
  α            = legislated weight, entrenched constitutionally
  Pool         = fixed share of national revenue growth (not fixed nominal pool)
```
*(Author-constructed schematic synthesis, not a formula taken directly from a single corpus source)* `[synthesis]`

Design rules: all inputs publicly verifiable and replicable by citizens (Haque et al. 2026, pdf p. 78); asymmetric archipelagic modules applied only where diagnosed regional conditions warrant them (Simonov n.d., pdf p. 5) `[synthesis]`.

## Caveats

- **Preprint reliance:** **Simonov (n.d.)** is an SSRN working paper/preprint, so its three-level architecture is treated here as a conceptual design framework rather than peer-reviewed empirical evidence.
- **Governance risk of extra transfers:** **Simandjuntak (2018, pdf p. 11–12)** warns that increasing archipelagic DAU weights without governance reform raises concerns about how local governments manage additional funds, citing unfavorable local-politics experiences in Aceh and Papua.
- **Asymmetry and recentralization risks:** **Allain-Dupré (2020, pdf p. 4)** notes that asymmetric arrangements can reduce transparency and accountability, and **Arends (2020, pdf p. 4)** notes that recentralization remains a viable option if decentralized service delivery fails.

## Relation to this vault

This note is the synthesis point applying [[Mechanisms of Federal Resource Distribution]] under the conditions of [[How Federation Resources Planning Affected Archipelagos Nation]], respecting [[Tradeoff With The Federation Resources Planning]] and guarding against [[Systemic Risks & Failure Modes in Developing Federations]] to support [[Chance of Economic Development With Federation Resources Planning]] `[synthesis]`.

## Sources
- Al-Samarrai et al. 2021 — *Sudan Public Expenditure Review* — `journals/federation/Main-Report.pdf`
- Allain-Dupré 2020 — *The Multi-Level Governance Imperative* — `journals/federation/allain-dupre_2020_the-MLG-imperative-final.pdf`
- Anisyah et al. 2026 — *Fiscal Independence and Transfer Dependency: Empirical Evidence from Archipelagic Provinces in Indonesia* — `journals/federation/3377-Article Text-11994-1-10-20260813.pdf`
- Arends 2020 — *The Dangers of Fiscal Decentralization and Public Service Delivery: a Review of Arguments* — `journals/federation/s11615-020-00233-7.pdf`
- Chaitkin 2022 — *Public Financial Management for Health in Decentralized Contexts: Nigeria Case Study* — `journals/federation/Nigeria-Case-Study-April-2022.pdf`
- Haque et al. 2026 — *Strengthening Fiscal Federalism in Pakistan* — `journals/federation/P507205-d279e611-c636-411a-949c-875c1a4c8c30.pdf`
- Hutchinson et al. 2004 — *Monitoring and Evaluation of Decentralization Reforms in Developing Country Health Sectors* — `journals/federation/document.pdf`
- Karapin 2020 — *Federalism as a Double-Edged Sword: The Slow Energy Transition in the United States* — `journals/federation/Federalism as a Double-Edged Sword_  The Slow Energy Transition i.pdf`
- OECD 2013 — *Investing Together: Working Effectively Across Levels of Government* — `journals/federation/9789264197022-en.pdf`
- Rijoly et al. 2026 — *When connectivity fails: climate exposure, delivered prices and poverty risk in island regions* — `journals/federation/When connectivity fails  climate exposure  delivered prices and poverty risk in island regions.pdf`
- Said et al. 2020 — *Archipelagic Fiscal Transfers and Local Government Budgets* — `journals/federation/aabfj-1066-said.pdf`
- Simandjuntak 2018 — *A Special Law for Archipelagic Provinces: Is it Necessary for Kepri?* — `journals/federation/ISEAS_Perspective_2018_10@50.pdf`
- Simonov n.d. — *Three-Level Accountability Architecture for Heterogeneous Federations* — `journals/federation/ssrn-7301659.pdf`

---

# Bahasa Indonesia

# Menerjemahkan Kendala Politik Menjadi Aturan Algoritmik

Tugas operasionalnya adalah menerjemahkan kendala politik yang terdokumentasi di seluruh *vault* ini menjadi aturan transfer yang benar-benar dapat dijalankan pemerintah, karena desain formula adalah titik di mana ekonomi politik dikodekan atau justru merusak implementasi (Haque et al. 2026, pdf p. 73) `[synthesis]`.

## Wawasan inti: formula adalah politik yang dibekukan

Setiap formula transfer mengodekan kesepakatan politik dalam bentuk angka (Haque et al. 2026, pdf p. 73; Simandjuntak 2018, pdf p. 1) `[synthesis]`.

- **DAU Indonesia:** bobot luas daratan, populasi, dan wilayah perairan menentukan provinsi mana yang diuntungkan atau dirugikan (Simandjuntak 2018, pdf p. 1, 7, 12).
- **FFAMC Sudan:** kriteria yang mengganjar perolehan pendapatan asli dan surplus anggaran mengodekan bias yang menguntungkan negara bagian yang kuat (Al-Samarrai et al. 2021, pdf p. 104).
- **IRA Filipina:** pembagian 50% populasi, 25% luas daratan, dan 25% kategori mengutamakan kesederhanaan di atas perbedaan biaya penyediaan layanan antaryurisdiksi (Hutchinson et al. 2004, pdf p. 30).
- **NFC Pakistan:** formulanya tidak memiliki insentif bermakna bagi upaya pendapatan provinsi maupun kinerja layanan publik (Haque et al. 2026, pdf p. 10).

**Haque et al. (2026, pdf p. 73)** merumuskan kendala ekonomi politik yang mendasarinya:

> Tingkat pemerintahan yang lebih tinggi memiliki alasan kuat untuk mempertahankan kendali atas sumber daya fiskal... kendali atas uang memungkinkan mobilisasi dan pemeliharaan dukungan politik... prediktabilitas, alokasi berbasis aturan yang ketat, dan pengawasan yang kuat dapat mengurangi diskresi, sehingga bertentangan dengan imperatif politik. *(terjemahan dari Haque et al. 2026, pdf p. 73)*

## Templat: Kotak 11 Pakistan sebagai algoritma kanonik

**Haque et al. (2026, pdf p. 78)** (Kotak 11) memberikan terjemahan konkret dari politik anti-pembajakan ke dalam algoritma yang dapat direplikasi:

> Desain program pemerataan fiskal untuk Pakistan harus sederhana, objektif, transparan, mudah dipahami, dan berbasis pada data yang tersedia untuk publik serta diverifikasi oleh otoritas federal dan provinsi. Setiap pejabat maupun warga negara harus dapat dengan mudah menduplikasi perhitungan yang dilakukan oleh Sekretariat NFC. *(terjemahan dari Haque et al. 2026, pdf p. 78)*

Struktur dua komponennya memisahkan pemerataan kapasitas fiskal (kemampuan menghimpun pendapatan) dari pemerataan kebutuhan fiskal (biaya penyediaan layanan) (Haque et al. 2026, pdf p. 78). Kompleksitas berfungsi sebagai mode kegagalan, bukan kecanggihan, ketika memicu ketertutupan dan pembajakan sebagaimana dibahas dalam [[Systemic Risks & Failure Modes in Developing Federations]] (Al-Samarrai et al. 2021, pdf p. 104; Haque et al. 2026, pdf p. 78) `[synthesis]`.

## Arsitektur: diferensiasi tanpa fragmentasi

**Simonov (n.d., pdf p. 5)** (kertas kerja SSRN) mengusulkan prinsip desain untuk wilayah heterogen:

> Arsitektur tiga tingkat yang diusulkan memadukan inti akuntabilitas federal bersama, modul spesifik-profil, dan koordinasi adaptif tingkat proyek. Prinsip utamanya adalah bahwa kesatuan kebijakan harus bertumpu pada aturan bersama mengenai justifikasi, pengukuran, dan peninjauan, sedangkan instrumen dan indikator tambahan harus mencerminkan persoalan regional yang terdiagnosis. Dalam kondisi ini, diferensiasi bukanlah konsesi terhadap fragmentasi, melainkan mekanisme bagi kesetaraan substantif, pembelajaran kelembagaan, dan tata kelola federal yang akuntabel secara politik. *(terjemahan dari Simonov n.d., pdf p. 5)*

Pemisahan inti bersama dan modul regional ini selaras dengan kebutuhan federasi kepulauan: satu buku aturan akuntabilitas nasional yang dipadukan dengan modul kepulauan untuk biaya penyediaan layanan, konektivitas, dan dispersi (Simonov n.d., pdf p. 5; Rijoly et al. 2026, pdf p. 2) `[synthesis]`. Sebagaimana dicatat **Simonov (n.d., pdf p. 1)**:

> Instrumen kebijakan yang secara formal seragam dapat menciptakan insentif yang tidak seragam dan mendistribusikan manfaat serta biaya di antara konstituen yang berbeda. Oleh karena itu, heterogenitas regional bukan sekadar kondisi eksternal yang dikoreksi setelah kebijakan dirancang; ia merupakan bagian dari masalah kebijakan itu sendiri. *(terjemahan dari Simonov n.d., pdf p. 1)*

## Pemetaan kendala politik ke aturan algoritmik

| Kendala politik | Terjemahan algoritmik |
|---|---|
| Pembajakan formula rumit oleh elite (Al-Samarrai et al. 2021, pdf p. 104) | Kesederhanaan + keterulangan penuh oleh warga (Haque et al. 2026, pdf p. 78) |
| Bias daratan utama melalui bobot populasi/luas daratan (Simandjuntak 2018, pdf p. 1, 7) | Indeks biaya layanan mencakup konektivitas, dispersi, dan paparan iklim (Rijoly et al. 2026, pdf p. 2) |
| Ketergantungan transfer mendesak upaya lokal (Anisyah et al. 2026, pdf p. 4; Haque et al. 2026, pdf p. 10) | Komponen upaya pendapatan sendiri dan porsi transfer yang seimbang (Haque et al. 2026, pdf p. 10, 78) |
| Resistensi *zero-sum* pada pagu tetap (Simandjuntak 2018, pdf p. 12; Said et al. 2020, pdf p. 1) | Pagu dana dikaitkan dengan pertumbuhan pendapatan nasional; transisi bobot bertahap `[synthesis]` |
| Aktor veto dan pembalikan kebijakan (Karapin 2020, pdf p. 29) | Penguncian konstitusional + kontrak antarpemerintah yang dapat diverifikasi (OECD 2013, pdf p. 89, 91) |
| Fragmentasi basis pajak (Haque et al. 2026, pdf p. 9; Chaitkin 2022, pdf p. 7) | Definisi basis pajak yang harmonis dan koordinasi antarpemerintah (Haque et al. 2026, pdf p. 9) |
| Volatilitas didorong ke tingkat bawah (Haque et al. 2026, pdf p. 69, 72) | Pagu transfer multi-tahun diumumkan di awal; pencairan berbasis formula (Haque et al. 2026, pdf p. 69) |

## Aturan kondisionalitas dan koordinasi OECD

**OECD (2013, pdf p. 91)** tentang bagaimana aturan mengikat antartingkatan:

> Kondisionalitas harus berbasis bukti, dapat diamati, serta memungkinkan verifikasi proses dan verifikasi *ex post*. Setiap mekanisme penegakan harus kredibel dengan mempertimbangkan realitas politik dan kelembagaan yang ada. *(terjemahan dari OECD 2013, pdf p. 91)*

> Untuk mengatasi struktur yang terfragmentasi dan memperjelas pembagian tanggung jawab antartingkatan pemerintahan, kontrak harus berupa komitmen yang tidak hanya kredibel, tetapi juga dapat diverifikasi. *(terjemahan dari OECD 2013, pdf p. 91)*

**Allain-Dupré (2020, pdf p. 5)** mengenai pengelolaan biaya koordinasi: kejelasan pembagian tugas dan tujuan, kepercayaan, penetapan insentif yang memadai, pengaturan kontraktual, dan mekanisme arbitrase dapat membantu membatasi biaya dan memaksimalkan manfaat koordinasi (Allain-Dupré 2020, pdf p. 5).

## Algoritma sintesis yang diusulkan

Dengan menggabungkan prinsip dari **Haque et al. (2026, pdf p. 78)** (kapasitas + kebutuhan + keterulangan), **Simonov (n.d., pdf p. 5)** (inti bersama + modul regional), **Rijoly et al. (2026, pdf p. 2)** (konektivitas dan paparan iklim), serta **OECD (2013, pdf p. 91)** (komitmen terverifikasi), *vault* ini menyusun aturan skematis berikut `[synthesis]`:

```
T_i = α · Need(i) + (1-α) · CapacityGap(i) − Effort(i)

  Need(i)      = f(population, dispersion_index, connectivity_cost, climate_exposure)
  CapacityGap  = standard_fiscal_capacity − own_revenue_capacity(i)
  Effort(i)    = own_revenue collection rate (rewards local effort)
  α            = legislated weight, entrenched constitutionally
  Pool         = fixed share of national revenue growth (not fixed nominal pool)
```
*(Sintesis skematis yang disusun penulis, bukan formula yang diambil langsung dari satu sumber korpus)* `[synthesis]`

Aturan desain: seluruh input dapat diverifikasi publik dan direplikasi warga (Haque et al. 2026, pdf p. 78); modul kepulauan asimetris hanya diterapkan apabila diagnosis kondisi regional memerlukannya (Simonov n.d., pdf p. 5) `[synthesis]`.

## Catatan kehati-hatian

- **Ketergantungan pada pracetak (*preprint*):** **Simonov (n.d.)** adalah kertas kerja SSRN, sehingga arsitektur tiga tingkatnya diperlakukan sebagai kerangka desain konseptual, bukan bukti empiris yang telah melalui penelaahan sejawat.
- **Risiko tata kelola tambahan transfer:** **Simandjuntak (2018, pdf p. 11–12)** mengingatkan bahwa menaikkan bobot perairan dalam DAU tanpa reformasi tata kelola menimbulkan kekhawatiran atas pengelolaan dana tambahan oleh pemerintah daerah, merujuk pada pengalaman politik lokal di Aceh dan Papua.
- **Risiko asimetri dan resentralisasi:** **Allain-Dupré (2020, pdf p. 4)** mencatat bahwa pengaturan asimetris dapat mengurangi transparansi dan akuntabilitas, sedangkan **Arends (2020, pdf p. 4)** menegaskan bahwa resentralisasi tetap menjadi opsi yang layak jika penyediaan layanan terdesentralisasi gagal.

## Keterkaitan dengan vault ini

Catatan ini merupakan titik sintesis yang menerapkan [[Mechanisms of Federal Resource Distribution]] dalam kondisi [[How Federation Resources Planning Affected Archipelagos Nation]], menghormati [[Tradeoff With The Federation Resources Planning]], serta mengantisipasi [[Systemic Risks & Failure Modes in Developing Federations]] guna mendukung [[Chance of Economic Development With Federation Resources Planning]] `[synthesis]`.
