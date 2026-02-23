"""
run_data_collection.py
Master script to collect all live data sources.

Run from repo root:
    python K-12-Sales-Toolkit/data/run_data_collection.py
"""
import sys
import os

# Add src to path
src_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")
sys.path.insert(0, src_dir)
# Also handle running from repo root
sys.path.append(os.path.join(os.getcwd(), "K-12-Sales-Toolkit", "src"))

from data_fetchers import (
    fetch_caaspp_data,
    fetch_frpm_data,
    fetch_esser_grants,
    scrape_la_metro_districts,
    fetch_cde_admin_directory,
)

# Resolve output directories relative to the K-12-Sales-Toolkit folder
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROCESSED = os.path.join(BASE, "data", "processed")


def main():
    print("=" * 60)
    print("K-12 Sales Toolkit — Data Collection")
    print("=" * 60)

    print("\n[1/5] CAASPP ELA Proficiency Data")
    try:
        df = fetch_caaspp_data(year=2025, output_dir=PROCESSED)
        print(f"  -> {df['district_name'].nunique()} districts\n")
    except Exception as e:
        print(f"  ERROR: {e}\n")

    print("[2/5] CDE FRPM (Enrollment + Poverty)")
    try:
        df = fetch_frpm_data(year=2025, output_dir=PROCESSED)
        print(f"  -> {len(df)} rows\n")
    except Exception as e:
        print(f"  ERROR: {e}\n")

    print("[3/5] ESSER Grants (USASpending.gov)")
    try:
        df = fetch_esser_grants(output_dir=PROCESSED)
        print(f"  -> {len(df)} records\n")
    except Exception as e:
        print(f"  ERROR: {e}\n")

    print("[4/5] LA Metro District Profiles (Ed-Data.org)")
    try:
        df = scrape_la_metro_districts(output_dir=PROCESSED)
        print(f"  -> {len(df)} districts\n")
    except Exception as e:
        print(f"  ERROR: {e}\n")

    print("[5/5] CDE Administrator Directory")
    try:
        df = fetch_cde_admin_directory(output_dir=PROCESSED)
        print(f"  -> {len(df)} administrators\n")
    except Exception as e:
        print(f"  ERROR: {e}\n")

    print("=" * 60)
    print("Data collection complete.")
    print(f"Output: {PROCESSED}")
    print("=" * 60)


if __name__ == "__main__":
    main()
