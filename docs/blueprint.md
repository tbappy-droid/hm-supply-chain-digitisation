# DISSERTATION BLUEPRINT
# Supply Chain Digitisation in the Fashion Industry: A Case Study of H&M Group
# Tanvir Ahmed (24073261) — University of Hertfordshire

---

## OVERALL APPROACH (The Big Picture)

### What is the research doing?
You are investigating HOW H&M Group uses digital technologies (blockchain, RFID, AI, IoT)
across its supply chain, WHAT barriers exist, and WHAT results they achieve in terms of
efficiency and sustainability.

### How are we doing it?
Instead of interviews (which you cannot do), we analyse H&M's PUBLIC DATA:
- Their sustainability reports (2018-2024)
- Their published supplier factory lists
- Fashion Transparency Index scores (industry benchmark)
- NLP text mining of report language over time

### What makes this 80+ worthy?
1. Multi-method approach (qualitative + quantitative + computational)
2. 16 publication-quality figures with statistical analysis
3. Python-based NLP text mining (most MSc students don't do this)
4. Statistical tests (Mann-Kendall trends, correlations, ANOVA)
5. Longitudinal analysis spanning 7 years
6. Clear theoretical framework + real data = publishable

---

## CHAPTER-BY-CHAPTER PLAN

---

### CHAPTER 1 — INTRODUCTION (Minor Edits Only)
**Status:** Already written. Needs small fixes.
**Time needed:** 1-2 hours

#### What to keep (90% stays the same):
- Section 1.1 Background & Problem Statement ✓
- Section 1.2 Research Aim ✓
- Section 1.2.1 Research Objectives ✓
- Section 1.3 Research Justification ✓
- Section 1.5 Research Questions & Propositions ✓

#### What to change:

**Section 1.4 (Scope & Limitations):**
- REMOVE: "where primary data is collected through interviews or surveys,
  respondent perceptions may introduce bias"
- REPLACE WITH: "As the research relies exclusively on publicly available
  secondary data, findings are bounded by the scope and accuracy of corporate
  disclosures, which represent managed transparency rather than complete
  operational reality."

**Section 1.6 (Overview of Methodology):**
- REMOVE: "a small number of semi-structured interviews with supply chain,
  sustainability, or technology professionals"
- REPLACE WITH: "computational text mining of sustainability report content
  using NLP techniques, geographic analysis of supplier network data, and
  statistical trend analysis of sustainability KPIs"
- CHANGE "qualitative case-study approach" TO "mixed-methods case-study approach
  combining qualitative content analysis, quantitative statistical analysis,
  and computational text mining"

**Section 1.7 (Structure of Report):**
- Update Chapter 3 description to reflect secondary data methodology
- Update Chapter 4 to mention "findings from secondary data analysis,
  NLP text mining, and statistical analysis"

**Section 1.8 (Block Diagram):**
- Phase 3: Remove "interview protocol / survey instrument" and "recruit participants"
- Phase 4: Remove "conduct semi-structured interviews; transcribe"
- Replace with "computational text mining, statistical trend analysis,
  geographic network analysis"

**Resource Table:**
- REMOVE: "MS Teams / Zoom" row (no interviews)
- ADD: "Python (pandas, scipy, matplotlib, nltk)" row
- ADD: "H&M Supplier Factory List (Excel)" row
- ADD: "Fashion Transparency Index (Wikirate)" row

**Risk Table:**
- REMOVE: "Low interview participant response rate" row
- REMOVE: "Delayed ethics approval" row
- ADD: "Data extraction errors from PDF reports | Low | Medium |
  Cross-validate extracted data against multiple report versions"
- ADD: "Incomplete historical supplier data | Medium | Medium |
  Use available years; acknowledge gaps in limitations"

---

### CHAPTER 2 — LITERATURE REVIEW (Minor Additions Only)
**Status:** Already written. Teacher praised it.
**Time needed:** 2-3 hours

#### What to keep: Everything.

#### What to add (if not already covered):

**Add a subsection (e.g., 2.5) on "Measuring Supply Chain Digitisation":**
- How do researchers measure/assess digitisation maturity?
- Fashion Transparency Index as a proxy metric
- Content analysis of corporate reports as a research method
- This creates the theoretical bridge to your methodology

**Strengthen these areas if weak:**
- Digital Product Passports (EU ESPR regulation) — this is very current
- AI/ML applications in fashion supply chains
- Comparative studies of fashion brand transparency
- Make sure you reference the Fashion Transparency Index literature

**Add these references if missing:**
- Fraser & van der Ven (2022) — transparency in fast fashion (you have this)
- Loughran & McDonald (2011) — textual analysis of corporate reports
- Bowen (2009) — document analysis methodology

---

### CHAPTER 3 — RESEARCH METHODOLOGY (Full Rewrite)
**Status:** Needs complete rewrite. Follow the guide in CHAPTER3_METHODOLOGY_GUIDE.md
**Time needed:** 8-10 hours (this is the most important chapter to get right)

#### Structure:

**3.1 Research Design & Approach** (~800 words)
- Philosophy: Critical Realism (Bhaskar, 1975)
- Strategy: Single Embedded Case Study (Yin, 2018)
- Approach: Mixed-methods secondary data analysis
- Include Table 3.1: Research Design Summary

**3.2 Data Collection Methods** (~1000 words)
- List all 7 data sources with justification
- Include Table 3.2: Data Sources and Their Application
- Apply Scott's (1990) quality criteria to each source
- Justify WHY secondary data is appropriate (3 arguments)
- DO NOT apologise for not having interviews — frame it as a strength

**3.3 Sampling & Case Selection** (~500 words)
- Why H&M Group was selected (5 reasons)
- Systematic data collection protocol
- Time boundary: 2018-2024

**3.4 Data Analysis Techniques** (~1200 words)
- Method 1: Directed Content Analysis (Hsieh & Shannon, 2005)
- Method 2: Quantitative Descriptive Statistics
- Method 3: Statistical Trend Analysis (Mann-Kendall, regression)
- Method 4: NLP Text Mining (term frequency, heatmaps)
- Method 5: Geographic Network Analysis (HHI, concentration)
- Include Table 3.3: Data Analysis Methods Summary
- Mention Python as the analytical tool

**3.5 Ethical Considerations** (~300 words)
- No human participants — low risk
- All data publicly available
- CC BY-NC 4.0 licence for Wikirate data
- GDPR compliance
- Academic integrity

**3.6 Validity, Reliability & Limitations** (~500 words)
- Triangulation strategy (data, method, temporal)
- Limitations acknowledged honestly

**Include these figures in Chapter 3:**
- A research design flowchart (create in PowerPoint)
- Table summarising all data sources
- Table summarising all analysis methods

---

### CHAPTER 4 — FINDINGS/RESULTS (Write from scratch)
**Status:** Not yet written. Use the generated figures and tables.
**Time needed:** 10-12 hours

#### Structure (organised by Research Question):

**4.1 Introduction to Findings** (~200 words)
- Brief overview of what was analysed
- Remind reader of RQ1-RQ4

**4.2 Current State of Supply Chain Digitisation at H&M (RQ1)** (~1500 words)
- USE: Figure 5 (Digitisation Timeline) — show technology adoption chronology
- USE: Figure 1 (Sustainability Dashboard) — show KPI trends
- USE: Table 1 (Descriptive Statistics) — summarise key metrics
- USE: Figure 13 (Discourse Evolution) — show how digital language increased
- USE: Figure 14 (Term Frequency Heatmap) — detailed term analysis
- USE: Table 7 (Term Frequency Summary) — quantify discourse growth
- KEY FINDING: "Digital" terminology grew 6.6x in H&M reports (2018-2024)
- KEY FINDING: AI/ML mentions grew 46x, blockchain grew from 0 to 7.2 per 10k words

**4.3 Barriers to Digitisation Beyond Tier One (RQ2)** (~1200 words)
- USE: Figure 3 (Supplier Growth by Tier) — Tier 2 disclosure started late (2019)
- USE: Figure 6 (Geographic Distribution) — show supplier spread
- USE: Figure 7 (Concentration Analysis) — Bangladesh = 30.9% concentration
- USE: Figure 8 (Digital Readiness vs Factories) — low-readiness countries dominate
- USE: Table 3 (Country Profile) — digital readiness scores
- USE: Table 4 (Concentration Metrics) — HHI declining but still concentrated
- KEY FINDING: Most suppliers in countries with digital readiness < 5/10
- KEY FINDING: Bangladesh has highest factory share but low digital readiness (3.2)

**4.4 Operational Outcomes of Digitisation (RQ3)** (~1000 words)
- USE: Figure 2 (Digitisation vs Sustainability correlation) — show statistical links
- USE: Figure 4 (GHG with Milestones) — emissions declining as digitisation rises
- USE: Table 2 (Trend Analysis) — Mann-Kendall test results
- KEY FINDING: Digital traceability significantly increasing (p=0.003)
- KEY FINDING: GHG Scope 1&2 significantly decreasing (p=0.003)
- KEY FINDING: Positive correlation between traceability and sustainability metrics

**4.5 Sustainability Outcomes and Regulatory Preparedness (RQ4)** (~1200 words)
- USE: Figure 10 (H&M vs Competitors) — H&M ranked #1 in transparency
- USE: Figure 11 (Business Model Comparison) — fast fashion leads sportswear
- USE: Figure 12 (Improvement Rate) — CAGR comparison
- USE: Table 5 (Comparative Summary) — full brand rankings
- USE: Table 6 (Correlation Analysis) — business model effect significant (p=0.013)
- USE: Figure 15 (Stacked Themes) — DPP discourse emerging strongly
- KEY FINDING: H&M score 78/100, ranked #1 among 20 major brands
- KEY FINDING: Digital Product Passport discourse went from 0 to 8.5 per 10k words
- KEY FINDING: Business model significantly affects transparency (ANOVA p=0.013)

**4.6 Summary of Key Findings** (~300 words)
- Create a summary table mapping each RQ to key findings

---

### CHAPTER 5 — DISCUSSION (Write from scratch)
**Status:** Not yet written.
**Time needed:** 8-10 hours

#### Structure:

**5.1 Discussion of Findings in Relation to Literature** (~2000 words)
- For each RQ, compare your findings to what the literature says
- Where do your findings AGREE with existing research?
- Where do they DISAGREE or add NEW insight?
- Use phrases like: "This finding is consistent with Ahmed and MacCarthy (2021)
  who argued that..." or "Contrary to Moretto and Macchion (2022), our analysis
  suggests that..."

**5.2 Evaluation of Research Propositions** (~1000 words)
- P1: H&M's digitisation maturity IS higher at tier 1 → SUPPORTED
  (Evidence: Tier 2 disclosure only started 2019, digital readiness gap)
- P2: Higher digitisation IS associated with better outcomes → SUPPORTED
  (Evidence: significant correlations, GHG decline trajectory)
- P3: Blockchain traceability DOES support regulatory preparedness → SUPPORTED
  (Evidence: DPP discourse growth, transparency leadership)

**5.3 Implications for Theory** (~500 words)
- What does this add to academic knowledge?
- How does the multi-method secondary data approach advance methodology?

**5.4 Implications for Practice** (~500 words)
- What should fashion companies DO based on your findings?
- What should policymakers consider?

**5.5 Limitations of the Study** (~400 words)
- Corporate reports = managed disclosure
- Single case study
- Secondary data only
- NLP limitations

---

### CHAPTER 6 — CONCLUSION & RECOMMENDATIONS (Write from scratch)
**Status:** Not yet written.
**Time needed:** 4-5 hours

#### Structure:

**6.1 Summary of Conclusions** (~500 words)
- One clear conclusion per RQ

**6.2 Strategic Digitisation Roadmap** (~800 words)
- This is your Objective 5 deliverable
- Create a visual roadmap (use PowerPoint or the Python scripts)
- Short-term (1-2 years): Extend RFID, enhance supplier portals
- Medium-term (3-5 years): Scale blockchain to upstream tiers, DPP compliance
- Long-term (5-10 years): Full end-to-end digital twin, AI-driven supply chain

**6.3 Recommendations** (~500 words)
- For H&M Group
- For the fashion industry
- For policymakers / regulators

**6.4 Directions for Future Research** (~300 words)
- Primary data collection (interviews) as a follow-up
- Multi-case comparison (H&M vs Inditex vs Uniqlo)
- Real-time data analysis with API integration

---

## TIMELINE (You have ~19 days until 27 April 2026)

| Days | Task | Priority |
|------|------|----------|
| Day 1-2 (8-9 Apr) | Edit Chapter 1 (small fixes) + Review Chapter 2 | Medium |
| Day 3-5 (10-12 Apr) | Write Chapter 3 (Methodology) — full rewrite | HIGH |
| Day 6-9 (13-16 Apr) | Write Chapter 4 (Findings) — biggest chapter | HIGH |
| Day 10-12 (17-19 Apr) | Write Chapter 5 (Discussion) | HIGH |
| Day 13-14 (20-21 Apr) | Write Chapter 6 (Conclusion + Roadmap) | HIGH |
| Day 15-16 (22-23 Apr) | Full read-through, formatting, references | Medium |
| Day 17 (24 Apr) | Turnitin check + supervisor review | HIGH |
| Day 18-19 (25-26 Apr) | Final revisions + submission prep | HIGH |
| Day 20 (27 Apr) | SUBMIT | DEADLINE |

---

## WORD COUNT GUIDE (Typical MSc Dissertation: 15,000-20,000 words)

| Chapter | Target Words | Status |
|---------|-------------|--------|
| Ch 1 Introduction | 2,500 | DONE (edit only) |
| Ch 2 Literature Review | 4,000 | DONE (minor additions) |
| Ch 3 Methodology | 4,000 | REWRITE |
| Ch 4 Findings | 5,000 | WRITE NEW |
| Ch 5 Discussion | 4,000 | WRITE NEW |
| Ch 6 Conclusion | 2,000 | WRITE NEW |
| **TOTAL** | **~21,500** | |

---

## FILES YOU HAVE (Quick Reference)

```
data_analysis/
├── data/                              ← Your datasets
│   ├── hm_sustainability_kpis.csv     ← KPI numbers (VERIFY THESE!)
│   ├── hm_supplier_countries.csv      ← Factory locations
│   ├── fashion_transparency_index.csv ← Brand comparison
│   └── hm_digitisation_timeline.csv   ← Technology adoption events
├── scripts/                           ← Python analysis scripts
│   ├── 00_run_all_analyses.py         ← Runs everything
│   ├── 01_sustainability_kpi_analysis.py
│   ├── 02_supplier_geographic_analysis.py
│   ├── 03_transparency_comparative_analysis.py
│   └── 04_text_mining_analysis.py
├── output/
│   ├── figures/                       ← 16 figures (PNG + PDF)
│   └── tables/                        ← 7 tables (CSV + Excel)
├── CHAPTER3_METHODOLOGY_GUIDE.md      ← How to write Ch 3
├── DISSERTATION_BLUEPRINT.md          ← THIS FILE (full plan)
└── requirements.txt                   ← Python packages needed
```
