"""
researcher.py
Superintendent intelligence researcher — combines district data, news signals,
and AI (Google Gemini) to generate actionable outreach briefs.

All AI calls use Google Gemini (free tier). No paid API dependencies.
Decision-maker data sourced from CDE Administrator Directory (public, free).
"""
import os
import sys
import json
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()


class SuperintendentResearcher:
    def __init__(self):
        self.google_key = os.getenv("GOOGLE_API_KEY")

        # Load CAASPP data cache
        possible_paths = [
            os.path.join(os.path.dirname(__file__), "..", "data", "processed", "caaspp_ela_2025.csv"),
            os.path.join(os.path.dirname(__file__), "..", "data", "processed", "caaspp_ela_2024.csv"),
            "K-12-Sales-Toolkit/data/processed/caaspp_ela_2025.csv",
            "K-12-Sales-Toolkit/data/processed/caaspp_ela_2024.csv",
            "data/processed/caaspp_ela_2025.csv",
            "data/processed/caaspp_ela_2024.csv",
        ]
        self.caaspp_data = pd.DataFrame()
        for p in possible_paths:
            if os.path.exists(p):
                try:
                    self.caaspp_data = pd.read_csv(p)
                    break
                except Exception:
                    continue

        # Load FRPM data for enrollment/demographics
        self.frpm_data = pd.DataFrame()
        frpm_paths = [
            os.path.join(os.path.dirname(__file__), "..", "data", "processed", "frpm_2025.csv"),
            "K-12-Sales-Toolkit/data/processed/frpm_2025.csv",
            "data/processed/frpm_2025.csv",
        ]
        for p in frpm_paths:
            if os.path.exists(p):
                try:
                    self.frpm_data = pd.read_csv(p)
                    break
                except Exception:
                    continue

        # CDE Administrator Directory for decision-maker data (free, public)
        self.admin_data = pd.DataFrame()
        admin_paths = [
            os.path.join(os.path.dirname(__file__), "..", "data", "processed", "cde_admin_directory.csv"),
            "K-12-Sales-Toolkit/data/processed/cde_admin_directory.csv",
            "data/processed/cde_admin_directory.csv",
        ]
        for p in admin_paths:
            if os.path.exists(p):
                try:
                    self.admin_data = pd.read_csv(p)
                    break
                except Exception:
                    continue

        # SOR Adoption Tracker for live news
        self._sor_tracker = None
        try:
            tracker_dir = os.path.join(
                os.path.dirname(__file__), "..", "01_district_intelligence"
            )
            sys.path.insert(0, tracker_dir)
            from science_of_reading_adoption_tracker import SORAdoptionTracker
            self._sor_tracker = SORAdoptionTracker()
        except ImportError:
            pass

    def research(self, name: str, district: str) -> dict:
        print(f"Researching {name} at {district}...")

        district_data = self._get_district_context(district)
        news = self._get_recent_news(district)
        bio = self._get_bio(name, district)

        profile = {
            "name": name,
            "district": district,
            "district_data": district_data,
            "news_mentions": news,
            "bio": bio,
            "timestamp": datetime.now().isoformat(),
        }

        brief = self.generate_ai_brief(profile)
        profile["ai_brief"] = brief
        return profile

    def _get_district_context(self, district_name: str) -> str:
        parts = []

        if not self.caaspp_data.empty:
            d_data = self.caaspp_data[
                self.caaspp_data["district_name"].str.contains(district_name, case=False, na=False)
            ]
            if not d_data.empty:
                avg_prof = d_data["percentage_standard_met_and_above"].mean()
                avg_not = d_data["percentage_standard_not_met"].mean()
                n_tested = d_data["students_tested"].sum()
                parts.append(
                    f"ELA Proficiency: {avg_prof:.1f}% met/exceeded standard, "
                    f"{avg_not:.1f}% not met. {int(n_tested):,} students tested (grades 3-8)."
                )

        if not self.frpm_data.empty:
            f_data = self.frpm_data[
                self.frpm_data["district_name"].str.contains(district_name, case=False, na=False)
            ] if "district_name" in self.frpm_data.columns else pd.DataFrame()
            if not f_data.empty and "enrollment" in f_data.columns:
                enrollment = f_data["enrollment"].sum()
                parts.append(f"Enrollment: {int(enrollment):,}")
                if "frpm_rate" in f_data.columns:
                    frpm = f_data["frpm_rate"].mean()
                    parts.append(f"FRPM rate: {frpm:.1f}%")

        return " | ".join(parts) if parts else "District data not yet collected — run data_fetchers first."

    def _get_recent_news(self, district_name: str) -> list:
        """Use SOR Adoption Tracker for live news if available."""
        if self._sor_tracker:
            try:
                articles = self._sor_tracker.search_district_news(district_name, days_back=90)
                return [
                    a.get("title", "No title") if isinstance(a, dict) else str(a)
                    for a in articles[:5]
                ]
            except Exception:
                pass

        return [
            f"{district_name} — no live news data (add NEWSAPI_KEY to .env)",
        ]

    def _get_bio(self, name: str, district: str) -> str:
        """
        Look up decision-maker info from CDE Administrator Directory (free, public).
        Falls back to a descriptive placeholder if directory data is not loaded.
        """
        if not self.admin_data.empty:
            for col in ["district_name", "District", "LEA Name"]:
                if col in self.admin_data.columns:
                    matches = self.admin_data[
                        self.admin_data[col].str.contains(district, case=False, na=False)
                    ]
                    if not matches.empty:
                        row = matches.iloc[0]
                        parts = []
                        for field in ["Administrator", "Superintendent", "Name", "Title", "Phone", "Email"]:
                            if field in row.index and pd.notna(row[field]):
                                parts.append(f"{field}: {row[field]}")
                        if parts:
                            return " | ".join(parts)

        return (
            f"{name} serves as a leader at {district}. "
            f"Run data_fetchers.fetch_cde_admin_directory() to load real "
            f"superintendent names and contact info from CDE public data."
        )

    def generate_ai_brief(self, profile_data: dict) -> dict:
        prompt = f"""
You are a K-8 education sales strategist for Literacy Partners.

Based on this research about {profile_data['name']} at {profile_data['district']}:

District Data: {profile_data.get('district_data')}
Recent News: {profile_data.get('news_mentions')}
Professional Background: {profile_data.get('bio')}

Generate:
1. Top 3 pain points (inferred from the data)
2. Best outreach angle for Literacy Partners
3. Suggested email subject line
4. 5 key talking points for the first call

Be specific. Use data from the research to make concrete recommendations.
Return as valid JSON with keys: pain_points, best_angle, email_subject, talking_points.
"""

        if self.google_key:
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.google_key)
                model = genai.GenerativeModel("gemini-2.0-flash")
                response = model.generate_content(prompt)
                text = response.text
                if "```json" in text:
                    text = text.split("```json")[1].split("```")[0]
                elif "```" in text:
                    text = text.split("```")[1].split("```")[0]
                return json.loads(text.strip())
            except Exception as e:
                print(f"Gemini failed: {e}")

        # Deterministic fallback when no API key is available
        district = profile_data.get("district", "the district")
        return {
            "pain_points": [
                "Stagnant ELA scores despite new curriculum investments",
                "Teacher burnout from constant initiative shifts without coaching support",
                "Lack of consistent, ongoing coaching infrastructure across schools",
            ],
            "best_angle": (
                "Literacy Partners provides the 'glue' (coaching) that makes "
                "their new curriculum actually work — not another workshop."
            ),
            "email_subject": f"Supporting your literacy goals at {district}",
            "talking_points": [
                "We know you've adopted Science of Reading — how is implementation going?",
                "Our model focuses on teacher retention, not just scores.",
                "Districts are using remaining federal funds to invest in coaching.",
                "We customize to each school's readiness level.",
                "Dahlia (our founder) would love to share a case study from a similar district.",
            ],
        }
