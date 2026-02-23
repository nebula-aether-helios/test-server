"""
Executive-Grade Visualization Suite for K-12 Education Sales Intelligence
==========================================================================

Publication-ready Plotly visualizations optimized for Literacy Partners brand
and education sector data storytelling. Built for C-suite presentations.

Brand Colors:
    Primary:   #2E5A88 (Deep Blue)   -- Trust, education, professionalism
    Accent:    #F7941D (Vibrant Orange) -- Energy, action, growth
"""

import os
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple, Union

_ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "charts")

__all__ = [
    "LiteracyPartnersBrand",
    "ExecutiveDashboardTheme",
    "DistrictIntelligenceCharts",
    "CompetitiveIntelligenceCharts",
    "add_insight_annotation",
    "export_for_presentation",
]


# ============================================================
# LITERACY PARTNERS BRAND COLOR SYSTEM
# ============================================================

class LiteracyPartnersBrand:
    """
    Official brand colors for Literacy Partners, optimized for data visualization.

    Primary palette designed for maximum readability and professional polish
    in executive presentations and district leadership meetings.
    """

    # Primary brand colors
    DEEP_BLUE = "#2E5A88"
    VIBRANT_ORANGE = "#F7941D"

    # Extended palette for multi-series charts
    LIGHT_BLUE = "#6B9ACE"
    SOFT_ORANGE = "#FDB462"
    SLATE_GRAY = "#586573"
    CREAM = "#FFF5E6"

    # Semantic colors for data storytelling
    SUCCESS_GREEN = "#2CA02C"
    WARNING_AMBER = "#FF9800"
    CRITICAL_RED = "#D62728"
    NEUTRAL_GRAY = "#95A5A6"

    # Chart-specific palettes
    CATEGORICAL_PALETTE = [DEEP_BLUE, VIBRANT_ORANGE, LIGHT_BLUE, SOFT_ORANGE, SLATE_GRAY]
    DIVERGING_PALETTE = [CRITICAL_RED, WARNING_AMBER, NEUTRAL_GRAY, SUCCESS_GREEN, DEEP_BLUE]
    SEQUENTIAL_PALETTE = [CREAM, LIGHT_BLUE, DEEP_BLUE, SLATE_GRAY]

    @classmethod
    def get_gradient(cls, start_color: str, end_color: str, steps: int = 10) -> List[str]:
        """Generate smooth color gradient between two brand colors."""
        import matplotlib.colors as mcolors

        start_rgb = mcolors.to_rgb(start_color)
        end_rgb = mcolors.to_rgb(end_color)

        gradient = []
        for i in range(steps):
            ratio = i / max(steps - 1, 1)
            rgb = tuple(
                start_rgb[j] + (end_rgb[j] - start_rgb[j]) * ratio
                for j in range(3)
            )
            gradient.append(mcolors.to_hex(rgb))

        return gradient


# ============================================================
# EXECUTIVE DASHBOARD THEME
# ============================================================

class ExecutiveDashboardTheme:
    """
    Publication-ready Plotly theme for C-suite presentations.

    Designed for maximum clarity in boardroom projectors, PDF exports,
    and high-resolution print materials.
    """

    @staticmethod
    def get_layout_template() -> Dict:
        """Returns standardized layout configuration for all executive charts."""
        return {
            "font": {
                "family": "Inter, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif",
                "size": 14,
                "color": LiteracyPartnersBrand.SLATE_GRAY,
            },
            "title": {
                "font": {"size": 24, "color": LiteracyPartnersBrand.DEEP_BLUE, "family": "Inter"},
                "x": 0.05,
                "xanchor": "left",
            },
            "plot_bgcolor": "white",
            "paper_bgcolor": "white",
            "margin": {"l": 80, "r": 40, "t": 100, "b": 80},
            "hovermode": "x unified",
            "hoverlabel": {
                "bgcolor": "white",
                "font_size": 13,
                "font_family": "Inter",
            },
            "legend": {
                "orientation": "h",
                "yanchor": "bottom",
                "y": -0.25,
                "xanchor": "center",
                "x": 0.5,
                "font": {"size": 12},
            },
            "xaxis": {
                "showgrid": False,
                "showline": True,
                "linewidth": 1,
                "linecolor": LiteracyPartnersBrand.NEUTRAL_GRAY,
                "tickfont": {"size": 12},
                "title_font": {"size": 14, "color": LiteracyPartnersBrand.SLATE_GRAY},
            },
            "yaxis": {
                "showgrid": True,
                "gridwidth": 1,
                "gridcolor": "#E0E0E0",
                "showline": False,
                "tickfont": {"size": 12},
                "title_font": {"size": 14, "color": LiteracyPartnersBrand.SLATE_GRAY},
            },
        }

    @staticmethod
    def apply_theme(fig: go.Figure) -> go.Figure:
        """Apply executive theme to any Plotly figure."""
        layout_updates = ExecutiveDashboardTheme.get_layout_template()
        fig.update_layout(**layout_updates)
        return fig


# ============================================================
# DISTRICT INTELLIGENCE CHARTS
# ============================================================

class DistrictIntelligenceCharts:
    """Specialized visualizations for K-8 district analysis and opportunity scoring."""

    @staticmethod
    def create_opportunity_scorecard(
        district_name: str,
        metrics: Dict[str, float],
        benchmarks: Dict[str, float],
    ) -> go.Figure:
        """
        Executive scorecard comparing district metrics to ideal customer profile.

        Returns bullet chart figure showing gaps and strengths.
        """
        categories = list(metrics.keys())
        actuals = [metrics[cat] for cat in categories]
        targets = [benchmarks[cat] for cat in categories]

        fig = go.Figure()

        fig.add_trace(go.Bar(
            y=categories, x=targets, orientation="h",
            name="Partnership-Ready Benchmark",
            marker=dict(color=LiteracyPartnersBrand.LIGHT_BLUE, opacity=0.3),
            hovertemplate="<b>Benchmark</b>: %{x}<extra></extra>",
        ))

        fig.add_trace(go.Bar(
            y=categories, x=actuals, orientation="h",
            name=f"{district_name} Actual",
            marker=dict(color=LiteracyPartnersBrand.DEEP_BLUE),
            hovertemplate="<b>Actual</b>: %{x}<extra></extra>",
        ))

        fig.update_layout(
            title=f"Partnership Readiness Score: {district_name}",
            xaxis_title="Score (0-100)",
            yaxis_title="",
            barmode="overlay",
            height=400,
        )

        return ExecutiveDashboardTheme.apply_theme(fig)

    @staticmethod
    def create_priority_matrix(
        districts_df: pd.DataFrame,
        x_col: str = "need_score",
        y_col: str = "budget_score",
        size_col: str = "enrollment",
        color_col: str = "partnership_readiness",
    ) -> go.Figure:
        """
        2x2 priority matrix for territory planning (a.k.a. 'The Money Map').

        BCG Matrix adaptation for education sales:
        High Need + High Budget = Tier 1 targets.
        """
        fig = px.scatter(
            districts_df,
            x=x_col, y=y_col, size=size_col, color=color_col,
            hover_name="district_name",
            color_discrete_sequence=LiteracyPartnersBrand.CATEGORICAL_PALETTE,
            size_max=60,
        )

        mid_x = districts_df[x_col].median()
        mid_y = districts_df[y_col].median()

        fig.add_hline(y=mid_y, line_dash="dash", line_color=LiteracyPartnersBrand.NEUTRAL_GRAY, opacity=0.5)
        fig.add_vline(x=mid_x, line_dash="dash", line_color=LiteracyPartnersBrand.NEUTRAL_GRAY, opacity=0.5)

        quadrant_labels = [
            ("Tier 1: High Priority", mid_x + 10, mid_y + 10, LiteracyPartnersBrand.SUCCESS_GREEN),
            ("Tier 2: Cultivate",     mid_x - 10, mid_y + 10, LiteracyPartnersBrand.VIBRANT_ORANGE),
            ("Tier 3: Long-term",     mid_x - 10, mid_y - 10, LiteracyPartnersBrand.NEUTRAL_GRAY),
            ("Tier 4: Monitor",       mid_x + 10, mid_y - 10, LiteracyPartnersBrand.SLATE_GRAY),
        ]

        for label, x, y, color in quadrant_labels:
            fig.add_annotation(
                x=x, y=y, text=f"<b>{label}</b>",
                showarrow=False, font=dict(size=12, color=color), opacity=0.6,
            )

        fig.update_layout(
            title="District Prioritization Matrix: LA Metro Territory",
            xaxis_title="Literacy Need Score (0-100)",
            yaxis_title="Budget Capacity Score (0-100)",
            height=600,
        )

        return ExecutiveDashboardTheme.apply_theme(fig)

    @staticmethod
    def create_pipeline_funnel(
        stage_counts: Dict[str, int],
        stage_values: Dict[str, float],
    ) -> go.Figure:
        """Sales funnel with dual metrics: deal count + total value per stage."""
        stages = list(stage_counts.keys())
        counts = list(stage_counts.values())
        values = [stage_values[stage] for stage in stages]

        fig = go.Figure()

        fig.add_trace(go.Funnel(
            y=stages, x=counts,
            textposition="inside",
            texttemplate="<b>%{y}</b><br>%{x} deals<br>$%{customdata:,.0f}K",
            customdata=[v / 1000 for v in values],
            marker={
                "color": LiteracyPartnersBrand.get_gradient(
                    LiteracyPartnersBrand.LIGHT_BLUE,
                    LiteracyPartnersBrand.DEEP_BLUE,
                    len(stages),
                )
            },
        ))

        fig.update_layout(title="K-8 Partnerships Pipeline: Q1 2026", height=500)

        return ExecutiveDashboardTheme.apply_theme(fig)


# ============================================================
# COMPETITIVE INTELLIGENCE CHARTS
# ============================================================

class CompetitiveIntelligenceCharts:
    """Battle card visualizations for positioning against Lucy Calkins, Benchmark, F&P."""

    @staticmethod
    def create_feature_comparison_radar(
        competitors: List[str],
        features: List[str],
        scores: Dict[str, List[float]],
    ) -> go.Figure:
        """Radar chart showing competitive positioning across key buying criteria."""
        fig = go.Figure()
        colors = LiteracyPartnersBrand.CATEGORICAL_PALETTE

        for i, competitor in enumerate(competitors):
            is_lp = "Literacy Partners" in competitor
            fig.add_trace(go.Scatterpolar(
                r=scores[competitor], theta=features,
                fill="toself" if is_lp else "none",
                name=competitor,
                line=dict(
                    color=LiteracyPartnersBrand.DEEP_BLUE if is_lp else colors[i % len(colors)],
                    width=3 if is_lp else 2,
                ),
                fillcolor=LiteracyPartnersBrand.DEEP_BLUE if is_lp else None,
                opacity=0.4 if is_lp else 1.0,
            ))

        fig.update_layout(
            polar=dict(radialaxis=dict(
                visible=True, range=[0, 10],
                showline=False, gridcolor=LiteracyPartnersBrand.NEUTRAL_GRAY,
            )),
            title="Competitive Positioning: Professional Development Providers",
            height=550,
        )

        return ExecutiveDashboardTheme.apply_theme(fig)

    @staticmethod
    def create_win_loss_analysis(
        win_loss_df: pd.DataFrame,
        time_col: str = "quarter",
        outcome_col: str = "outcome",
        competitor_col: str = "lost_to_competitor",
    ) -> go.Figure:
        """Stacked area chart showing win/loss trends over time."""
        summary = win_loss_df.groupby([time_col, outcome_col]).size().unstack(fill_value=0)

        fig = go.Figure()
        outcome_colors = {
            "Won": LiteracyPartnersBrand.SUCCESS_GREEN,
            "Lost": LiteracyPartnersBrand.CRITICAL_RED,
            "No Decision": LiteracyPartnersBrand.NEUTRAL_GRAY,
        }

        for outcome in summary.columns:
            fig.add_trace(go.Scatter(
                x=summary.index, y=summary[outcome],
                mode="lines", name=outcome, stackgroup="one",
                line=dict(width=0.5, color=outcome_colors.get(outcome, LiteracyPartnersBrand.SLATE_GRAY)),
                fillcolor=outcome_colors.get(outcome, LiteracyPartnersBrand.SLATE_GRAY),
            ))

        fig.update_layout(
            title="Win/Loss Trends: K-8 District Partnerships (2024-2026)",
            xaxis_title="Quarter",
            yaxis_title="Number of Opportunities",
            height=450,
        )

        return ExecutiveDashboardTheme.apply_theme(fig)


# ============================================================
# DATA STORYTELLING UTILITIES
# ============================================================

def add_insight_annotation(
    fig: go.Figure,
    x: Union[int, str, float],
    y: float,
    text: str,
    arrow_direction: str = "down",
) -> go.Figure:
    """Add editorial insight annotation to highlight key data points."""
    arrow_configs = {
        "down":  {"ax": 0,   "ay": -40},
        "up":    {"ax": 0,   "ay": 40},
        "left":  {"ax": 40,  "ay": 0},
        "right": {"ax": -40, "ay": 0},
    }

    fig.add_annotation(
        x=x, y=y, text=text,
        showarrow=True, arrowhead=2, arrowsize=1, arrowwidth=2,
        arrowcolor=LiteracyPartnersBrand.VIBRANT_ORANGE,
        **arrow_configs.get(arrow_direction, arrow_configs["down"]),
        font=dict(size=11, color=LiteracyPartnersBrand.DEEP_BLUE),
        bgcolor="rgba(255, 255, 255, 0.9)",
        bordercolor=LiteracyPartnersBrand.VIBRANT_ORANGE,
        borderwidth=2, borderpad=4,
    )

    return fig


def export_for_presentation(
    fig: go.Figure,
    filename: str,
    format: str = "png",
    width: int = 1920,
    height: int = 1080,
    scale: int = 2,
) -> str:
    """
    Export chart optimized for presentation slides or print.

    Files are written to the assets/charts/ directory in the repo root.
    """
    os.makedirs(_ASSETS_DIR, exist_ok=True)
    output_path = os.path.join(_ASSETS_DIR, f"{filename}.{format}")

    if format == "html":
        fig.write_html(output_path, include_plotlyjs="cdn")
    else:
        fig.write_image(output_path, format=format, width=width, height=height, scale=scale)

    return output_path
