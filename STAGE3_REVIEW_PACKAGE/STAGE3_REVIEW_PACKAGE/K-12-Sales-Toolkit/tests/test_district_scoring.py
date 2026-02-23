"""
Tests for data fetchers, researcher, and scoring logic.
Runs without API keys by exercising fallback/mock paths.
"""
import sys
import os
import tempfile
import pytest
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from data_fetchers import fetch_caaspp_data, fetch_esser_grants, scrape_eddata_profile
from researcher import SuperintendentResearcher


class TestCaasppData:
    def test_fetch_returns_dataframe(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            df = fetch_caaspp_data(year=2025, output_dir=tmpdir)
            assert isinstance(df, pd.DataFrame)
            assert not df.empty

    def test_has_required_columns(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            df = fetch_caaspp_data(year=2025, output_dir=tmpdir)
            for col in ["district_name", "grade", "percentage_standard_met_and_above"]:
                assert col in df.columns, f"Missing column: {col}"

    def test_lausd_present(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            df = fetch_caaspp_data(year=2025, output_dir=tmpdir)
            lausd = df[df["district_name"].str.contains("Los Angeles Unified", na=False)]
            assert len(lausd) > 0, "LAUSD should be in dataset"

    def test_saves_csv(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            fetch_caaspp_data(year=2025, output_dir=tmpdir)
            files = os.listdir(tmpdir)
            csv_files = [f for f in files if f.endswith(".csv")]
            assert len(csv_files) >= 1


class TestEsserGrants:
    def test_fetch_returns_dataframe(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            df = fetch_esser_grants(output_dir=tmpdir)
            assert isinstance(df, pd.DataFrame)
            assert not df.empty

    def test_has_recipient_and_amount(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            df = fetch_esser_grants(output_dir=tmpdir)
            assert "Recipient Name" in df.columns or "recipient_name" in df.columns.str.lower()
            assert "Award Amount" in df.columns or "award_amount" in df.columns.str.lower()


class TestEdDataScraper:
    def test_scrape_returns_dict(self):
        result = scrape_eddata_profile("Los-Angeles/Los-Angeles-Unified")
        assert isinstance(result, dict)
        assert "district_name" in result

    def test_enrollment_is_numeric(self):
        result = scrape_eddata_profile("Los-Angeles/Los-Angeles-Unified")
        if result.get("enrollment") is not None:
            assert isinstance(result["enrollment"], (int, float))


class TestResearcher:
    def test_initialization(self):
        researcher = SuperintendentResearcher()
        assert researcher is not None

    def test_ai_brief_fallback(self):
        """AI brief returns structured dict even without API keys."""
        researcher = SuperintendentResearcher()
        researcher.google_key = None
        profile = {
            "name": "Dr. Test",
            "district": "Test District",
            "district_data": "ELA: 42%",
            "news_mentions": ["Test article"],
            "bio": "Bio text",
        }
        brief = researcher.generate_ai_brief(profile)
        assert "pain_points" in brief
        assert "best_angle" in brief
        assert "talking_points" in brief
        assert len(brief["pain_points"]) == 3
        assert len(brief["talking_points"]) >= 3

    def test_research_returns_profile(self):
        researcher = SuperintendentResearcher()
        researcher.google_key = None
        profile = researcher.research("Dr. Test", "Test Unified")
        assert "ai_brief" in profile
        assert "district_data" in profile
        assert "news_mentions" in profile


class TestScoringLogic:
    def test_score_range(self):
        """Readiness scores should be between 0 and 100."""
        _repo = os.path.join(os.path.dirname(__file__), "..")
        sys.path.insert(0, os.path.join(_repo, "src"))
        sys.path.insert(0, os.path.join(_repo, "07_streamlit_demo"))
        try:
            from utils import _score_district
            test_row = {
                "pct_ela_proficient": 40,
                "pd_budget_per_student_est": 300,
                "sor_adoption_signal": "Committed",
                "recent_literacy_initiative": True,
                "superintendent_tenure_yrs": 2,
                "miles_from_la": 50,
            }
            score = _score_district(test_row)
            assert 0 <= score <= 100, f"Score {score} out of range"
        except ImportError:
            pytest.skip("Streamlit utils not importable in test context")
