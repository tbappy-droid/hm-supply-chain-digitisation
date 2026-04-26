"""
Script 03: Fashion Transparency Index - H&M Comparative Analysis (VERIFIED DATA)
=================================================================================
Dissertation: Supply Chain Digitisation in the Fashion Industry - H&M Group
Student: Tanvir Ahmed (24073261), University of Hertfordshire

Data Sources (all verified from published press releases and reports):
- Fashion Revolution FTI reports (2020-2023)
- Fashion Revolution 'What Fuels Fashion' editions (2024-2025)
- H&M Group press releases
- FashionUnited, BCome industry reporting

Note: FTI methodology changed in 2024 ('What Fuels Fashion' climate-focused edition).
Scores from 2020-2023 and 2024-2025 are NOT directly comparable.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
FIG_DIR = BASE_DIR / "output" / "figures"
TABLE_DIR = BASE_DIR / "output" / "tables"

plt.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'DejaVu Serif'],
    'font.size': 11,
    'axes.titlesize': 13,
    'axes.labelsize': 12,
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'axes.spines.top': False,
    'axes.spines.right': False,
})

COLORS = {
    'hm': '#e63946',
    'blue': '#1d3557',
    'teal': '#2a9d8f',
    'gold': '#e9c46a',
    'orange': '#f4a261',
    'gray': '#cccccc',
}


def fig12_hm_fti_trajectory():
    """Figure 12: H&M's Fashion Transparency Index scores over time."""
    fig, ax = plt.subplots(figsize=(10, 6))

    # Verified H&M scores
    fti_years = [2020, 2021, 2022, 2023]
    fti_scores = [73, 61, 66, 71]
    wff_years = [2024, 2025]
    wff_scores = [61, 71]

    # Plot FTI (standard methodology)
    ax.plot(fti_years, fti_scores, 'o-', color=COLORS['hm'], linewidth=2.5,
            markersize=10, markeredgecolor='white', markeredgewidth=2,
            label='Fashion Transparency Index (standard)')

    # Plot WFF (different methodology) with different marker
    ax.plot(wff_years, wff_scores, 's--', color=COLORS['hm'], linewidth=2.5,
            markersize=10, markeredgecolor='white', markeredgewidth=2,
            label="'What Fuels Fashion' (climate-focused)")

    for x, y in zip(fti_years + wff_years, fti_scores + wff_scores):
        ax.text(x, y + 2, f'{y}%', ha='center', fontsize=11, fontweight='bold')

    # Add ranks
    ranks = {2020: '1st', 2021: '4th', 2022: 'Top tier', 2023: 'Top tier', 2024: '3rd', 2025: '1st'}
    for x, rank in ranks.items():
        y_val = fti_scores[fti_years.index(x)] if x in fti_years else wff_scores[wff_years.index(x)]
        ax.text(x, y_val - 4, f'Rank: {rank}', ha='center', fontsize=8, fontstyle='italic', color='gray')

    # Methodology change annotation
    ax.axvline(x=2023.5, color='gray', linestyle=':', alpha=0.5)
    ax.text(2023.5, 80, 'Methodology\nchange', ha='center', fontsize=8, fontstyle='italic', color='gray')

    ax.set_xlabel('Year')
    ax.set_ylabel('Transparency Score (%)')
    ax.set_title('Figure 12: H&M Group Fashion Transparency Index Scores (2020-2025)',
                 fontweight='bold')
    ax.set_xticks(fti_years + wff_years)
    ax.set_ylim(40, 90)
    ax.legend(loc='lower right', framealpha=0.9)
    ax.grid(True, alpha=0.2, linestyle=':')

    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig12_hm_fti_trajectory.png')
    fig.savefig(FIG_DIR / 'fig12_hm_fti_trajectory.pdf')
    plt.close()
    print("  Saved: fig12_hm_fti_trajectory")


def fig13_fti_comparison_2020():
    """Figure 13: FTI 2020 comparison - H&M vs top scoring brands."""
    fig, ax = plt.subplots(figsize=(10, 6))

    # Verified 2020 FTI top scores from FashionUnited
    brands = ['H&M', 'C&A', 'Adidas/Reebok', 'Esprit', 'Patagonia', 'M&S',
              'Industry Average']
    scores = [73, 70, 69, 64, 60, 60, 23]

    colors = [COLORS['hm'] if b == 'H&M' else COLORS['gray'] if b == 'Industry Average'
              else COLORS['blue'] for b in brands]
    alphas = [1.0 if b == 'H&M' else 0.5 if b == 'Industry Average' else 0.7 for b in brands]

    bars = ax.barh(range(len(brands)), scores, color=colors, edgecolor='white')
    for bar, alpha in zip(bars, alphas):
        bar.set_alpha(alpha)

    ax.set_yticks(range(len(brands)))
    ax.set_yticklabels(brands, fontsize=10)
    ax.set_xlabel('FTI Score (%)')
    ax.set_title('Figure 13: Fashion Transparency Index 2020 - Top Scorers',
                 fontweight='bold')
    ax.invert_yaxis()

    for i, v in enumerate(scores):
        ax.text(v + 1, i, f'{v}%', va='center', fontsize=10,
                fontweight='bold' if brands[i] == 'H&M' else 'normal')

    # Source annotation
    ax.text(0.98, 0.02, 'Source: Fashion Revolution / FashionUnited (2020)\n250 brands assessed',
            transform=ax.transAxes, fontsize=7, ha='right', fontstyle='italic', color='gray')

    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig13_fti_comparison_2020.png')
    fig.savefig(FIG_DIR / 'fig13_fti_comparison_2020.pdf')
    plt.close()
    print("  Saved: fig13_fti_comparison_2020")


def fig14_fti_comparison_2023():
    """Figure 14: FTI 2023 top scorers."""
    fig, ax = plt.subplots(figsize=(10, 5))

    brands = ['OVS', 'Gucci', 'Kmart AU', 'H&M', 'Industry Average', 'Bottom 18 brands']
    scores = [83, 80, 76, 71, 26, 0]

    colors = [COLORS['hm'] if b == 'H&M'
              else COLORS['gray'] if b in ['Industry Average', 'Bottom 18 brands']
              else COLORS['teal'] for b in brands]

    bars = ax.barh(range(len(brands)), scores, color=colors, alpha=0.8, edgecolor='white')
    ax.set_yticks(range(len(brands)))
    ax.set_yticklabels(brands, fontsize=10)
    ax.set_xlabel('FTI Score (%)')
    ax.set_title('Figure 14: Fashion Transparency Index 2023 - Key Comparisons',
                 fontweight='bold')
    ax.invert_yaxis()

    for i, v in enumerate(scores):
        label = f'{v}%' if v > 0 else '0% (18 brands)'
        ax.text(max(v, 1) + 1, i, label, va='center', fontsize=10,
                fontweight='bold' if brands[i] == 'H&M' else 'normal')

    ax.text(0.98, 0.02, 'Source: Fashion Revolution (2023)\n250 brands assessed, avg 26%',
            transform=ax.transAxes, fontsize=7, ha='right', fontstyle='italic', color='gray')

    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig14_fti_comparison_2023.png')
    fig.savefig(FIG_DIR / 'fig14_fti_comparison_2023.pdf')
    plt.close()
    print("  Saved: fig14_fti_comparison_2023")


def table5_fti_summary():
    """Table 5: H&M FTI scores with verified sources."""
    data = {
        'Year': [2020, 2021, 2022, 2023, 2024, 2025],
        'Edition': ['FTI', 'FTI', 'FTI', 'FTI', 'What Fuels Fashion', 'What Fuels Fashion'],
        'H&M Score (%)': [73, 61, 66, 71, 61, 71],
        'H&M Rank': ['1st', '4th-5th', 'Top tier', 'Top tier', '3rd of 250', '1st of 200'],
        'Highest Score (%)': [73, 64, 78, 83, 75, 71],
        'Top Scorer': ['H&M', 'Adidas/Patagonia', 'OVS', 'OVS', 'Puma', 'H&M'],
        'Industry Average (%)': [23, np.nan, 24, 26, np.nan, 14],
        'Brands Assessed': [250, 250, 250, 250, 250, 200],
        'Source': [
            'FashionUnited (2020)',
            'H&M Group press release',
            'BCome (2022)',
            'Fashion Revolution (2023)',
            'H&M Group press; Fashion Revolution WFF 2024',
            'H&M Group press; Fashion Revolution WFF 2025',
        ]
    }

    fti_df = pd.DataFrame(data)
    fti_df.to_csv(TABLE_DIR / 'table5_fti_summary.csv', index=False)
    fti_df.to_excel(TABLE_DIR / 'table5_fti_summary.xlsx', index=False)
    print("  Saved: table5_fti_summary")
    print(fti_df.to_string(index=False))
    return fti_df


def main():
    print("=" * 70)
    print("FASHION TRANSPARENCY INDEX ANALYSIS (VERIFIED DATA)")
    print("=" * 70)

    print("\n--- Generating Figures ---")
    fig12_hm_fti_trajectory()
    fig13_fti_comparison_2020()
    fig14_fti_comparison_2023()

    print("\n--- Generating Tables ---")
    table5_fti_summary()

    print("\n" + "=" * 70)
    print("Script 03 complete. All scores verified from published sources.")
    print("=" * 70)


if __name__ == "__main__":
    main()
