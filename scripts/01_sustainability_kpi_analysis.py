"""
Script 01: H&M Group Sustainability KPI Longitudinal Analysis (2019-2024)
=========================================================================
Dissertation: Supply Chain Digitisation in the Fashion Industry - H&M Group
Student: Tanvir Ahmed (24073261), University of Hertfordshire

All data extracted from verified H&M Group public reports:
- H&M Group Annual & Sustainability Reports (2019-2024)
- H&M Group Sustainability Progress Reports (2023-2024)
- Available at: https://hmgroup.com/investors/reports/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from scipy import stats
from pathlib import Path

# ─── Configuration ──────────────────────────────────────────────────────────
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
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'axes.spines.top': False,
    'axes.spines.right': False,
})

COLORS = {
    'primary': '#1a1a2e',
    'blue': '#1d3557',
    'light_blue': '#457b9d',
    'green': '#2d6a4f',
    'orange': '#e76f51',
    'red': '#e63946',
    'gold': '#d4a373',
    'teal': '#2a9d8f',
}


def load_data():
    df = pd.read_csv(DATA_DIR / "hm_sustainability_kpis.csv")
    print(f"Loaded {len(df)} years of verified KPI data ({df['year'].min()}-{df['year'].max()})")
    return df


def fig1_financial_performance(df):
    """Figure 1: H&M Group Financial Performance (2019-2024)."""
    fig, ax1 = plt.subplots(figsize=(10, 6))

    years = df['year'].values
    sales = df['net_sales_sek_m'].values / 1000  # Convert to billions

    ax1.bar(years, sales, color=COLORS['blue'], alpha=0.7, width=0.5,
            label='Net Sales (SEK bn)', edgecolor='white')
    for i, v in enumerate(sales):
        ax1.text(years[i], v + 2, f'{v:.0f}', ha='center', va='bottom', fontsize=9)

    ax1.set_xlabel('Financial Year')
    ax1.set_ylabel('Net Sales (SEK billion)', color=COLORS['blue'])
    ax1.tick_params(axis='y', labelcolor=COLORS['blue'])

    ax2 = ax1.twinx()
    margin = df['operating_margin_pct'].values
    ax2.plot(years, margin, 'o-', color=COLORS['red'], linewidth=2.5,
             markersize=8, markeredgecolor='white', label='Operating Margin (%)')
    ax2.set_ylabel('Operating Margin (%)', color=COLORS['red'])
    ax2.tick_params(axis='y', labelcolor=COLORS['red'])
    ax2.set_ylim(0, 10)

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='lower right', framealpha=0.9)

    ax1.set_title('Figure 1: H&M Group Financial Performance (2019-2024)',
                  fontweight='bold')
    ax1.set_xticks(years)

    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig1_financial_performance.png')
    fig.savefig(FIG_DIR / 'fig1_financial_performance.pdf')
    plt.close()
    print("  Saved: fig1_financial_performance")


def fig2_store_employee_trends(df):
    """Figure 2: Store network and workforce evolution."""
    fig, ax1 = plt.subplots(figsize=(10, 6))

    years = df['year'].values
    stores = df['total_stores'].values

    ax1.plot(years, stores, 'o-', color=COLORS['blue'], linewidth=2.5,
             markersize=8, markeredgecolor='white', label='Total Stores')
    for i, v in enumerate(stores):
        ax1.text(years[i], v + 40, f'{v:,}', ha='center', fontsize=9)

    ax1.set_xlabel('Year')
    ax1.set_ylabel('Number of Stores', color=COLORS['blue'])
    ax1.tick_params(axis='y', labelcolor=COLORS['blue'])

    ax2 = ax1.twinx()
    employees = df['avg_employees_fte'].values / 1000
    ax2.plot(years, employees, 's-', color=COLORS['green'], linewidth=2.5,
             markersize=8, markeredgecolor='white', label='Avg Employees (thousands)')
    ax2.set_ylabel('Average Employees (thousands)', color=COLORS['green'])
    ax2.tick_params(axis='y', labelcolor=COLORS['green'])

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper right', framealpha=0.9)

    ax1.set_title('Figure 2: H&M Group Store Network and Workforce (2019-2024)',
                  fontweight='bold')
    ax1.set_xticks(years)

    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig2_store_employee_trends.png')
    fig.savefig(FIG_DIR / 'fig2_store_employee_trends.pdf')
    plt.close()
    print("  Saved: fig2_store_employee_trends")


def fig3_ghg_emissions(df):
    """Figure 3: GHG Emissions Trajectory (Scope 1&2 and Scope 3)."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # Panel A: Scope 1&2
    ax = axes[0]
    mask12 = df['scope1_2_tCO2e_market'].notna()
    years12 = df.loc[mask12, 'year'].values
    scope12 = df.loc[mask12, 'scope1_2_tCO2e_market'].values / 1000  # to ktCO2e

    ax.bar(years12, scope12, color=COLORS['red'], alpha=0.7, width=0.5, edgecolor='white')
    for i, v in enumerate(scope12):
        ax.text(years12[i], v + 1, f'{v:.1f}', ha='center', fontsize=9)

    ax.set_xlabel('Year')
    ax.set_ylabel('Scope 1 & 2 Emissions (ktCO2e, market-based)')
    ax.set_title('(a) Scope 1 & 2 Emissions', fontweight='bold')
    ax.set_xticks(years12)

    # Panel B: Scope 3
    ax = axes[1]
    mask3 = df['scope3_tCO2e_excl_use'].notna()
    years3 = df.loc[mask3, 'year'].values
    scope3 = df.loc[mask3, 'scope3_tCO2e_excl_use'].values / 1000000  # to MtCO2e

    bars = ax.bar(years3, scope3, color=COLORS['orange'], alpha=0.7, width=0.5, edgecolor='white')
    for i, v in enumerate(scope3):
        ax.text(years3[i], v + 0.1, f'{v:.1f}', ha='center', fontsize=9)

    # Add SBTi target line
    target_2030 = 9.115 * (1 - 0.56)  # 56% reduction from 2019 baseline
    ax.axhline(y=target_2030, color='black', linestyle='--', alpha=0.5, linewidth=1.5)
    ax.text(2024.3, target_2030 + 0.1, f'2030 SBTi Target\n({target_2030:.1f} Mt)', fontsize=8, fontstyle='italic')

    ax.set_xlabel('Year')
    ax.set_ylabel('Scope 3 Emissions (MtCO2e, excl. use-phase)')
    ax.set_title('(b) Scope 3 Emissions vs SBTi Target', fontweight='bold')
    ax.set_xticks(years3)

    fig.suptitle('Figure 3: H&M Group GHG Emissions Trajectory', fontweight='bold', fontsize=13, y=1.03)
    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig3_ghg_emissions.png')
    fig.savefig(FIG_DIR / 'fig3_ghg_emissions.pdf')
    plt.close()
    print("  Saved: fig3_ghg_emissions")


def fig4_materials_sustainability(df):
    """Figure 4: Sustainable materials and renewable energy progress."""
    fig, ax = plt.subplots(figsize=(10, 6))

    years = df['year'].values
    materials = df['recycled_sustainably_sourced_materials_pct'].values

    ax.bar(years, materials, color=COLORS['green'], alpha=0.7, width=0.5, edgecolor='white',
           label='Recycled/Sustainably Sourced Materials (%)')
    for i, v in enumerate(materials):
        if not np.isnan(v):
            ax.text(years[i], v + 1, f'{v:.0f}%', ha='center', fontsize=10, fontweight='bold')

    # Add 2030 target line
    ax.axhline(y=100, color='black', linestyle='--', alpha=0.4, linewidth=1.5)
    ax.text(2024.3, 101, '2030 Target: 100%', fontsize=9, fontstyle='italic')

    # Recycled-only overlay
    mask = df['recycled_materials_pct'].notna()
    if mask.any():
        ax.bar(df.loc[mask, 'year'].values, df.loc[mask, 'recycled_materials_pct'].values,
               color=COLORS['teal'], alpha=0.6, width=0.3, edgecolor='white',
               label='Recycled Materials Only (%)')

    ax.set_xlabel('Year')
    ax.set_ylabel('Percentage (%)')
    ax.set_title('Figure 4: H&M Group Sustainable Materials Progress (2019-2024)',
                 fontweight='bold')
    ax.set_xticks(years)
    ax.set_ylim(0, 110)
    ax.legend(loc='upper left', framealpha=0.9)

    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig4_materials_sustainability.png')
    fig.savefig(FIG_DIR / 'fig4_materials_sustainability.pdf')
    plt.close()
    print("  Saved: fig4_materials_sustainability")


def fig5_scope3_breakdown():
    """Figure 5: Scope 3 emissions breakdown by category (2024) - from Sustainability Report p10."""
    categories = [
        'Fabric production',
        'Use of sold products',
        'Raw materials',
        'Other expenditure',
        'Garment manufacturing',
        'Transport',
        'Non-garment goods',
        'Packaging',
        'End-of-life sold products',
        'Other',
    ]
    # Real data from H&M Sustainability Progress Report 2024 page 10
    percentages = [44, 20, 14, 6, 5, 3, 4, 1, 1, 2]
    values_2024_tCO2e = [3872000, 1774000, 1222000, 561000, 453000, 305000, 360000, 110000, 66000, 160000]

    colors = ['#264653', '#2a9d8f', '#e9c46a', '#f4a261', '#e76f51',
              '#457b9d', '#6d6875', '#b5838d', '#d4a373', '#cccccc']

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Panel A: Pie chart
    ax = axes[0]
    wedges, texts, autotexts = ax.pie(
        percentages, labels=None, autopct='%1.0f%%',
        colors=colors, startangle=90, pctdistance=0.8)
    for autotext in autotexts:
        autotext.set_fontsize(8)
    ax.set_title('(a) Scope 3 Emissions by Category (%)', fontweight='bold')
    ax.legend(categories, loc='center left', bbox_to_anchor=(-0.3, 0.5), fontsize=8)

    # Panel B: Horizontal bar
    ax = axes[1]
    y_pos = range(len(categories))
    values_kt = [v / 1000 for v in values_2024_tCO2e]
    bars = ax.barh(y_pos, values_kt, color=colors, alpha=0.8, edgecolor='white')
    ax.set_yticks(y_pos)
    ax.set_yticklabels(categories, fontsize=9)
    ax.set_xlabel('Emissions (ktCO2e)')
    ax.set_title('(b) Scope 3 Emissions by Category (ktCO2e)', fontweight='bold')
    ax.invert_yaxis()

    for i, v in enumerate(values_kt):
        ax.text(v + 30, i, f'{v:,.0f}', va='center', fontsize=8)

    fig.suptitle('Figure 5: H&M Group Scope 3 GHG Emissions Breakdown (2024)',
                 fontweight='bold', fontsize=13, y=1.03)
    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig5_scope3_breakdown.png')
    fig.savefig(FIG_DIR / 'fig5_scope3_breakdown.pdf')
    plt.close()
    print("  Saved: fig5_scope3_breakdown")


def fig6_digitisation_timeline():
    """Figure 6: H&M digitisation technology adoption timeline."""
    timeline = pd.read_csv(DATA_DIR / "hm_digitisation_timeline.csv")

    tech_colors = {
        'Transparency': COLORS['blue'],
        'RFID/IoT': COLORS['orange'],
        'Digital Platform': COLORS['light_blue'],
        'AI/ML': COLORS['green'],
        'Blockchain': COLORS['red'],
        'Blockchain/DPP': COLORS['red'],
        'Digital Assessment': COLORS['gold'],
        'Innovation': COLORS['primary'],
        'IoT': COLORS['orange'],
        'Traceability': COLORS['teal'],
    }

    fig, ax = plt.subplots(figsize=(14, 8))

    years = sorted(timeline['year'].unique())
    for i, (_, row) in enumerate(timeline.iterrows()):
        y_pos = i * 1.0
        color = tech_colors.get(row['technology_category'], 'gray')
        ax.scatter(row['year'], y_pos, s=150, c=color, zorder=5,
                   edgecolors='white', linewidth=2)
        ax.annotate(row['initiative'],
                    xy=(row['year'], y_pos),
                    xytext=(12, 0),
                    textcoords='offset points',
                    fontsize=8, va='center',
                    bbox=dict(boxstyle='round,pad=0.3', facecolor=color, alpha=0.12))

    for year in years:
        ax.axvline(x=year, color='lightgray', linestyle=':', alpha=0.5, zorder=0)

    unique_cats = timeline['technology_category'].unique()
    legend_elements = [plt.scatter([], [], c=tech_colors.get(cat, 'gray'), s=80,
                                   label=cat, edgecolors='white')
                       for cat in unique_cats]
    ax.legend(handles=legend_elements, loc='lower right', framealpha=0.9,
              title='Technology Category', title_fontsize=10, fontsize=8)

    ax.set_xlabel('Year')
    ax.set_yticks([])
    ax.set_title('Figure 6: H&M Group Supply Chain Digitisation Timeline (2013-2024)',
                 fontweight='bold', fontsize=13)
    ax.set_xlim(2012, 2025.5)

    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig6_digitisation_timeline.png')
    fig.savefig(FIG_DIR / 'fig6_digitisation_timeline.pdf')
    plt.close()
    print("  Saved: fig6_digitisation_timeline")


def table1_descriptive_statistics(df):
    """Table 1: Descriptive statistics of verified KPIs."""
    metrics = {
        'Net Sales (SEK m)': 'net_sales_sek_m',
        'Operating Margin (%)': 'operating_margin_pct',
        'Total Stores': 'total_stores',
        'Avg Employees (FTE)': 'avg_employees_fte',
        'Recycled/Sustainable Materials (%)': 'recycled_sustainably_sourced_materials_pct',
    }

    stats_data = []
    for label, col in metrics.items():
        values = df[col].dropna()
        stats_data.append({
            'Metric': label,
            'N': len(values),
            'Min': f'{values.min():,.0f}',
            'Max': f'{values.max():,.0f}',
            'Mean': f'{values.mean():,.1f}',
            'Std Dev': f'{values.std():,.1f}',
            'First Year Value': f'{values.iloc[0]:,.0f}',
            'Last Year Value': f'{values.iloc[-1]:,.0f}',
        })

    stats_df = pd.DataFrame(stats_data)
    stats_df.to_csv(TABLE_DIR / 'table1_descriptive_statistics.csv', index=False)
    stats_df.to_excel(TABLE_DIR / 'table1_descriptive_statistics.xlsx', index=False)
    print("  Saved: table1_descriptive_statistics")
    print(stats_df.to_string(index=False))
    return stats_df


def table2_emissions_summary(df):
    """Table 2: GHG emissions summary with verified data."""
    rows = []
    for _, row in df.iterrows():
        rows.append({
            'Year': int(row['year']),
            'Net Sales (SEK bn)': round(row['net_sales_sek_m'] / 1000, 1),
            'Scope 1&2 (tCO2e)': f"{int(row['scope1_2_tCO2e_market']):,}" if pd.notna(row['scope1_2_tCO2e_market']) else 'N/R',
            'Scope 3 excl use (tCO2e)': f"{int(row['scope3_tCO2e_excl_use']):,}" if pd.notna(row['scope3_tCO2e_excl_use']) else 'N/R',
            'Scope 3 Reduction vs 2019 (%)': f"{row['scope3_reduction_vs_2019_pct']:.0f}%" if pd.notna(row['scope3_reduction_vs_2019_pct']) else 'Baseline' if row['year'] == 2019 else 'N/R',
            'Renewable Electricity (%)': f"{row['renewable_electricity_pct']:.0f}" if pd.notna(row['renewable_electricity_pct']) else 'N/R',
            'Recycled/Sust Materials (%)': f"{row['recycled_sustainably_sourced_materials_pct']:.0f}" if pd.notna(row['recycled_sustainably_sourced_materials_pct']) else 'N/R',
        })

    em_df = pd.DataFrame(rows)
    em_df.to_csv(TABLE_DIR / 'table2_emissions_summary.csv', index=False)
    em_df.to_excel(TABLE_DIR / 'table2_emissions_summary.xlsx', index=False)
    print("  Saved: table2_emissions_summary")
    print(em_df.to_string(index=False))
    return em_df


def main():
    print("=" * 70)
    print("H&M GROUP SUSTAINABILITY KPI ANALYSIS (VERIFIED DATA)")
    print("=" * 70)

    df = load_data()

    print("\n--- Generating Figures ---")
    fig1_financial_performance(df)
    fig2_store_employee_trends(df)
    fig3_ghg_emissions(df)
    fig4_materials_sustainability(df)
    fig5_scope3_breakdown()
    fig6_digitisation_timeline()

    print("\n--- Generating Tables ---")
    table1_descriptive_statistics(df)
    print()
    table2_emissions_summary(df)

    print("\n" + "=" * 70)
    print("Script 01 complete. All outputs verified from H&M public reports.")
    print("=" * 70)


if __name__ == "__main__":
    main()
