"""
Script 02: H&M Supplier Geographic Analysis (REAL DATA)
========================================================
Dissertation: Supply Chain Digitisation in the Fashion Industry - H&M Group
Student: Tanvir Ahmed (24073261), University of Hertfordshire

Data Source: H&M Group Public Supplier List (February 2026 V2)
Downloaded from: https://hmgroup.com/sustainability/leading-the-change/transparency/supply-chain/
Format: Excel (.xlsx), 1,455 factory records across 32 countries
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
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
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'axes.spines.top': False,
    'axes.spines.right': False,
})

REGION_MAP = {
    'China': 'East Asia', 'Korea': 'East Asia', 'Taiwan Region': 'East Asia',
    'Bangladesh': 'South Asia', 'India': 'South Asia', 'Pakistan': 'South Asia', 'Sri Lanka': 'South Asia',
    'Vietnam': 'Southeast Asia', 'Cambodia': 'Southeast Asia', 'Indonesia': 'Southeast Asia',
    'Myanmar': 'Southeast Asia',
    'Türkiye': 'Europe', 'Portugal': 'Europe', 'Italy': 'Europe', 'Romania': 'Europe',
    'Spain': 'Europe', 'Bulgaria': 'Europe', 'Great Britain': 'Europe', 'Czech Republic': 'Europe',
    'Sweden': 'Europe', 'Germany': 'Europe', 'Poland': 'Europe', 'Denmark': 'Europe',
    'Croatia': 'Europe', 'Lithuania': 'Europe', 'Serbia, Republic of': 'Europe',
    'Morocco': 'North Africa', 'Egypt': 'North Africa', 'Tunisia': 'North Africa',
    'Brazil': 'Americas', 'Honduras': 'Americas', 'Canada': 'Americas',
}

REGION_COLORS = {
    'East Asia': '#457b9d',
    'South Asia': '#e63946',
    'Southeast Asia': '#2a9d8f',
    'Europe': '#264653',
    'North Africa': '#f4a261',
    'Americas': '#6d6875',
}


def load_supplier_data():
    df = pd.read_excel(DATA_DIR / "HM_Group_Supplier_List_Feb2026.xlsx", sheet_name='SUPPLIER LIST')
    df['Region'] = df['Country'].map(REGION_MAP).fillna('Other')
    print(f"Loaded REAL supplier data: {len(df)} factories across {df['Country'].nunique()} countries")
    return df


def fig7_factories_by_country(df):
    """Figure 7: Top 15 supplier countries by factory count."""
    fig, ax = plt.subplots(figsize=(12, 7))

    country_counts = df['Country'].value_counts().head(15)
    colors = [REGION_COLORS.get(REGION_MAP.get(c, 'Other'), '#cccccc') for c in country_counts.index]

    bars = ax.barh(range(len(country_counts)), country_counts.values,
                   color=colors, alpha=0.8, edgecolor='white')
    ax.set_yticks(range(len(country_counts)))
    ax.set_yticklabels(country_counts.index, fontsize=10)
    ax.invert_yaxis()
    ax.set_xlabel('Number of Factories')
    ax.set_title('Figure 7: H&M Group Supplier Factories by Country (Top 15)',
                 fontweight='bold')

    # Value labels
    total = len(df)
    for i, v in enumerate(country_counts.values):
        ax.text(v + 3, i, f'{v}  ({v/total*100:.1f}%)', va='center', fontsize=9)

    # Region legend
    legend_patches = [mpatches.Patch(color=c, label=r) for r, c in REGION_COLORS.items()]
    ax.legend(handles=legend_patches, loc='lower right', framealpha=0.9, title='Region')

    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig7_factories_by_country.png')
    fig.savefig(FIG_DIR / 'fig7_factories_by_country.pdf')
    plt.close()
    print("  Saved: fig7_factories_by_country")


def fig8_factories_by_region(df):
    """Figure 8: Regional distribution of supplier factories."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    region_counts = df['Region'].value_counts()

    # Panel A: Pie chart
    ax = axes[0]
    colors = [REGION_COLORS.get(r, '#cccccc') for r in region_counts.index]
    wedges, texts, autotexts = ax.pie(
        region_counts.values, labels=None, autopct='%1.1f%%',
        colors=colors, startangle=90, pctdistance=0.8)
    for autotext in autotexts:
        autotext.set_fontsize(9)
    ax.legend(region_counts.index, loc='center left', bbox_to_anchor=(-0.25, 0.5), fontsize=9)
    ax.set_title('(a) Share by Region', fontweight='bold')

    # Panel B: Bar chart with counts
    ax = axes[1]
    bars = ax.bar(range(len(region_counts)), region_counts.values,
                  color=colors, alpha=0.8, edgecolor='white')
    ax.set_xticks(range(len(region_counts)))
    ax.set_xticklabels(region_counts.index, rotation=30, ha='right', fontsize=9)
    ax.set_ylabel('Number of Factories')
    ax.set_title('(b) Factory Count by Region', fontweight='bold')
    for i, v in enumerate(region_counts.values):
        ax.text(i, v + 8, str(v), ha='center', fontsize=10, fontweight='bold')

    fig.suptitle('Figure 8: H&M Supplier Factory Distribution by Region',
                 fontweight='bold', fontsize=13, y=1.03)
    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig8_regional_distribution.png')
    fig.savefig(FIG_DIR / 'fig8_regional_distribution.pdf')
    plt.close()
    print("  Saved: fig8_regional_distribution")


def fig9_factory_type_analysis(df):
    """Figure 9: Factory types and product categories."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # Panel A: Factory type (simplified)
    ax = axes[0]
    def simplify_type(t):
        if 'Manufacturing' in str(t) and 'Processing' in str(t):
            return 'Manufacturing + Processing'
        elif 'Manufacturing' in str(t):
            return 'Manufacturing'
        elif 'Processing' in str(t):
            return 'Processing'
        elif 'Component' in str(t):
            return 'Component'
        return 'Other'

    df['Factory_Type_Simple'] = df['Factory Type'].apply(simplify_type)
    type_counts = df['Factory_Type_Simple'].value_counts()

    colors_type = ['#264653', '#2a9d8f', '#e9c46a', '#e76f51', '#457b9d']
    ax.pie(type_counts.values, labels=type_counts.index, autopct='%1.1f%%',
           colors=colors_type[:len(type_counts)], startangle=90, pctdistance=0.8)
    ax.set_title('(a) Factory Types', fontweight='bold')

    # Panel B: Relationship duration
    ax = axes[1]
    duration = df['No of Years With H&M'].value_counts()
    order = ['>10 Years', '6-10 Years', '3-6 Years', '<3 Years']
    duration = duration.reindex(order).dropna()
    colors_dur = ['#264653', '#2a9d8f', '#e9c46a', '#e76f51']

    bars = ax.bar(range(len(duration)), duration.values,
                  color=colors_dur[:len(duration)], alpha=0.8, edgecolor='white')
    ax.set_xticks(range(len(duration)))
    ax.set_xticklabels(duration.index, fontsize=10)
    ax.set_ylabel('Number of Factories')
    ax.set_title('(b) Supplier Relationship Duration', fontweight='bold')
    for i, v in enumerate(duration.values):
        ax.text(i, v + 8, f'{v}\n({v/len(df)*100:.1f}%)', ha='center', fontsize=9)

    fig.suptitle('Figure 9: H&M Supplier Factory Characteristics',
                 fontweight='bold', fontsize=13, y=1.03)
    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig9_factory_characteristics.png')
    fig.savefig(FIG_DIR / 'fig9_factory_characteristics.pdf')
    plt.close()
    print("  Saved: fig9_factory_characteristics")


def fig10_worker_size_distribution(df):
    """Figure 10: Factory size distribution by worker count."""
    fig, ax = plt.subplots(figsize=(10, 6))

    worker_order = ['1-500 Workers', '501-1000 Workers', '1001-2000 Workers',
                    '2001-4000 workers', '2001-4000 Workers', '>4001 workers', '>4000 Workers']
    # Combine duplicates
    df['Worker_Range'] = df['Number Of Workers'].replace({
        '2001-4000 Workers': '2001-4000 workers',
        '>4000 Workers': '>4001 workers'
    })
    clean_order = ['1-500 Workers', '501-1000 Workers', '1001-2000 Workers',
                   '2001-4000 workers', '>4001 workers']
    clean_labels = ['1-500', '501-1,000', '1,001-2,000', '2,001-4,000', '>4,000']

    worker_counts = df['Worker_Range'].value_counts().reindex(clean_order).dropna()

    colors = ['#a8dadc', '#457b9d', '#1d3557', '#e76f51', '#e63946']
    bars = ax.bar(range(len(worker_counts)), worker_counts.values,
                  color=colors[:len(worker_counts)], alpha=0.8, edgecolor='white')

    ax.set_xticks(range(len(worker_counts)))
    ax.set_xticklabels(clean_labels, fontsize=10)
    ax.set_xlabel('Number of Workers per Factory')
    ax.set_ylabel('Number of Factories')
    ax.set_title('Figure 10: H&M Supplier Factory Size Distribution',
                 fontweight='bold')

    for i, v in enumerate(worker_counts.values):
        ax.text(i, v + 10, f'{v}\n({v/len(df)*100:.1f}%)', ha='center', fontsize=9)

    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig10_worker_distribution.png')
    fig.savefig(FIG_DIR / 'fig10_worker_distribution.pdf')
    plt.close()
    print("  Saved: fig10_worker_distribution")


def fig11_trade_unions(df):
    """Figure 11: Trade union presence across supplier factories."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # Panel A: Overall
    ax = axes[0]
    union_counts = df['Trade Unions Exists'].value_counts()
    colors_union = {'Yes': '#2a9d8f', 'No': '#e63946', 'Data Not Available': '#cccccc'}
    cols = [colors_union.get(k, '#cccccc') for k in union_counts.index]
    ax.pie(union_counts.values, labels=union_counts.index, autopct='%1.1f%%',
           colors=cols, startangle=90)
    ax.set_title('(a) Overall Trade Union Presence', fontweight='bold')

    # Panel B: By top countries
    ax = axes[1]
    top_countries = df['Country'].value_counts().head(8).index
    union_by_country = df[df['Country'].isin(top_countries)].groupby('Country')['Trade Unions Exists'].apply(
        lambda x: (x == 'Yes').sum() / len(x) * 100
    ).sort_values(ascending=True)

    bars = ax.barh(range(len(union_by_country)), union_by_country.values,
                   color='#2a9d8f', alpha=0.7, edgecolor='white')
    ax.set_yticks(range(len(union_by_country)))
    ax.set_yticklabels(union_by_country.index, fontsize=10)
    ax.set_xlabel('Factories with Trade Unions (%)')
    ax.set_title('(b) Trade Union Presence by Country', fontweight='bold')

    for i, v in enumerate(union_by_country.values):
        ax.text(v + 0.5, i, f'{v:.1f}%', va='center', fontsize=9)

    fig.suptitle('Figure 11: Trade Union Presence in H&M Supplier Factories',
                 fontweight='bold', fontsize=13, y=1.03)
    plt.tight_layout()
    fig.savefig(FIG_DIR / 'fig11_trade_unions.png')
    fig.savefig(FIG_DIR / 'fig11_trade_unions.pdf')
    plt.close()
    print("  Saved: fig11_trade_unions")


def table3_country_profile(df):
    """Table 3: Country-level supplier profile."""
    country_stats = df.groupby('Country').agg(
        Factories=('Country', 'count'),
        Regions=('Region', 'first'),
    ).sort_values('Factories', ascending=False)

    country_stats['% of Total'] = (country_stats['Factories'] / len(df) * 100).round(1)
    country_stats['Cumulative %'] = country_stats['% of Total'].cumsum().round(1)

    country_stats.to_csv(TABLE_DIR / 'table3_country_supplier_profile.csv')
    country_stats.to_excel(TABLE_DIR / 'table3_country_supplier_profile.xlsx')
    print("  Saved: table3_country_supplier_profile")
    print(country_stats.head(15).to_string())
    return country_stats


def table4_concentration_metrics(df):
    """Table 4: Supply chain concentration metrics."""
    country_counts = df['Country'].value_counts()
    total = country_counts.sum()
    shares = country_counts / total

    hhi = (shares ** 2).sum() * 10000
    cr3 = shares.head(3).sum() * 100
    cr5 = shares.head(5).sum() * 100
    cr10 = shares.head(10).sum() * 100

    results = {
        'Metric': ['Total Factories', 'Total Countries', 'HHI (Herfindahl-Hirschman Index)',
                    'CR3 (%)', 'CR5 (%)', 'CR10 (%)',
                    'Top Country', 'Top Country Share (%)'],
        'Value': [total, len(country_counts), round(hhi, 1),
                  round(cr3, 1), round(cr5, 1), round(cr10, 1),
                  country_counts.index[0], round(shares.iloc[0] * 100, 1)]
    }

    conc_df = pd.DataFrame(results)
    conc_df.to_csv(TABLE_DIR / 'table4_concentration_metrics.csv', index=False)
    conc_df.to_excel(TABLE_DIR / 'table4_concentration_metrics.xlsx', index=False)
    print("  Saved: table4_concentration_metrics")
    print(conc_df.to_string(index=False))
    return conc_df


def main():
    print("=" * 70)
    print("H&M SUPPLIER GEOGRAPHIC ANALYSIS (REAL DATA)")
    print("=" * 70)

    df = load_supplier_data()

    print("\n--- Generating Figures ---")
    fig7_factories_by_country(df)
    fig8_factories_by_region(df)
    fig9_factory_type_analysis(df)
    fig10_worker_size_distribution(df)
    fig11_trade_unions(df)

    print("\n--- Generating Tables ---")
    table3_country_profile(df)
    print()
    table4_concentration_metrics(df)

    print("\n" + "=" * 70)
    print("Script 02 complete. All data from real H&M Supplier List.")
    print("=" * 70)


if __name__ == "__main__":
    main()
