# CHAPTER 3 — RESEARCH METHODOLOGY: Writing Guide

> **IMPORTANT**: This is a structured guide for writing your Chapter 3.
> Adapt this content in your own words. Do NOT copy-paste directly.
> Every section includes what to write, key references, and examiner expectations.

---

## 3.1 Research Design & Approach

### What to Write

**Research Philosophy:** Adopt **Critical Realism** (Bhaskar, 1975; Sayer, 2000).
- Argue that supply chain digitisation has real, observable effects (realist ontology)
- Accept that corporate reports offer a partial but analytically valuable window (epistemological caution)
- This justifies combining qualitative and quantitative secondary data analysis

**Research Strategy:** **Single Embedded Case Study** (Yin, 2018)
- H&M Group is the case
- Embedded units of analysis:
  - (a) Supply chain transparency initiatives
  - (b) Digital technology adoption across tiers
  - (c) Supplier network structure and geographic distribution
  - (d) Sustainability reporting evolution

**Research Approach:** Mixed-methods secondary data analysis
- **Qualitative**: Directed content analysis of sustainability reports (Hsieh & Shannon, 2005)
- **Quantitative**: Descriptive statistics, trend analysis, correlation analysis
- **Computational**: NLP text mining, geospatial analysis

### Key Sentence to Include

> "This research adopts a critical realist philosophy within a single embedded case study design (Yin, 2018), employing a multi-method secondary data analysis framework that integrates qualitative content analysis, quantitative trend analysis, and computational text mining to achieve methodological triangulation."

### Create This Table

**Table 3.1: Research Design Summary**

| Element | Choice | Justification |
|---------|--------|---------------|
| Philosophy | Critical Realism | Acknowledges real supply chain phenomena while recognising partial observability through corporate disclosure |
| Approach | Mixed-methods (secondary data) | Enables triangulation across qualitative narratives, quantitative KPIs, and computational analysis |
| Strategy | Single embedded case study | H&M's extensive public disclosure enables depth and multi-unit analysis |
| Time horizon | Longitudinal (2018-2024) | Captures pre/post-COVID digitisation trajectories and regulatory shifts |

---

## 3.2 Data Collection Methods

### CRITICAL CHANGE: Remove All Interview References

Your current report mentions semi-structured interviews. **Remove this entirely** and replace with the following positive justification:

### Why Secondary Data is STRONGER (Not a Compromise)

Present these three arguments:

1. **Methodological Fit**: Research questions concern observable, documented phenomena — published supply chain data, transparency indices, publicly reported digitisation initiatives. Secondary data is methodologically appropriate, not a fallback (Bowen, 2009).

2. **Avoiding Corporate Interview Bias**: Interviews with corporate representatives introduce social desirability bias (Nederhof, 1985), retrospective rationalisation (Golden, 1992), and corporate messaging discipline. Analysing what organisations publicly commit to is more analytically tractable.

3. **Longitudinal Depth**: Secondary data enables systematic analysis of 7 years of reporting (2018-2024), tracking evolution and contradictions. Interviews provide only a snapshot.

### Data Sources Table (Include This)

**Table 3.2: Data Sources and Their Application**

| # | Data Source | Type | Format | Period | Research Questions Addressed |
|---|-----------|------|--------|--------|------------------------------|
| 1 | H&M Annual & Sustainability Reports | Corporate disclosure | PDF | 2018-2024 | RQ1, RQ2, RQ3, RQ4 |
| 2 | H&M GRI Index Reports | Standardised ESG data | PDF | 2018-2024 | RQ3, RQ4 |
| 3 | H&M Supplier Factory List | Operational data | Excel | 2020-2024 | RQ1, RQ2 |
| 4 | Fashion Transparency Index (Wikirate) | Industry benchmark | CSV | 2019-2024 | RQ1, RQ4 |
| 5 | Open Supply Hub | Facility database | CSV/API | 2024 | RQ1, RQ2 |
| 6 | H&M Modern Slavery Statements | Regulatory disclosure | PDF | 2020-2024 | RQ2, RQ4 |
| 7 | EU ESPR / DPP Regulations | Policy documents | PDF | 2023-2024 | RQ4 |

### Apply Scott's (1990) Quality Criteria

For each data source, discuss:
- **Authenticity**: Is it genuine? (Yes — official corporate publications, regulated disclosures)
- **Credibility**: Is it accurate? (Third-party audited GRI data; note limitations of self-reporting)
- **Representativeness**: Is it typical? (H&M is representative of large fast-fashion supply chains)
- **Meaning**: Is it clear? (Standardised GRI framework ensures comparability)

---

## 3.3 Sampling Method & Data Sources

Since you are NOT doing quantitative survey/statistical sampling, reframe this section:

### What to Write Instead

> "As this research employs a purposive case selection strategy rather than probabilistic sampling, this section describes the rationale for case selection and the systematic approach to data source identification."

**Case Selection Justification (H&M Group):**
1. World's second-largest fashion retailer by revenue
2. Most transparent fashion brand (FTI 2024 rank #1)
3. Early adopter of supply chain digitisation (TextileGenesis blockchain, 2020)
4. Extensive public data availability (99% tier-1 supplier disclosure)
5. Operating in UK/European regulatory context (EU ESPR, DPP requirements)

**Systematic Data Collection Protocol:**
- Describe searching hmgroup.com/investors/reports for all annual reports 2018-2024
- Describe accessing Wikirate for Fashion Transparency Index datasets
- Describe accessing Open Supply Hub for facility-level data
- Time-bound the data collection period

---

## 3.4 Data Analysis Techniques

### Structure as a Multi-Method Framework

Present FIVE complementary analytical methods. This demonstrates sophistication.

**Method 1: Directed Content Analysis** (Hsieh & Shannon, 2005)
- Theory-driven coding framework from supply chain digitisation literature
- Deductive codes: blockchain adoption, RFID/IoT deployment, AI analytics, supplier visibility, regulatory preparedness
- Inductive codes: emergent themes from reports
- Tool: Manual coding with Excel-based framework

**Method 2: Quantitative Descriptive Analysis**
- Descriptive statistics (mean, SD, range) for sustainability KPIs
- Year-on-year percentage change calculations
- Compound Annual Growth Rate (CAGR) for trend metrics
- Tool: Python (pandas, numpy)

**Method 3: Statistical Trend Analysis**
- Mann-Kendall test for monotonic trends in KPI trajectories
- Linear regression for digitisation-sustainability correlations
- Pearson correlation coefficients with significance testing
- ANOVA for business model group comparisons
- Tool: Python (scipy.stats, statsmodels)

**Method 4: Computational Text Mining (NLP)**
- Digitisation lexicon construction (theory-driven term dictionary)
- Normalised term frequency analysis across 7 annual reports
- Thematic heatmap visualisation of discourse evolution
- Stacked area analysis of thematic composition shifts
- Tool: Python (nltk, scikit-learn, matplotlib)

**Method 5: Geographic Network Analysis**
- Supplier geographic distribution mapping
- Concentration metrics: Herfindahl-Hirschman Index (HHI), CR3, CR5
- Correlation between country digital readiness and supplier presence
- Regional evolution analysis (2020 vs 2022 vs 2024)
- Tool: Python (geopandas, matplotlib)

### Create This Table

**Table 3.3: Data Analysis Methods Summary**

| Method | Purpose | Data Source | Tool | Output |
|--------|---------|-------------|------|--------|
| Directed Content Analysis | Identify digitisation themes and barriers | Sustainability reports | Manual/Excel | Thematic codebook, frequency tables |
| Descriptive Statistics | Characterise KPI distributions and trends | GRI data, supplier lists | Python (pandas) | Summary statistics tables |
| Statistical Trend Analysis | Test significance of KPI trajectories | KPI time series | Python (scipy) | Mann-Kendall results, regression |
| NLP Text Mining | Track discourse evolution computationally | Report text corpus | Python (nltk) | Term frequency heatmaps, trend charts |
| Geographic Analysis | Map supplier network structure | Supplier list, OSHub | Python (geopandas) | Choropleth maps, concentration indices |

---

## 3.5 Ethical Considerations

### What to Write

Since you are using **only publicly available secondary data**, ethics requirements are lighter, but still important:

1. **No human participants**: No interviews, surveys, or observations — therefore no ethics approval required for primary data collection
2. **Data licensing**: Fashion Transparency Index data used under CC BY-NC 4.0 licence (Wikirate)
3. **Corporate data**: All H&M data is publicly published by the company for transparency purposes
4. **Responsible interpretation**: Acknowledge that corporate sustainability reports represent managed disclosure; interpret with appropriate critical distance
5. **Academic integrity**: All data sources properly cited; analysis scripts provided for reproducibility
6. **GDPR compliance**: No personal data processed; supplier list data concerns organisations, not individuals

### Key Reference
> Cite the **UH Ethics Policy** and note that the research was assessed as low-risk due to exclusive reliance on publicly available secondary data.

---

## Additional Section to Add: 3.6 Validity, Reliability, and Limitations

### Validity Strategy: Triangulation

| Triangulation Type | How Applied |
|-------------------|-------------|
| Data triangulation | Multiple data sources (corporate reports, industry indices, facility databases) |
| Methodological triangulation | Mixed methods (qualitative content analysis + quantitative statistics + computational NLP) |
| Temporal triangulation | Longitudinal analysis across 7 years (2018-2024) |

### Limitations (Be Honest but Strategic)

1. Corporate reports represent managed disclosure, not operational reality — but for research questions about transparency and public commitment, managed disclosure IS the phenomenon of interest
2. Single-case design limits statistical generalisability — but enables analytic depth and transferability (Yin, 2018)
3. NLP analysis based on English-language reports only
4. Supplier list data covers tier-1 and partial tier-2 only; upstream tiers remain opaque

---

## Key References for Chapter 3

- Bhaskar, R. (1975) *A Realist Theory of Science*. Leeds Books.
- Bowen, G.A. (2009) 'Document analysis as a qualitative research method', *Qualitative Research Journal*, 9(2), pp. 27-40.
- Hsieh, H.-F. and Shannon, S.E. (2005) 'Three approaches to qualitative content analysis', *Qualitative Health Research*, 15(9), pp. 1277-1288.
- Johnston, M.P. (2017) 'Secondary data analysis: A method of which the time has come', *Qualitative and Quantitative Methods in Libraries*, 3(3), pp. 619-626.
- Krippendorff, K. (2018) *Content Analysis: An Introduction to Its Methodology*. 4th edn. Sage.
- Loughran, T. and McDonald, B. (2011) 'When is a liability not a liability? Textual analysis, dictionaries, and 10-Ks', *Journal of Finance*, 66(1), pp. 35-65.
- Mogalakwe, M. (2006) 'The use of documentary research methods in social research', *African Sociological Review*, 10(1), pp. 221-230.
- Saunders, M., Lewis, P. and Thornhill, A. (2019) *Research Methods for Business Students*. 8th edn. Pearson.
- Sayer, A. (2000) *Realism and Social Science*. Sage.
- Scott, J. (1990) *A Matter of Record: Documentary Sources in Social Research*. Polity Press.
- Yin, R.K. (2018) *Case Study Research and Applications: Design and Methods*. 6th edn. Sage.
