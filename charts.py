"""Interactive Plotly visualizations for the Streamlit dashboard."""

from typing import List

import plotly.graph_objects as go

from analyzer.models import AcademicSummary, CareerRecommendation, SkillAnalysis, StudentProfile


def create_subject_marks_chart(profile: StudentProfile, academics: AcademicSummary) -> go.Figure:
    """Create a color-coded bar chart of subject marks with average benchmark line."""
    subjects = [s.subject for s in profile.subjects]
    marks = [s.marks for s in profile.subjects]

    colors = []
    for score in marks:
        if score >= 80:
            colors.append("#059669")  # Distinction
        elif score >= 65:
            colors.append("#4338CA")  # Proficient
        else:
            colors.append("#D97706")  # Needs Focus

    fig = go.Figure(
        data=[
            go.Bar(
                x=subjects,
                y=marks,
                marker_color=colors,
                text=[f"{m:.1f}" for m in marks],
                textposition="outside",
                hovertemplate="<b>%{x}</b><br>Marks: %{y:.1f} / 100<extra></extra>",
            )
        ]
    )

    fig.add_hline(
        y=academics.percentage,
        line_dash="dash",
        line_color="#0F172A",
        annotation_text=f"Student Avg: {academics.percentage:.1f}%",
        annotation_position="top right",
    )
    fig.add_hline(
        y=75,
        line_dash="dot",
        line_color="#059669",
        annotation_text="Distinction (75)",
        annotation_position="bottom right",
    )

    fig.update_layout(
        title="Subject-Wise Academic Performance",
        yaxis_title="Marks (out of 100)",
        yaxis=dict(range=[0, 112], gridcolor="#E2E8F0"),
        xaxis=dict(tickangle=-15),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        margin=dict(t=55, b=60, l=45, r=25),
        height=380,
    )
    return fig


def create_skill_radar_chart(skills_analysis: SkillAnalysis) -> go.Figure:
    """Create a polar radar chart showing average proficiency by skill category."""
    categories = list(skills_analysis.category_averages.keys())
    values = list(skills_analysis.category_averages.values())

    if len(categories) < 3:
        fig = go.Figure(
            data=[
                go.Bar(
                    x=categories,
                    y=values,
                    marker_color="#4338CA",
                    text=[f"{v:.1f} / 5" for v in values],
                    textposition="outside",
                )
            ]
        )
        fig.update_layout(
            title="Skill Category Proficiency",
            yaxis=dict(range=[0, 5.5], title="Average Rating (1–5)", gridcolor="#E2E8F0"),
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#FFFFFF",
            height=380,
        )
        return fig

    closed_categories = categories + [categories[0]]
    closed_values = values + [values[0]]

    fig = go.Figure(
        data=[
            go.Scatterpolar(
                r=closed_values,
                theta=closed_categories,
                fill="toself",
                fillcolor="rgba(67, 56, 202, 0.18)",
                line=dict(color="#4338CA", width=2.5),
                marker=dict(size=7, color="#4338CA"),
                hovertemplate="<b>%{theta}</b><br>Avg Proficiency: %{r:.2f} / 5<extra></extra>",
            )
        ]
    )

    fig.update_layout(
        title="Technical Skill Category Radar",
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 5], dtick=1, gridcolor="#E2E8F0"),
            angularaxis=dict(gridcolor="#E2E8F0"),
            bgcolor="#F8FAFC",
        ),
        paper_bgcolor="#FFFFFF",
        margin=dict(t=55, b=40, l=50, r=50),
        height=380,
    )
    return fig


def create_career_match_chart(recommendations: List[CareerRecommendation]) -> go.Figure:
    """Create a horizontal bar chart ranking recommended career matches."""
    ordered = list(reversed(recommendations))
    titles = [rec.title for rec in ordered]
    scores = [rec.match_score for rec in ordered]
    bar_colors = ["#059669" if rec.interest_aligned else "#4338CA" for rec in ordered]

    fig = go.Figure(
        data=[
            go.Bar(
                x=scores,
                y=titles,
                orientation="h",
                marker_color=bar_colors,
                text=[f"{s:.1f}%" for s in scores],
                textposition="outside",
                hovertemplate="<b>%{y}</b><br>Compatibility: %{x:.1f}%<extra></extra>",
            )
        ]
    )

    fig.update_layout(
        title="Top Career Path Compatibility",
        xaxis=dict(range=[0, 112], title="Match Score (%)", gridcolor="#E2E8F0"),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        margin=dict(t=55, b=45, l=180, r=30),
        height=360,
    )
    return fig


def create_skill_distribution_chart(skills_analysis: SkillAnalysis) -> go.Figure:
    """Create a donut chart showing technical skill distribution across categories."""
    labels = list(skills_analysis.category_counts.keys())
    values = list(skills_analysis.category_counts.values())

    fig = go.Figure(
        data=[
            go.Pie(
                labels=labels,
                values=values,
                hole=0.52,
                marker=dict(colors=["#4338CA", "#0284C7", "#059669", "#D97706", "#64748B"]),
                hovertemplate="<b>%{label}</b><br>Skills Selected: %{value} (%{percent})<extra></extra>",
            )
        ]
    )

    fig.update_layout(
        title="Skill Portfolio Distribution",
        paper_bgcolor="#FFFFFF",
        margin=dict(t=55, b=25, l=20, r=20),
        height=360,
    )
    return fig
