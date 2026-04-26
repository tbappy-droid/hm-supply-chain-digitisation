"""
Master Pipeline: Run All H&M Supply Chain Digitisation Analyses
================================================================
Dissertation: Supply Chain Digitisation in the Fashion Industry - H&M Group
Student: Tanvir Ahmed (24073261), University of Hertfordshire

Run this script to execute the entire data analysis pipeline:
    python scripts/00_run_all_analyses.py

Prerequisites:
    pip install -r requirements.txt

Output:
    - output/figures/ : 16 publication-quality figures (PNG + PDF)
    - output/tables/  : 7 statistical tables (CSV + Excel)
"""

import sys
import time
from pathlib import Path

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).resolve().parent))


def run_pipeline():
    start = time.time()

    print("\n" + "=" * 70)
    print("  H&M SUPPLY CHAIN DIGITISATION - FULL DATA ANALYSIS PIPELINE")
    print("  Dissertation: Tanvir Ahmed (24073261)")
    print("  University of Hertfordshire, MSc Final Project")
    print("=" * 70)

    # Script 1: Sustainability KPI Analysis
    print("\n\n[1/3] SUSTAINABILITY KPI ANALYSIS")
    print("-" * 50)
    from scripts import __init__  # noqa
    import importlib

    import scripts.a01_sustainability_kpi_analysis as s1
    importlib.reload(s1)
    s1.main()

    # Script 2: Supplier Geographic Analysis
    print("\n\n[2/3] SUPPLIER GEOGRAPHIC ANALYSIS")
    print("-" * 50)
    import scripts.a02_supplier_geographic_analysis as s2
    importlib.reload(s2)
    s2.main()

    # Script 3: Transparency Comparative Analysis
    print("\n\n[3/3] TRANSPARENCY COMPARATIVE ANALYSIS")
    print("-" * 50)
    import scripts.a03_transparency_comparative_analysis as s3
    importlib.reload(s3)
    s3.main()

    # Script 4: Text Mining Analysis
    print("\n\n[4/4] TEXT MINING ANALYSIS")
    print("-" * 50)
    import scripts.a04_text_mining_analysis as s4
    importlib.reload(s4)
    s4.main()

    elapsed = time.time() - start
    print("\n\n" + "=" * 70)
    print(f"  PIPELINE COMPLETE - Total time: {elapsed:.1f} seconds")
    print("=" * 70)
    print("\n  Output Summary:")
    print("  ├── output/figures/ : Publication-quality figures (PNG + PDF)")
    print("  └── output/tables/  : Statistical tables (CSV + Excel)")
    print("\n  Next Steps:")
    print("  1. Review figures and tables for your Chapter 4 (Findings)")
    print("  2. Insert figures into your dissertation document")
    print("  3. Reference tables in your Chapter 5 (Discussion)")
    print("  4. Update figure/table numbers to match your report structure")
    print("=" * 70)


if __name__ == "__main__":
    # Simple direct execution
    print("\n" + "=" * 70)
    print("  H&M SUPPLY CHAIN DIGITISATION - FULL DATA ANALYSIS PIPELINE")
    print("=" * 70)

    from pathlib import Path
    import subprocess
    import sys

    scripts_dir = Path(__file__).resolve().parent

    scripts_to_run = [
        ('01_sustainability_kpi_analysis.py', 'SUSTAINABILITY KPI ANALYSIS'),
        ('02_supplier_geographic_analysis.py', 'SUPPLIER GEOGRAPHIC ANALYSIS'),
        ('03_transparency_comparative_analysis.py', 'TRANSPARENCY COMPARATIVE ANALYSIS'),
        ('04_text_mining_analysis.py', 'TEXT MINING ANALYSIS'),
    ]

    for script_name, title in scripts_to_run:
        print(f"\n\n{'=' * 50}")
        print(f"  Running: {title}")
        print(f"{'=' * 50}")
        script_path = scripts_dir / script_name
        result = subprocess.run([sys.executable, str(script_path)],
                                capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("WARNINGS/ERRORS:", result.stderr)

    print("\n\nPIPELINE COMPLETE.")
