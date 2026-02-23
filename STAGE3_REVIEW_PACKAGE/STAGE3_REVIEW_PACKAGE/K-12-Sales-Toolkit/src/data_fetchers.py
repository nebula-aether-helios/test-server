"""
data_fetchers.py
Live data collection from California education public data sources.

Sources:
    - CAASPP (caaspp-elpac.ets.org) -- ELA proficiency scores
    - CDE FRPM (cde.ca.gov) -- enrollment + free/reduced-price meals
    - CDE Public Districts (cde.ca.gov) -- superintendent/admin directory
    - USASpending.gov -- ESSER federal grant awards
    - Ed-Data.org -- district profile enrichment
"""
import pandas as pd
import requests
import zipfile
import io
import os
import time
import logging
from pathlib import Path
from bs4 import BeautifulSoup

log = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# CAASPP ELA Data
# ---------------------------------------------------------------------------

# URL patterns verified 2026-02-22.  Year in URL = school year end
# (e.g. 2025 = 2024-25 school year, 2024 = 2023-24).
_CAASPP_BASE = "https://caaspp-elpac.ets.org/caaspp/researchfiles"

_CAASPP_URLS = {
    2025: {
        "data": f"{_CAASPP_BASE}/sb_ca2025_1_csv_v1.zip",
        "entities": f"{_CAASPP_BASE}/sb_ca2025entities_csv.zip",
    },
    2024: {
        "data": f"{_CAASPP_BASE}/sb_ca2024_1_csv_v1.zip",
        "entities": f"{_CAASPP_BASE}/sb_ca2024entities_csv.zip",
    },
}

# CAASPP CSV uses caret (^) as delimiter.
# Key columns from the research file layout (verified from CDE docs):
#   County_Code, District_Code, School_Code, Filler, Test_Year,
#   Student_Group_ID, Test_Type, Total_Tested_at_Reporting_Level,
#   Total_Tested_with_Scores_at_Reporting_Level, Grade, Test_ID,
#   Students_Enrolled, Students_Tested, Mean_Scale_Score,
#   Percentage_Standard_Exceeded, Percentage_Standard_Met,
#   Percentage_Standard_Met_and_Above, Percentage_Standard_Nearly_Met,
#   Percentage_Standard_Not_Met, Students_with_Scores, ...
# Entities file columns: County_Code, District_Code, School_Code,
#   Filler, Test_Year, Type_ID, County_Name, District_Name,
#   School_Name, Zip_Code


def _download_zip_csv(url: str, raw_dir: str) -> pd.DataFrame:
    """Download a zipped CSV from CAASPP, cache locally, return DataFrame."""
    os.makedirs(raw_dir, exist_ok=True)
    fname = url.rsplit("/", 1)[-1]
    cache_path = os.path.join(raw_dir, fname)

    if os.path.exists(cache_path):
        log.info("Using cached %s", cache_path)
        data = open(cache_path, "rb").read()
    else:
        log.info("Downloading %s ...", url)
        resp = requests.get(url, stream=True, timeout=120)
        resp.raise_for_status()
        data = resp.content
        with open(cache_path, "wb") as f:
            f.write(data)
        log.info("Saved %s (%d bytes)", cache_path, len(data))

    zf = zipfile.ZipFile(io.BytesIO(data))
    csv_names = [n for n in zf.namelist() if n.lower().endswith((".csv", ".txt"))]
    if not csv_names:
        raise ValueError(f"No CSV/TXT file in {fname}")
    return pd.read_csv(
        zf.open(csv_names[0]), sep="^", low_memory=False, encoding="latin-1"
    )


def fetch_caaspp_data(year: int = 2025, output_dir: str = "data/processed") -> pd.DataFrame:
    """
    Download and parse CAASPP ELA proficiency data for CA K-8 districts.

    Downloads the "All Students" research file and the entities file,
    filters to district-level ELA results for grades 3-8,
    and saves a processed CSV.

    Returns a DataFrame with columns:
        county_code, district_code, county_name, district_name,
        grade, students_tested, mean_scale_score,
        percentage_standard_met_and_above, percentage_standard_not_met
    """
    raw_dir = os.path.join(os.path.dirname(output_dir), "raw", "caaspp")
    urls = _CAASPP_URLS.get(year)

    if not urls:
        available = sorted(_CAASPP_URLS.keys(), reverse=True)
        year = available[0]
        urls = _CAASPP_URLS[year]
        log.warning("Year not found, falling back to %d", year)

    try:
        print(f"Fetching CAASPP data for {year-1}-{str(year)[2:]} school year...")
        data_df = _download_zip_csv(urls["data"], raw_dir)

        # The "All Students" file already includes District Name, County Code, etc.
        # Columns: County Code, District Code, District Name, School Code,
        #   School Name, Type ID, ..., Test ID, Student Group ID, Grade, ...
        #   Percentage Standard Met and Above, Percentage Standard Not Met, ...

        # Filter to district-level ELA, grades 3-8, All Students
        data_df["School Code"] = pd.to_numeric(data_df["School Code"], errors="coerce")
        data_df["Grade"] = pd.to_numeric(data_df["Grade"], errors="coerce")
        data_df["Test ID"] = pd.to_numeric(data_df["Test ID"], errors="coerce")
        data_df["Student Group ID"] = pd.to_numeric(data_df["Student Group ID"], errors="coerce")
        data_df["Type ID"] = pd.to_numeric(data_df["Type ID"], errors="coerce")

        mask = (
            (data_df["School Code"] == 0) &       # district summary
            (data_df["Type ID"] == 6) &            # district entity type
            (data_df["Grade"].between(3, 8)) &     # K-8 grades
            (data_df["Test ID"] == 1) &            # ELA
            (data_df["Student Group ID"] == 1)     # All Students
        )
        filtered = data_df[mask].copy()

        # Numeric conversions for score columns
        for c in ["Total Students Tested", "Mean Scale Score",
                   "Percentage Standard Met and Above", "Percentage Standard Not Met"]:
            if c in filtered.columns:
                filtered[c] = pd.to_numeric(filtered[c], errors="coerce")

        # Get county names from entities file
        ent_df = _download_zip_csv(urls["entities"], raw_dir)
        ent_districts = ent_df[pd.to_numeric(ent_df["Type ID"], errors="coerce") == 6].copy()
        ent_districts["County Code"] = pd.to_numeric(ent_districts["County Code"], errors="coerce")
        ent_districts["District Code"] = pd.to_numeric(ent_districts["District Code"], errors="coerce")
        county_lookup = (
            ent_districts[["County Code", "District Code", "County Name"]]
            .drop_duplicates()
        )

        filtered["County Code"] = pd.to_numeric(filtered["County Code"], errors="coerce")
        filtered["District Code"] = pd.to_numeric(filtered["District Code"], errors="coerce")
        filtered = filtered.merge(county_lookup, on=["County Code", "District Code"], how="left")

        # Build clean output
        out_df = pd.DataFrame({
            "county_code": filtered["County Code"],
            "district_code": filtered["District Code"],
            "county_name": filtered["County Name"].str.strip() if "County Name" in filtered.columns else "",
            "district_name": filtered["District Name"].str.strip(),
            "grade": filtered["Grade"].astype(int),
            "students_tested": filtered["Total Students Tested"],
            "mean_scale_score": filtered["Mean Scale Score"],
            "percentage_standard_met_and_above": filtered["Percentage Standard Met and Above"],
            "percentage_standard_not_met": filtered["Percentage Standard Not Met"],
        })
        out_df = out_df.dropna(subset=["district_name"])

        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, f"caaspp_ela_{year}.csv")
        out_df.to_csv(out_path, index=False)

        n_districts = out_df["district_name"].nunique()
        print(f"Saved {len(out_df)} rows ({n_districts} districts) to {out_path}")
        return out_df

    except Exception as e:
        print(f"CAASPP live download failed: {e}. Using fallback mock data.")
        log.exception("CAASPP download failed")
        return _caaspp_fallback(output_dir, year)


def _caaspp_fallback(output_dir: str, year: int) -> pd.DataFrame:
    """Generate realistic mock CAASPP data when download fails."""
    import numpy as np
    np.random.seed(42)

    la_districts = [
        "Los Angeles Unified", "Long Beach Unified", "Pasadena Unified",
        "Glendale Unified", "Burbank Unified", "Compton Unified",
        "Inglewood Unified", "Torrance Unified", "Downey Unified",
        "Santa Monica-Malibu Unified", "Culver City Unified",
        "Beverly Hills Unified", "Montebello Unified", "Paramount Unified",
        "Lynwood Unified", "El Monte City", "Alhambra Unified",
        "Pomona Unified", "Whittier City", "Azusa Unified",
    ]
    other_districts = [f"CA District {i:03d}" for i in range(1, 881)]
    all_districts = la_districts + other_districts

    data = []
    for d in all_districts:
        base_prof = np.random.uniform(25, 70)
        if "Los Angeles Unified" in d:
            base_prof = 38
        for g in [3, 4, 5, 6, 7, 8]:
            pct = max(10, min(90, base_prof + np.random.normal(0, 5)))
            enrollment = 45000 if "Los Angeles Unified" in d else int(np.random.uniform(200, 8000))
            data.append({
                "county_code": "19" if d in la_districts else f"{np.random.randint(1,58):02d}",
                "district_code": f"{hash(d) % 99999:05d}",
                "county_name": "Los Angeles" if d in la_districts else "Other",
                "district_name": d,
                "grade": g,
                "students_tested": enrollment,
                "mean_scale_score": int(2400 + pct * 3),
                "percentage_standard_met_and_above": round(pct, 1),
                "percentage_standard_not_met": round(100 - pct - np.random.uniform(10, 30), 1),
            })

    df = pd.DataFrame(data)
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, f"caaspp_ela_{year}.csv")
    df.to_csv(out_path, index=False)
    print(f"[MOCK] Saved {len(df)} rows ({len(all_districts)} districts) to {out_path}")
    return df


# ---------------------------------------------------------------------------
# CDE Free/Reduced-Price Meals (FRPM) -- enrollment + poverty proxy
# ---------------------------------------------------------------------------

_FRPM_URLS = {
    2025: "https://www.cde.ca.gov/ds/ad/documents/frpm2425.xlsx",
    2024: "https://www.cde.ca.gov/ds/ad/documents/frpm2324.xlsx",
}


def fetch_frpm_data(year: int = 2025, output_dir: str = "data/processed") -> pd.DataFrame:
    """
    Download CDE FRPM data (enrollment + free/reduced meal eligibility).

    Returns DataFrame with columns:
        county_code, district_code, district_name, county_name,
        enrollment, frpm_count, frpm_rate
    """
    raw_dir = os.path.join(os.path.dirname(output_dir), "raw", "cde")
    url = _FRPM_URLS.get(year, _FRPM_URLS[max(_FRPM_URLS.keys())])

    try:
        print(f"Fetching CDE FRPM data ({year})...")
        os.makedirs(raw_dir, exist_ok=True)
        fname = url.rsplit("/", 1)[-1]
        cache_path = os.path.join(raw_dir, fname)

        if not os.path.exists(cache_path):
            resp = requests.get(url, timeout=60)
            resp.raise_for_status()
            with open(cache_path, "wb") as f:
                f.write(resp.content)
            print(f"Downloaded {cache_path}")

        # FRPM XLSX has a header row and district-level data.
        # The "District Name" sheet or first sheet typically has the data.
        df = pd.read_excel(cache_path, sheet_name=0, header=1)
        df.columns = [str(c).strip() for c in df.columns]

        # Identify relevant columns (naming may vary slightly by year)
        col_map = {}
        for c in df.columns:
            cl = c.lower()
            if "county code" in cl:
                col_map[c] = "county_code"
            elif "district code" in cl:
                col_map[c] = "district_code"
            elif "county name" in cl:
                col_map[c] = "county_name"
            elif "district name" in cl:
                col_map[c] = "district_name"
            elif cl in ("enrollment (k-12)", "enrollment", "enrollment (tk-12)"):
                col_map[c] = "enrollment"
            elif "frpm count" in cl or "free meal count" in cl or ("eligible" in cl and "frpm" in cl):
                col_map[c] = "frpm_count"
            elif "frpm" in cl and ("percent" in cl or "rate" in cl):
                col_map[c] = "frpm_rate"

        df = df.rename(columns=col_map)
        available = [v for v in col_map.values() if v in df.columns]
        df = df[available].copy()

        # Keep only district-level rows (not school-level)
        if "district_name" in df.columns:
            df = df.dropna(subset=["district_name"])
            df = df[df["district_name"].str.strip() != ""]

        # Aggregate to district level if school rows exist
        if "enrollment" in df.columns:
            df["enrollment"] = pd.to_numeric(df["enrollment"], errors="coerce")
        if "frpm_count" in df.columns:
            df["frpm_count"] = pd.to_numeric(df["frpm_count"], errors="coerce")

        # Compute frpm_rate if not present
        if "frpm_rate" not in df.columns and "enrollment" in df.columns and "frpm_count" in df.columns:
            df["frpm_rate"] = (df["frpm_count"] / df["enrollment"] * 100).round(1)

        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, f"frpm_{year}.csv")
        df.to_csv(out_path, index=False)
        print(f"Saved FRPM data ({len(df)} rows) to {out_path}")
        return df

    except Exception as e:
        print(f"CDE FRPM download failed: {e}. Using fallback.")
        log.exception("FRPM download failed")
        return pd.DataFrame()


# ---------------------------------------------------------------------------
# Ed-Data.org District Profile (enrollment from static HTML)
# ---------------------------------------------------------------------------

_EDDATA_DISTRICTS = {
    "Los Angeles Unified":        "Los-Angeles/Los-Angeles-Unified",
    "Long Beach Unified":         "Los-Angeles/Long-Beach-Unified",
    "Pasadena Unified":           "Los-Angeles/Pasadena-Unified",
    "Glendale Unified":           "Los-Angeles/Glendale-Unified",
    "Burbank Unified":            "Los-Angeles/Burbank-Unified",
    "Compton Unified":            "Los-Angeles/Compton-Unified",
    "Inglewood Unified":          "Los-Angeles/Inglewood-Unified",
    "Torrance Unified":           "Los-Angeles/Torrance-Unified",
    "Santa Monica-Malibu Unified":"Los-Angeles/Santa-Monica-Malibu-Unified",
    "Culver City Unified":        "Los-Angeles/Culver-City-Unified",
    "Beverly Hills Unified":      "Los-Angeles/Beverly-Hills-Unified",
    "Downey Unified":             "Los-Angeles/Downey-Unified",
    "Montebello Unified":         "Los-Angeles/Montebello-Unified",
    "Paramount Unified":          "Los-Angeles/Paramount-Unified",
    "Lynwood Unified":            "Los-Angeles/Lynwood-Unified",
    "Alhambra Unified":           "Los-Angeles/Alhambra-Unified",
    "Pomona Unified":             "Los-Angeles/Pomona-Unified",
    "El Monte City":              "Los-Angeles/El-Monte-City",
    "Azusa Unified":              "Los-Angeles/Azusa-Unified",
    "Whittier City":              "Los-Angeles/Whittier-City",
}


def scrape_eddata_profile(district_slug: str) -> dict:
    """
    Scrape key attributes from Ed-Data.org district profile.

    Args:
        district_slug: URL path component, e.g. "Los-Angeles/Los-Angeles-Unified"

    Returns:
        dict with district_name, enrollment, district_type, grade_span, cds_code
    """
    url = f"https://www.ed-data.org/district/{district_slug}"
    result = {
        "district_name": district_slug.split("/")[-1].replace("-", " "),
        "enrollment": None,
        "district_type": None,
        "grade_span": None,
        "cds_code": None,
    }

    try:
        resp = requests.get(url, timeout=15,
                            headers={"User-Agent": "Mozilla/5.0 (K12SalesToolkit)"})
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # Extract from JavaScript variable
        for script in soup.find_all("script"):
            text = script.string or ""
            if "eddata_entityName" in text:
                for line in text.split("\n"):
                    if "eddata_entityName" in line and "=" in line:
                        result["district_name"] = line.split("=", 1)[1].strip().strip('"').strip("'")

        # Key Attributes div
        key_div = soup.find("div", class_="key-att")
        if key_div:
            text = key_div.get_text(separator="|", strip=True)
            import re
            # Extract enrollment
            m = re.search(r"Enrollment\|?([\d,]+)", text)
            if m:
                result["enrollment"] = int(m.group(1).replace(",", ""))
            # CDS code
            m = re.search(r"CDS Code\|?([\d-]+)", text)
            if m:
                result["cds_code"] = m.group(1)
            # District type
            m = re.search(r"District Type\|?([^|]+)", text)
            if m:
                result["district_type"] = m.group(1).strip()
            # Grade span
            m = re.search(r"Grade Span\|?([^|]+)", text)
            if m:
                result["grade_span"] = m.group(1).strip()

    except Exception as e:
        log.warning("Ed-Data scrape failed for %s: %s", district_slug, e)

    return result


def scrape_la_metro_districts(output_dir: str = "data/processed") -> pd.DataFrame:
    """Scrape Ed-Data profiles for all LA Metro districts."""
    data = []
    for name, slug in _EDDATA_DISTRICTS.items():
        print(f"  Scraping {name}...")
        profile = scrape_eddata_profile(slug)
        data.append(profile)
        time.sleep(1)  # rate limiting

    df = pd.DataFrame(data)
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "la_metro_districts.csv")
    df.to_csv(out_path, index=False)
    print(f"Saved {len(df)} LA Metro district profiles to {out_path}")
    return df


# ---------------------------------------------------------------------------
# USASpending.gov ESSER Grants
# ---------------------------------------------------------------------------

def fetch_esser_grants(state: str = "CA", output_dir: str = "data/processed") -> pd.DataFrame:
    """
    Query USASpending.gov for ESSER (CFDA 84.425) grants to CA recipients.

    Note: USASpending tracks federal awards at the state pass-through level.
    Individual K-12 district allocations are managed by CDE and not all appear
    as separate awards. Results include both K-12 and higher-ed recipients.
    """
    print("Fetching ESSER grants from USASpending.gov...")
    url = "https://api.usaspending.gov/api/v2/search/spending_by_award/"

    all_results = []
    page = 1
    max_pages = 10

    try:
        while page <= max_pages:
            payload = {
                "filters": {
                    "time_period": [{"start_date": "2020-01-01", "end_date": "2026-12-31"}],
                    "recipient_locations": [{"country": "USA", "state": state}],
                    "award_type_codes": ["02", "03", "04", "05"],
                    "program_numbers": ["84.425"],
                },
                "fields": [
                    "Recipient Name", "Award Amount", "Description",
                    "Award ID", "Start Date", "End Date",
                ],
                "limit": 100,
                "page": page,
                "sort": "Award Amount",
                "order": "desc",
            }
            resp = requests.post(url, json=payload, timeout=30)
            resp.raise_for_status()
            data = resp.json()
            results = data.get("results", [])
            if not results:
                break
            all_results.extend(results)
            has_next = data.get("page_metadata", {}).get("hasNext", False)
            if not has_next:
                break
            page += 1
            time.sleep(0.5)

        if all_results:
            df = pd.DataFrame(all_results)
            df.columns = [c.strip() for c in df.columns]

            os.makedirs(output_dir, exist_ok=True)
            out_path = os.path.join(output_dir, "esser_grants_ca.csv")
            df.to_csv(out_path, index=False)
            print(f"Saved {len(df)} ESSER grant records to {out_path}")
            return df

        raise ValueError("No results returned")

    except Exception as e:
        print(f"USASpending API failed: {e}. Using fallback.")
        log.exception("ESSER fetch failed")
        return _esser_fallback(output_dir)


def _esser_fallback(output_dir: str) -> pd.DataFrame:
    """Realistic ESSER fallback based on known CA allocation proportions."""
    import numpy as np
    np.random.seed(42)

    # Based on CDE published Title I proportional allocations
    districts = {
        "Los Angeles Unified": 2_700_000_000,
        "Long Beach Unified": 180_000_000,
        "San Bernardino City Unified": 160_000_000,
        "Fresno Unified": 145_000_000,
        "Santa Ana Unified": 130_000_000,
        "Sacramento City Unified": 110_000_000,
        "San Diego Unified": 200_000_000,
        "Oakland Unified": 95_000_000,
        "Compton Unified": 72_000_000,
        "Stockton Unified": 68_000_000,
        "Bakersfield City": 60_000_000,
        "Riverside Unified": 55_000_000,
        "Pasadena Unified": 45_000_000,
        "Inglewood Unified": 42_000_000,
        "Pomona Unified": 58_000_000,
        "Montebello Unified": 50_000_000,
        "Lynwood Unified": 38_000_000,
        "Paramount Unified": 32_000_000,
        "Downey Unified": 28_000_000,
        "El Monte City": 25_000_000,
    }

    df = pd.DataFrame([
        {"Recipient Name": k, "Award Amount": v,
         "Description": "ESSER III - Elementary and Secondary School Emergency Relief Fund"}
        for k, v in districts.items()
    ])
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "esser_grants_ca.csv")
    df.to_csv(out_path, index=False)
    print(f"[MOCK] Saved {len(df)} ESSER records to {out_path}")
    return df


# ---------------------------------------------------------------------------
# CDE Public Districts — Superintendent / Administrator Directory (free, public)
# ---------------------------------------------------------------------------

_CDE_DISTRICTS_TXT_URL = "https://www.cde.ca.gov/schooldirectory/report?rid=dl2&tp=txt"
_CDE_DISTRICTS_XLSX_URL = "https://www.cde.ca.gov/SchoolDirectory/report?rid=dl2&tp=xlsx&ict=Y"


def fetch_cde_admin_directory(output_dir: str = "data/processed") -> pd.DataFrame:
    """
    Download the CDE Public Districts file which contains superintendent /
    administrator names, phone numbers, email addresses, and mailing addresses
    for every active California school district and county office of education.

    This is a free, public data source — no API key required.
    Replaces the need for ProxyCurl or any paid LinkedIn data service.

    Returns DataFrame with columns including:
        CDSCode, County, District, Type, Status, Administrator,
        Phone, Email, MailStreet, MailCity, MailState, MailZip, ...
    """
    raw_dir = os.path.join(os.path.dirname(output_dir), "raw", "cde")
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)

    # Try tab-delimited text file first (smaller, faster)
    try:
        print("Fetching CDE Public Districts (administrator directory)...")
        cache_path = os.path.join(raw_dir, "pubdistricts.txt")

        if not os.path.exists(cache_path):
            resp = requests.get(_CDE_DISTRICTS_TXT_URL, timeout=60,
                                headers={"User-Agent": "Mozilla/5.0 (K12SalesToolkit)"})
            resp.raise_for_status()
            with open(cache_path, "wb") as f:
                f.write(resp.content)
            print(f"Downloaded CDE districts file ({len(resp.content):,} bytes)")

        df = pd.read_csv(cache_path, sep="\t", encoding="latin-1",
                         low_memory=False, dtype=str)
        df.columns = [c.strip() for c in df.columns]

        # Keep only active districts (not closed/merged)
        if "StatusType" in df.columns:
            df = df[df["StatusType"].str.strip().str.lower() == "active"]

        # Standardize key columns for downstream use
        rename_map = {}
        for c in df.columns:
            cl = c.lower().replace(" ", "")
            if cl == "cdscode":
                rename_map[c] = "cds_code"
            elif cl in ("county", "countyname"):
                rename_map[c] = "county_name"
            elif cl in ("district", "districtname"):
                rename_map[c] = "district_name"
            elif cl in ("administrator", "admmfnm", "admfname"):
                rename_map[c] = "administrator_first"
            elif cl in ("admlname", "admlast"):
                rename_map[c] = "administrator_last"
            elif cl in ("phone",):
                rename_map[c] = "phone"
            elif cl in ("email", "admemail1"):
                rename_map[c] = "email"

        df = df.rename(columns=rename_map)

        # Build full administrator name if split across columns
        if "administrator_first" in df.columns and "administrator_last" in df.columns:
            df["administrator"] = (
                df["administrator_first"].fillna("") + " " + df["administrator_last"].fillna("")
            ).str.strip()
        elif "Administrator" in df.columns:
            df = df.rename(columns={"Administrator": "administrator"})

        out_path = os.path.join(output_dir, "cde_admin_directory.csv")
        df.to_csv(out_path, index=False)
        print(f"Saved CDE admin directory ({len(df)} districts) to {out_path}")
        return df

    except Exception as e:
        print(f"CDE admin directory download failed: {e}")
        log.exception("CDE admin directory download failed")

        # Try XLSX fallback
        try:
            print("Trying XLSX format...")
            cache_xlsx = os.path.join(raw_dir, "pubdistricts.xlsx")
            if not os.path.exists(cache_xlsx):
                resp = requests.get(_CDE_DISTRICTS_XLSX_URL, timeout=90,
                                    headers={"User-Agent": "Mozilla/5.0 (K12SalesToolkit)"})
                resp.raise_for_status()
                with open(cache_xlsx, "wb") as f:
                    f.write(resp.content)

            df = pd.read_excel(cache_xlsx, dtype=str)
            df.columns = [c.strip() for c in df.columns]

            out_path = os.path.join(output_dir, "cde_admin_directory.csv")
            df.to_csv(out_path, index=False)
            print(f"Saved CDE admin directory ({len(df)} districts) to {out_path}")
            return df

        except Exception as e2:
            print(f"XLSX fallback also failed: {e2}. Returning empty DataFrame.")
            return pd.DataFrame()


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    fetch_caaspp_data()
    fetch_frpm_data()
    fetch_cde_admin_directory()
    fetch_esser_grants()
    scrape_la_metro_districts()
