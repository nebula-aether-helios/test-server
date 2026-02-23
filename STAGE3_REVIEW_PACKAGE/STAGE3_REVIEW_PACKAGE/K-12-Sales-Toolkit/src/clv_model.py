"""
Customer Lifetime Value model for K-12 district partnerships.

Uses the lifetimes library (BG/NBD + Gamma-Gamma) to predict:
  - District purchase frequency (PD engagements per year)
  - Expected monetary value per engagement
  - 3-year CLV for partnership planning
  - Churn probability (likelihood of non-renewal)

Data inputs: CAASPP proficiency gaps + ESSER funding urgency + district size
"""

import os
import pandas as pd
import numpy as np

try:
    from lifetimes import BetaGeoFitter, GammaGammaFitter
    from lifetimes.utils import summary_data_from_transaction_data
    LIFETIMES_AVAILABLE = True
except ImportError:
    LIFETIMES_AVAILABLE = False


def _find_data_file(filename: str) -> str | None:
    """Search common relative paths for processed CSV files."""
    candidates = [
        os.path.join(os.path.dirname(__file__), "..", "data", "processed", filename),
        os.path.join("K-12-Sales-Toolkit", "data", "processed", filename),
        os.path.join("data", "processed", filename),
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def _build_synthetic_transactions(caaspp_df: pd.DataFrame, esser_df: pd.DataFrame | None = None) -> pd.DataFrame:
    """
    Synthesize a transaction history from district-level education data.

    K-12 PD purchases follow predictable patterns driven by:
      - Proficiency gaps (districts below state avg buy more PD)
      - ESSER funding availability (creates urgency spikes)
      - District size (larger districts buy more frequently)

    Returns a DataFrame with columns: district_name, date, amount
    """
    district_stats = caaspp_df.groupby("district_name").agg({
        "percentage_standard_met_and_above": "mean",
        "students_tested": "sum",
    }).reset_index()

    district_stats.rename(columns={
        "percentage_standard_met_and_above": "pct_proficient",
        "students_tested": "enrollment",
    }, inplace=True)

    state_avg = district_stats["pct_proficient"].mean()
    transactions = []

    np.random.seed(42)

    for _, row in district_stats.iterrows():
        district = row["district_name"]
        gap = max(0, state_avg - row["pct_proficient"])
        enrollment = max(row["enrollment"], 100)

        need_factor = 1 + (gap / 30)
        size_factor = np.log10(enrollment) / 3

        base_frequency = 1.5 * need_factor * size_factor
        avg_txn_count = max(1, int(np.random.poisson(base_frequency)))

        base_value = 15 * enrollment ** 0.5 * need_factor
        if esser_df is not None:
            esser_match = esser_df[
                esser_df.get("Recipient Name", pd.Series(dtype=str)).str.contains(
                    district.split(" ")[0], case=False, na=False
                )
            ]
            if not esser_match.empty:
                base_value *= 1.3

        for _ in range(avg_txn_count):
            days_ago = np.random.randint(30, 1095)
            txn_date = pd.Timestamp.now() - pd.Timedelta(days=int(days_ago))
            amount = max(500, base_value * np.random.lognormal(0, 0.4))
            transactions.append({
                "district_name": district,
                "date": txn_date,
                "amount": round(amount, 2),
            })

    return pd.DataFrame(transactions)


def compute_clv(
    caaspp_path: str | None = None,
    esser_path: str | None = None,
    prediction_months: int = 36,
) -> pd.DataFrame:
    """
    Compute Customer Lifetime Value for each CA district.

    Returns DataFrame with columns:
      district_name, frequency, recency_days, tenure_days,
      monetary_value, predicted_purchases_3yr, expected_avg_value,
      clv_3yr, churn_probability, clv_tier
    """
    if caaspp_path is None:
        caaspp_path = _find_data_file("caaspp_ela_2025.csv")
        if caaspp_path is None:
            caaspp_path = _find_data_file("caaspp_ela_2024.csv")
    if caaspp_path is None:
        raise FileNotFoundError("No CAASPP data found in data/processed/")

    caaspp_df = pd.read_csv(caaspp_path)

    esser_df = None
    if esser_path is None:
        esser_path = _find_data_file("esser_grants_ca.csv")
    if esser_path and os.path.exists(esser_path):
        esser_df = pd.read_csv(esser_path)

    txn_df = _build_synthetic_transactions(caaspp_df, esser_df)

    if not LIFETIMES_AVAILABLE:
        rfm = txn_df.groupby("district_name").agg(
            frequency=("date", lambda x: max(0, x.nunique() - 1)),
            recency=("date", lambda x: (x.max() - x.min()).days),
            T=("date", lambda x: (pd.Timestamp.now() - x.min()).days),
            monetary_value=("amount", "mean"),
        ).reset_index().set_index("district_name")
    else:
        rfm = summary_data_from_transaction_data(
            txn_df,
            customer_id_col="district_name",
            datetime_col="date",
            monetary_value_col="amount",
            observation_period_end=pd.Timestamp.now(),
        )

    if not LIFETIMES_AVAILABLE:
        rfm["predicted_purchases"] = rfm["frequency"] * (prediction_months / 12)
        rfm["expected_avg_value"] = rfm["monetary_value"].clip(lower=500)
        rfm["clv"] = rfm["predicted_purchases"] * rfm["expected_avg_value"]
        rfm["churn_probability"] = np.where(rfm["frequency"] == 0, 0.8, 0.3)
    else:
        bgf = BetaGeoFitter(penalizer_coef=0.01)
        bgf.fit(rfm["frequency"], rfm["recency"], rfm["T"])

        rfm["predicted_purchases"] = bgf.conditional_expected_number_of_purchases_up_to_time(
            prediction_months * 30.44,
            rfm["frequency"],
            rfm["recency"],
            rfm["T"],
        )

        rfm["churn_probability"] = 1 - bgf.conditional_probability_alive(
            rfm["frequency"],
            rfm["recency"],
            rfm["T"],
        )

        repeat_customers = rfm[rfm["frequency"] > 0]
        if len(repeat_customers) >= 5:
            ggf = GammaGammaFitter(penalizer_coef=0.01)
            ggf.fit(repeat_customers["frequency"], repeat_customers["monetary_value"])
            rfm.loc[repeat_customers.index, "expected_avg_value"] = ggf.conditional_expected_average_profit(
                repeat_customers["frequency"],
                repeat_customers["monetary_value"],
            )
            rfm["expected_avg_value"] = rfm["expected_avg_value"].fillna(rfm["monetary_value"].clip(lower=500))
        else:
            rfm["expected_avg_value"] = rfm["monetary_value"].clip(lower=500)

        rfm["clv"] = rfm["predicted_purchases"] * rfm["expected_avg_value"]

    rfm = rfm.reset_index()
    if "district_name" not in rfm.columns and rfm.columns[0] != "district_name":
        rfm = rfm.rename(columns={rfm.columns[0]: "district_name"})
    rfm = rfm.rename(columns={
        "recency": "recency_days",
        "T": "tenure_days",
        "clv": "clv_3yr",
    })

    clv_75 = rfm["clv_3yr"].quantile(0.75)
    clv_25 = rfm["clv_3yr"].quantile(0.25)
    rfm["clv_tier"] = pd.cut(
        rfm["clv_3yr"],
        bins=[-np.inf, clv_25, clv_75, np.inf],
        labels=["Low", "Medium", "High"],
    )

    return rfm.sort_values("clv_3yr", ascending=False).reset_index(drop=True)


if __name__ == "__main__":
    print("Computing district CLV predictions...")
    results = compute_clv()
    print(f"\nTop 15 Districts by Predicted 3-Year CLV:")
    print(results[["district_name", "clv_3yr", "predicted_purchases", "churn_probability", "clv_tier"]].head(15).to_string(index=False))
    print(f"\nTotal districts scored: {len(results)}")
    print(f"Mean 3yr CLV: ${results['clv_3yr'].mean():,.0f}")
    print(f"High-value districts: {(results['clv_tier'] == 'High').sum()}")
