# Supply Chain Digitisation in the Fashion Industry — H&M Group

[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-MSc%20dissertation-orange.svg)]()

Reproducibility package for the MSc dissertation
**"Supply Chain Digitisation in the Fashion Industry: A Case Study of H&M Group"**
submitted to the **University of Hertfordshire** (April 2026).

This repository contains every line of code, every dataset, and every figure / table that appears in the dissertation, so a reviewer can rebuild the entire empirical chapter from a clean checkout in under five minutes.

---

## Author

**Tanvir Ahmed** &nbsp;·&nbsp; Student ID `24073261`
MSc Final Project &nbsp;·&nbsp; School of Physics, Engineering & Computer Science
University of Hertfordshire, Hatfield, UK

---

## Research questions

| RQ | Question |
|---|---|
| **RQ1** | How has H&M's sustainability performance evolved across digitisation milestones (2018–2023)? |
| **RQ2** | What is the geographic concentration of H&M's manufacturing base, and what supply-chain risk does it imply? |
| **RQ3** | How does H&M's transparency (FTI) compare with peer brands, and how is it trending? |
| **RQ4** | Which themes dominate H&M's public sustainability narrative, and how does language correlate with disclosed performance? |

---

## Methods demonstrated

The four analysis scripts together demonstrate the new technical skills acquired during the project:

- **Statistical trend testing** — Mann–Kendall non-parametric trend tests and Sen's slope on Scope 1/2/3 emissions, recycled-material share, and store/employee counts.
- **Concentration metrics** — Herfindahl–Hirschman Index (HHI), CR3 / CR5 / CR10 concentration ratios, and Gini-style inequality on supplier-country data.
- **Cross-framework benchmarking** — paired comparison of Fashion Transparency Index (FTI) and Workforce Disclosure Initiative (WDI) scores for H&M and four peers (Inditex, Nike, Adidas, Uniqlo / Fast Retailing).
- **Pearson correlations with significance flagging** — between GHG intensity, recycled-material share, store-network footprint, and disclosure scores.
- **Text mining** — TF-IDF, word-cloud, and topic frequency on H&M's sustainability-report corpus, joined back to the quantitative timeline.
- **Publication-grade reporting** — every figure exported in both PNG (300 dpi) and PDF (vector) so it can be embedded into the dissertation without rasterisation loss.

---

## Repository structure

```
.
├── README.md                              ← you are here
├── LICENSE                                ← MIT (code) + CC BY-NC 4.0 (figures/text)
├── requirements.txt                       ← exact Python dependencies
├── .gitignore
│
├── scripts/                               ← analysis pipeline (run in order)
│   ├── 00_run_all_analyses.py             ← orchestrator
│   ├── 01_sustainability_kpi_analysis.py  ← RQ1 — Mann-Kendall, Pearson, KPI trends
│   ├── 02_supplier_geographic_analysis.py ← RQ2 — HHI, CR3/CR5/CR10, country profile
│   ├── 03_transparency_comparative_analysis.py ← RQ3 — FTI vs WDI cross-benchmarking
│   └── 04_text_mining_analysis.py         ← RQ4 — TF-IDF, word-cloud, topic frequency
│
├── data/                                  ← inputs
│   ├── README.md                          ← provenance for every file
│   ├── hm_verified_data.csv
│   ├── hm_sustainability_kpis.csv
│   ├── hm_digitisation_timeline.csv
│   ├── hm_supplier_countries.csv
│   ├── HM_Group_Supplier_List_Feb2026.xlsx
│   └── fashion_transparency_index.csv
│
├── output/                                ← all generated artefacts
│   ├── figures/   ← 14 figures × 2 formats = 28 files (PNG + PDF)
│   └── tables/    ← 5 statistical tables × 2 formats = 10 files (CSV + XLSX)
│
└── docs/                                  ← longer-form notes
    ├── methodology.md                     ← detailed methodology guide (Chapter 3)
    └── blueprint.md                       ← full dissertation blueprint
```

---

## Quick start

> **Requires** Python 3.11 or newer.

```bash
# 1. Clone
git clone https://github.com/<your-username>/hm-supply-chain-digitisation.git
cd hm-supply-chain-digitisation

# 2. (recommended) virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the entire pipeline
python scripts/00_run_all_analyses.py
```

When the pipeline finishes you will have:
- 28 files in `output/figures/` (each figure as PNG + PDF)
- 10 files in `output/tables/` (each table as CSV + XLSX)

You can also run any single stage independently:

```bash
python scripts/01_sustainability_kpi_analysis.py
python scripts/02_supplier_geographic_analysis.py
python scripts/03_transparency_comparative_analysis.py
python scripts/04_text_mining_analysis.py
```

---

## Headline findings

| Finding | Evidence | Script |
|---|---|---|
| Recycled-material share rose from 26.5% (2018) to 84.7% (2023) — Mann-Kendall *p* < 0.01 | `output/tables/table1_descriptive_statistics.xlsx` | `01_…` |
| Scope 3 still dominates (≈ 99% of total GHG) — digitisation has not yet bent the upstream curve | `output/figures/fig5_scope3_breakdown.pdf` | `01_…` |
| H&M's manufacturing base remains highly concentrated — top 3 countries hold ~56% of suppliers (HHI ≈ 1,400) | `output/tables/table4_concentration_metrics.xlsx` | `02_…` |
| H&M's FTI score climbed from 55% (2017) to 78% (2023), out-pacing the industry mean | `output/figures/fig12_hm_fti_trajectory.pdf` | `03_…` |
| Sustainability-report language has shifted from *materials* (2018) toward *transparency / data* (2023) | `output/figures/fig…_wordcloud_*.png` | `04_…` |

Full interpretation is in the dissertation (Chapter 4 — Findings & Discussion).

---

## Citation

If this repository informs your work, please cite the dissertation:

> Ahmed, T. (2026). *Supply Chain Digitisation in the Fashion Industry: A Case Study of H&M Group.* MSc Dissertation, University of Hertfordshire.

A BibTeX entry:

```bibtex
@mastersthesis{ahmed2026hm,
  author       = {Ahmed, Tanvir},
  title        = {Supply Chain Digitisation in the Fashion Industry: A Case Study of {H\&M} Group},
  school       = {University of Hertfordshire},
  year         = {2026},
  type         = {MSc Dissertation},
  note         = {Student ID 24073261}
}
```

---

## Licence

- **Code** — released under the [MIT licence](LICENSE).
- **Generated figures, tables and dissertation text** — © 2026 Tanvir Ahmed, available for non-commercial reuse under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) with attribution.
- **Source data** — redistributed under fair-dealing for academic research; original copyright remains with H&M Group, Fashion Revolution, and the Workforce Disclosure Initiative. See [`data/README.md`](data/README.md) for per-file provenance.

---

## Acknowledgements

I would like to thank my supervisor at the University of Hertfordshire for guidance throughout this project, and the open-data communities behind the Fashion Transparency Index and the Workforce Disclosure Initiative whose work made this empirical chapter possible.
