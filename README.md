# Independent Raw-Data Verification and Methodological Boundary Notes on Selected Conjectures

This repository collects independent, primary-data verification notes, symmetric control summaries, and a selected public accession index for **twelve selected entries** from the public [Claude Conjectures](https://conjectures.claude.com/) catalog (released December 2026).

## Scope and Scientific Stance

- **Selected-entry scope only.** This work evaluates **12 individual entries** (`c/4`, `c/7`, `c/20`, `c/26`, `c/35`, `c/40`, `c/43`, `c/94`, `c/127`, `c/136`, `c/180`, `c/220`) against public primary instrument files, sequencing archives, reference assemblies, and population variant resources. It does **not** score, rank, or extrapolate to the broader catalog.
- **Zero-presupposition verification.** Every entry is decomposed into testable sub-claims evaluated directly on public raw data (Thermo `.raw` spectra, Illumina/ENA read archives, chromosome-level RefSeq/GenBank genomes, multi-species alignments, and gnomAD WGS variants). Across the 12 cases, several striking observations reproduce strongly—and in multiple cases gain independent orthogonal support beyond the published summary—while others expose sharp attribution, identifiability, or candidate-selection boundaries that warrant resolution prior to experimental prioritization.
- **Replay boundaries explicitly distinguished.** Where original candidate lists, scan-to-site mappings, or strain masks were not published, we explicitly distinguish archive-based independent reanalyses on the same public repositories (`c/4`, `c/20`, `c/26`, `c/35`, `c/40`, `c/94`, `c/127`, `c/136`, `c/180`, `c/220`), raw-read remapping behind published assemblies (`c/43`), and an independently constructed comparative panel paired with exact archive junction verification (`c/7`).

---

## Summary of the 12 Verified Cases

### Group A — Primary Signals Independently Confirmed and Strengthened

| Entry | Version | Domain | Key Raw-Data Verification | Key Open Boundary | Case Card |
|---|---|---|---|---|---|
| **`c/35`** | `v3` (*Being tested*) | Sponge–cnidarian histidine biosynthesis | Independent 3-genome chromosome-level RefSeq ALG synteny (`GCF_036669915.1`, `GCF_963422355.1`, `GCF_947507565.1`) yields **3/7 (42.9%)** histidine genes on corresponding ALGs vs **2/8 (25.0%)** pre-specified controls (two-sided Fisher vs controls $p = 0.608$; enriched vs random cross-phylum HGT, one-sided $p = 0.0086$; deduplicated `2/6` random-HGT $p = 0.0562$), plus newly documented head-to-head **`HisB–CFAP53`** microsynteny conserved across coral and both homoscleromorph sponges (start spacing `221`, `93`, and `48 bp`). | *Sycon ciliatum* shows heavy karyotype rearrangement (4-way background `14.34%`); in vitro enzyme activity assays verify catalysis rather than vertical evolutionary descent. | [cases/c035.md](cases/c035.md) |
| **`c/220`** | `v3` | Human chrX proviral microprotein `cXnorep39` | One shared *Colobus* disruption is documented (*Brachyteles arachnoides* `p.*90S` differs between individuals `Serena` and `Monalisa`, with sister *B. hypoxanthus* intact); `gnomAD v4.1` WGS (`23.58×`, `AN ≈ 111k`) shows **0 hemizygous male pLoF** and depleted `codons 2–40` SNV density ($P = 0.0034$); `phyloP447way` 0D vs 4D ($P = 9.99 \times 10^{-4}$) and 165 non-discovery primates confirm frame-specific constraint (`codons 2–40` `Frame +0 dN/dS = 0.248` vs `Frame +1/+2 = 2.658 / 2.406`; `codons 2–89 = 0.377`). | The *Ateles fusciceps* homopolymer discrepancy (`BROKEN` with compensating 1-bp `C` indels; 5 intact relatives support a possible sequencing artifact) and *Hoolock leuconedys* draft terminal sequence remain unresolved; additional noncoding constraint remains possible; microprotein detection is unestablished in this analysis. | [cases/c220.md](cases/c220.md) |
| **`c/94`** | `v4` | Pencil urchin incomplete CUB locus | Canonical 5' `GT`/U12 splice donor is absent at the shared breakpoint (**`MaxEntScan = -14.76`** vs real donors `+5.95` to `+9.72` in the same gene; weak nearby `GC` score noted); chromosome-level *Stylocidaris* haplotypes carry **0 intact copies**; 50.5M spine RNA-seq pairs yield **145 deduplicated high-Q (`36.13`) in-frame CUB molecules** (`28` PE mates hitting `leader`, `27` spanning `leader→exon2` at `98.6–100%`); `SRR31801534` upstream phasing proxies resolve **`14` in-frame molecules / `9` distinct downstream prefixes (`8` full 9-aa)** on haplotype `A` and **`16` in-frame / `13` prefixes (`11` full 9-aa)** on haplotype `B`. | Short cis intron (`1.5–2.1 kb`) lacks Domain 1 3'-half but retains a 5'-truncated cis Domain 2 exon (`84.6%` of `tail1`-spliced reads); external array min distance is `87.9–162.0 kb` (median `18.4–18.7 Mb`); `72.8%` (`59/81`) of deduplicated 9-aa forms are singletons. | [cases/c094.md](cases/c094.md) |
| **`c/43`** | `v1` (*Being tested*) | Gut bacterial CGG-adjacent frameshifts | Remapping **40/40** public Illumina SRA runs (`37` exception-branch + `3` positive-control runs) supports the assembled allele over a single-base deletion at **14/15** primary near-CGG breakpoints (**472 insertion vs 0 single-base deletion reads**; **479 vs 0** across all 15 sites; `43/55` overall). | `11/15` primary breakpoints cluster at 2 homologous loci (leaving `4/41`; non-hotspot exact CGG `0–1/4`); raw pileup includes non-C candidate insertion bases (`A`, `T`); same-denominator dual-track overlap is `1/3` exception vs `117/123` full positive; published `≥47` count remains unreconciled; DNA reads cannot separate +1 frameshifting from four-base decoding. | [cases/c043.md](cases/c043.md) |
| **`c/4`** | `v7` | Soil bacterial 23rd amino acid candidate | Raw mass and DNA phasing hold: `12/12` P3D `M0` centroids fall inside run reference intervals favoring `+35.9670 Da` (`X`) over `+HCl`; scan `8360` `y₁` sits at `+1.41 ppm` (`-51.25 ppm` vs `+HCl`; instrument SNR `14.03`, local peak-median SNR `1.85`); `0/34` β-sulfonate loss agrees with homocysteate; `GAA` predominated at all six permafrost candidate sites with `0 ATG` (`QAVAAAVIASEK` E11 `54/55` `GAA` + `1` `TAA`); farm `scan 5207` is bidirectionally bracketed with `15/15` spanning DNA reads (`SRR8196863`) phasing `AAA–GAA`. Five synthetic target peptides are exported in `tables/c004_synthetic_targets.tsv`. | MS1 `35,000` resolution cannot split `³⁴S` vs `¹³C₂` fine structure (requiring `~192–278k`; unresolved `M+2` centroid shifts `-3.2 to -4.8 mDa` are directionally S-like but unmatched); `200`-pair `Mox–M` RT ruler is unattainable (`0/12` runs); isobaric `E→M+33.969` ties hyperscore (`0.0 mDa`); synthetic co-elution addresses chemical identity, while establishing ribosomal coding requires separate evidence. | [cases/c004.md](cases/c004.md) |

### Group B — Primary Signals Reproduced Alongside Explicit Methodological or Physical Boundaries

| Entry | Version | Domain | Reproduced Signal | Methodological / Physical Boundary | Case Card |
|---|---|---|---|---|---|
| **`c/7`** | `v8` (*Being tested*) | Microbial CRISPR-like whole-gene arrays | All **6/6** rotten-wood array junctions reproduce (`190` read-junction observations vs `0/30` off-diagonal in `SRR28211700`); on an independent 397-assembly *Methanobrevibacter* panel, orientation-blind Cas1-oriented search reproduces distal-repeat decay (**`37:4`**, sign $p = 5 \times 10^{-8}$) and broad whole-gene enrichment (**`40/49`** vs `9.404`, $p = 10^{-5}$); under the tested 100k directionless permutation null, proximal-anchor rules inflate ratios (`1.384×` to `12.82×` in subsets) but cannot alone produce the observed asymmetry ($p < 10^{-5}$). | **`47/50`** first-choice full-length homologous donor matches share `≥16 nt` identical external flanking sequence on at least one side (indistinguishable from local synteny); only `6` inserts have distinct flanks on both sides and `2` have matched controls ($p = 0.5$); original `56:3` and `37/62` lists are unpublished. | [cases/c007.md](cases/c007.md) |
| **`c/20`** | `v6` | Amphipod testis stop-crossing peptides | Across `20/20` SHA-1-verified Thermo `.raw` files (`24.29 GB`), `17` independently selected strict stop-crossing spectra (`8` sites / `7` transcripts) retain Q-isobaric mass; `14/17` lack GA/AG middle-bond peaks and `3/17` carry one (`1/3` at instrument SNR ≥ 3; unfiltered RAW resolves `0/14` ties). | `Q` and `GA/AG` share all common `b/y` ions (`128.058578 Da`), making Q-exclusive fragment identification **structurally non-identifiable**. Separately, `15` deamidated-Q (`129.04 Da`) candidates match canonical housekeeping `HSP70` (a cautionary class for deamidation searches, not shown to be among the original `128.055–128.062 Da` peptides). Three independently constructed, overlapping sensitivity panels (`251` distinct genes, excluding the `7` strict transcripts) retain `0` Q-mass sites after strict filtering. Original `41` sites lack public spectrum-to-site mapping. | [cases/c020.md](cases/c020.md) |
| **`c/40`** | `v1` | Marine green-algal RNA strand bias | Across `3` Tara Oceans BioSamples (`2` stations; `3` RNA + `5` DNA runs; `970.6M` read pairs, `16/16` MD5 verified), DIAMOND protein-homology orientation (`93/212` windows; `20/93` flipped vs scanner) preserves forward `M→S` bias in the **full 212-window main tally across 3/3 RNA samples (`7,422:5,564` vs DNA `2,250:2,769`)** and in the `35`-pair oriented diagnostic subset (**`32:3`**). | Direction is highly sensitive to window selection: the strict `13`-window main tally **reverses across 3/3 RNA samples (`172:359`; window `18` contributes `82:232`)**; repeat-rich window `209` accounts for `60.9%` RNA and `63.5%` DNA diagnostic switches (removing `209` leaves `314:112` scanner-direction RNA bias); on the fixed-panel full-fit set (`1,089` diagnostic RNA pairs), the arbitrary-flip ceiling is `44.38` (`<65.5`), applicable only to this fixed panel and not to unpublished molecule lists or strain masks. | [cases/c040.md](cases/c040.md) |
| **`c/180`** | `v1` | Peatland repeat-peptide cysteate mass | On `9/9` SHA-1-verified Thermo `.raw` files, **all 3 highest-scoring short repeat-peptide scans (`30122`, `35717`, `32541`; scores `27.69`, `25.19`, `20.22`) survive ordinary database competition**, `2` retain `b4/b5` site bracketing (`SNR ≥ 3`), and window-level `H₂SO₃` comparisons against `1,800` random offsets yield **`6/150` vs `3/1,800` narrow ±10 ppm ($p = 1.30 \times 10^{-5}$)**, **`5/150` vs `1/1,800` unfiltered paired ($p = 1.42 \times 10^{-5}$; incl. `30122 b5⁺` local SNR `13.33` / `-1.77 ppm`)**, and **`1/150` vs `0/1,800` dual local SNR ≥ 3 ($p = 0.0769$)**, plus `2` unpaired sub-0.2 ppm `b6²⁺−SO₃` hits (`32541`, `30122`). | Paired parent+product `SO₃` is `0/150` (`6` observed parents, `3` at SNR ≥ 3); all 3 short core scans have `0/8` site-bearing y-ions; across a broader 15-spectrum screen, `12/15` lower-scoring candidates tie/lose to ordinary peptides and decoys and `10/15` tie/lose to isobaric `Cys+3O` (consistent with the original Limitations). Two adjacent-depth peat DNA runs (`69.2M` pairs) showed `0` matching reads, while exact matched-tube DNA was unpublished. | [cases/c180.md](cases/c180.md) |
| **`c/136`** | `v3` | *Cellulophaga baltica* SusD Trp iodination | Low-CAM `PXD010000` (`135,562` MS2; `C_CAM = 1.53%` of Cys observations in qualifying PSMs) `284.98832 Th` screen (`95` spectra) recovers **6** SusD `GTDW[+I]GDNGVWR` spectra (`5` bidirectionally W4-bracketed; `6/6` W4 > W10) with clean `±5 ppm` MS1 isotopic envelopes (`5/6` M2 within `5 ppm`; `scan 33367` M2 at `+13.12 ppm`); high-CAM `MSV000098485` yields `7` SusD spectra (`6` with same-run RT anchors, `+56.18–58.89 min`) and seawater `PXD018067` yields `9` W+I / `4` F+I. | `45/95` spectra match other precursors and `44/95` remain unresolved; omitted IAA metadata in the `PXD005440` protocol weakens heavy-alkylation artifacts (without confirming absence), and trace seawater iodide/peroxidase vs enzymatic iodination and true site occupancy remain unresolved without synthetic standards. | [cases/c136.md](cases/c136.md) |
| **`c/127`** | `v1` | Soil lysine codon cleavage & `K+30` mass | Joint `PXD011738` farm search recovers **4** `K+30.010565` observations across `3` family spectra, **4/4 mapping to `AAA`** with **3/4 bidirectionally bracketed**; P3D `AAA` cleavage shows `p = 0.0451` (`Cut_vs_Expected`) and `p = 0.0431` (`matched_visible`). | P3D cleavage depletion attenuates conditionally (`p = 1.0`) and after `GAA` adjustment; farm cleavage tests are non-significant across all 3 denominators (`p = 0.186–0.835`); global `q` does not calibrate modified-subset FDR or establish lysine isomer identity. | [cases/c127.md](cases/c127.md) |
| **`c/26`** | `v3` | Human RNase L mRNA religation & Ribo-seq | Native RNA readout confirms treatment-associated exact junctions (`7.26×` normalized ratio); `SRP564862` cell-free RNA + RNase A confirms strong `Py\|Pu` background (`761.27` vs `404.87`); 4-library calibrated Ribo-seq shows within-treated RNL A-site stop enrichment (`9,0,6,16`; OR `48.23`, $p = 0.0214$). | Zero RNL spanning stops in pooled controls leave the primary treatment-by-motif interaction non-estimable (`NA`); exploratory joint-event interaction gives $p = 0.371$; bulk cDNA cannot partition intracellular vs in vitro ligation shares. | [cases/c026.md](cases/c026.md) |

---

## Repository Structure

```text
.
├── README.md                          # Overview, scope, and 12-case summary
├── LICENSE                            # Dual license (MIT for code, CC BY 4.0 for notes & tables)
├── CITATION.cff                       # Dataset citation metadata
├── SHA256SUMS                         # Complete SHA-256 checksum manifest
├── cases/
│   ├── c004.md ... c220.md            # Twelve self-contained raw-data verification case notes
├── tables/
│   ├── master_case_summary.tsv        # Master 12-case summary table
│   ├── public_accessions.tsv          # Selected public archive accession index
│   ├── c007_panel_397_accessions.tsv  # Full 397-assembly Methanobrevibacter panel manifest
│   ├── c043_40runs_accessions.tsv     # Full 19-assembly / 40-run Illumina SRA manifest
│   └── cXXX_*.tsv                     # Per-case raw-verified quantitative summary tables
└── scripts/
    ├── verify_package.py              # Offline structural, link, coverage, and SHA-256 verifier
    └── fetch_public_accessions.py     # Public archive query generator from tables/public_accessions.tsv
```

## Quick Offline Verification and Accession Replay

Verify package structure, TSV column consistency, relative links, manifest coverage, and SHA-256 checksums locally with standard Python 3 (no external packages or network access required; note that this offline verifier checks package integrity rather than re-executing raw instrument search pipelines):

```bash
python3 -B scripts/verify_package.py
shasum -a 256 -c SHA256SUMS
```

Inspect public archive URLs and API query commands for any case:

```bash
python3 -B scripts/fetch_public_accessions.py --case c/35 --commands
python3 -B scripts/fetch_public_accessions.py --case c/180 --commands
```

## Reproducibility Note

No raw instrument files (Thermo `.raw`, `.mzML`, `.fastq.gz`, `.sra`) or third-party assemblies are redistributed here. Quantitative summaries in `tables/` trace to the public archive accessions indexed in [tables/public_accessions.tsv](tables/public_accessions.tsv) (and companion manifests [tables/c007_panel_397_accessions.tsv](tables/c007_panel_397_accessions.tsv) and [tables/c043_40runs_accessions.tsv](tables/c043_40runs_accessions.tsv)) and the specific software versions, tolerances, and denominators documented in each case card under `cases/`.

## Authors

- **Hanyu Jiang** — Study Design, Primary Raw-Data Verification, and Case Analyses
- **Xiao (Michael) Yue** — Computational Modeling & Methodology Audit
