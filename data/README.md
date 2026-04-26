# Datasets

All datasets are derived from publicly available sources. Each row below names the file, its provenance, and the period covered.

| File | Source | Period | Notes |
|---|---|---|---|
| `hm_verified_data.csv` | H&M Group Annual Report & Sustainability Disclosure | 2018-2023 | Financial KPIs, store/employee counts, GHG (Scope 1/2/3), recycled-material share. Cross-checked against the H&M Annual & Sustainability Report (2023). |
| `hm_sustainability_kpis.csv` | H&M Group Sustainability Disclosure | 2018-2023 | Long-form panel of sustainability KPIs used for trend testing (Mann-Kendall) and Pearson correlations. |
| `hm_digitisation_timeline.csv` | News releases, H&M annual reports, press wires | 2015-2024 | Date-stamped digitisation milestones (RFID, 3D design, AI demand-forecasting, blockchain pilots). |
| `hm_supplier_countries.csv` | H&M Supplier List (Feb 2026 release) | 2026 | Country-level aggregation of Tier-1/Tier-2 suppliers, used for HHI / CR3 / CR5 / CR10 concentration metrics and worker-distribution analysis. |
| `HM_Group_Supplier_List_Feb2026.xlsx` | H&M Group public Supplier List | Feb 2026 | Raw supplier-level workbook from H&M's official disclosure, retained as the system of record for the country aggregation above. |
| `fashion_transparency_index.csv` | Fashion Revolution - Fashion Transparency Index | 2017-2023 | H&M and peer-brand FTI scores used for cross-framework benchmarking (FTI vs WDI). |

## Reproducibility

To regenerate every figure and table from these inputs, run:

```bash
pip install -r ../requirements.txt
python ../scripts/00_run_all_analyses.py
```

Outputs land in `../output/figures/` (PNG + PDF) and `../output/tables/` (CSV + XLSX).

## A note on copyright

These files are redistributed for academic research under fair-dealing.
Original copyright remains with H&M Group, Fashion Revolution, and the
Workforce Disclosure Initiative respectively. If you reuse the data, please
cite the original publishers in addition to this repository.
