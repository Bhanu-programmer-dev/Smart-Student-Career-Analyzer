"""Streamlit application entry point for Smart Student Skill & Career Analyzer."""

from typing import Dict, List, Tuple

import pandas as pd
import streamlit as st

from analyzer.catalog import (
    CAREER_INTEREST_OPTIONS,
    COURSES,
    DEFAULT_SUBJECTS_BY_COURSE,
    SKILL_CATEGORIES,
)
from analyzer.charts import (
    create_career_match_chart,
    create_skill_distribution_chart,
    create_skill_radar_chart,
    create_subject_marks_chart,
)
from analyzer.metrics import analyze_academics, analyze_skills
from analyzer.recommender import recommend_careers
from analyzer.report import build_performance_report, report_to_markdown, report_to_text
from analyzer.validator import ValidationError, validate_student_profile

st.set_page_config(
    page_title="Smart Student Skill & Career Analyzer",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        .main { background-color: #F8FAFC; }
        .stMetric {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            padding: 14px 16px;
            border-radius: 10px;
        }
        .section-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            padding: 18px 20px;
            border-radius: 10px;
            margin-bottom: 14px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def _init_session_state() -> None:
    """Initialize default subject table rows for first-time visitors."""
    if "subject_rows" not in st.session_state:
        default_course = COURSES[0]
        default_marks = [88, 82, 79, 91, 74]
        st.session_state.subject_rows = [
            {"Subject": subj, "Marks": mark}
            for subj, mark in zip(DEFAULT_SUBJECTS_BY_COURSE[default_course], default_marks)
        ]


def main() -> None:
    """Render the interactive Streamlit dashboard."""
    _init_session_state()

    st.title("Smart Student Skill & Career Analyzer")
    st.caption(
        "Evaluate academic marks, analyze technical skill readiness, and discover data-driven career paths."
    )

    with st.sidebar:
        st.header("Student Profile Input")

        student_name = st.text_input("Student Name", value="Aarav Sharma", placeholder="e.g., Priya Nair")
        course = st.selectbox("Course / Program", options=COURSES, index=0)
        semester = st.number_input("Current Semester", min_value=1, max_value=12, value=5, step=1)

        if st.button("Load Default Subjects for Course", use_container_width=True):
            st.session_state.subject_rows = [
                {"Subject": subj, "Marks": 78}
                for subj in DEFAULT_SUBJECTS_BY_COURSE.get(course, [])
            ]

        st.subheader("Career Interests")
        career_interests = st.multiselect(
            "Select 1 or more target roles",
            options=CAREER_INTEREST_OPTIONS,
            default=["Data Scientist / ML Engineer", "Backend Systems Engineer"],
        )

        st.subheader("Technical Skills")
        all_skills = [skill for skills in SKILL_CATEGORIES.values() for skill in skills]
        selected_skills = st.multiselect(
            "Select your technical skills",
            options=all_skills,
            default=["Python", "SQL", "Pandas & NumPy", "Git & GitHub", "DSA", "DBMS"],
        )

        skill_ratings: Dict[str, int] = {}
        if selected_skills:
            st.caption("Rate proficiency (1 = Beginner, 5 = Advanced)")
            for skill in selected_skills:
                skill_ratings[skill] = st.slider(
                    label=skill,
                    min_value=1,
                    max_value=5,
                    value=4 if skill in ("Python", "SQL", "Git & GitHub") else 3,
                    key=f"skill_{skill}",
                )

    st.subheader("Academic Subject Marks")
    st.caption("Edit subject names or marks below (0 to 100), or add extra rows.")

    subjects_df = pd.DataFrame(st.session_state.subject_rows)
    edited_df = st.data_editor(
        subjects_df,
        num_rows="dynamic",
        use_container_width=True,
        column_config={
            "Subject": st.column_config.TextColumn("Subject Name", required=True),
            "Marks": st.column_config.NumberColumn(
                "Marks (0–100)", min_value=0.0, max_value=100.0, step=1.0, format="%.1f"
            ),
        },
        key="subjects_editor",
    )

    subject_inputs: List[Tuple[str, float]] = []
    for _, row in edited_df.iterrows():
        subj_val = "" if pd.isna(row.get("Subject")) else str(row.get("Subject"))
        marks_val = 0.0 if pd.isna(row.get("Marks")) else row.get("Marks")
        if subj_val.strip() or marks_val != 0.0:
            subject_inputs.append((subj_val, marks_val))

    try:
        profile = validate_student_profile(
            name=student_name,
            course=course,
            semester=int(semester),
            subjects=subject_inputs,
            skill_ratings=skill_ratings,
            career_interests=career_interests,
        )
    except ValidationError as exc:
        st.error("Please fix the following input issues before viewing your analysis:")
        for msg in exc.errors:
            st.write(f"- {msg}")
        st.stop()
    except Exception as exc:  # pragma: no cover - defensive UI fallback
        st.error(f"An unexpected error occurred while processing your inputs: {exc}")
        st.stop()

    academics = analyze_academics(profile)
    skill_analysis = analyze_skills(profile)
    recommendations = recommend_careers(profile, academics, top_n=5)
    report = build_performance_report(profile, academics, skill_analysis, recommendations)

    # Top KPI summary strip
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    kpi1.metric(
        "Total Marks",
        f"{academics.total_marks:.1f} / {academics.max_total_marks:.0f}",
        f"{len(profile.subjects)} Subjects",
    )
    kpi2.metric(
        "Overall Percentage",
        f"{academics.percentage:.2f}%",
        academics.grade_label,
    )
    kpi3.metric(
        "Skill Readiness",
        f"{skill_analysis.average_proficiency:.1f} / 5.0",
        skill_analysis.top_category,
    )
    kpi4.metric(
        "Top Career Match",
        f"{recommendations[0].match_score:.1f}%",
        recommendations[0].title,
    )

    tab_overview, tab_skills, tab_careers, tab_report = st.tabs(
        [
            "Academic Overview",
            "Skill Analysis",
            "Career Recommendations",
            "Personalized Report",
        ]
    )

    with tab_overview:
        col_left, col_right = st.columns([3, 2])
        with col_left:
            st.plotly_chart(
                create_subject_marks_chart(profile, academics),
                use_container_width=True,
            )
        with col_right:
            st.markdown("### Academic Breakdown")
            st.write(f"**Student:** {profile.name}")
            st.write(f"**Program:** {profile.course} · Semester {profile.semester}")
            st.write(f"**Estimated GPA:** {academics.gpa_estimate:.2f} / 10.0")
            st.write(
                f"**Highest Score:** {academics.highest_subject.subject} ({academics.highest_subject.marks:.1f}%)"
            )
            st.write(
                f"**Lowest Score:** {academics.lowest_subject.subject} ({academics.lowest_subject.marks:.1f}%)"
            )
            st.write(f"**Consistency Index:** {academics.consistency_score:.1f} / 100")

            st.markdown("#### Subject Table")
            summary_table = pd.DataFrame(
                [
                    {
                        "Subject": s.subject,
                        "Marks": s.marks,
                        "Tier": "Distinction" if s.marks >= 80 else ("Proficient" if s.marks >= 65 else "Needs Focus"),
                    }
                    for s in profile.subjects
                ]
            )
            st.dataframe(summary_table, use_container_width=True, hide_index=True)

    with tab_skills:
        s_col1, s_col2 = st.columns(2)
        with s_col1:
            st.plotly_chart(create_skill_radar_chart(skill_analysis), use_container_width=True)
        with s_col2:
            st.plotly_chart(create_skill_distribution_chart(skill_analysis), use_container_width=True)

        st.markdown("### Skill Inventory & Readiness")
        skills_table = pd.DataFrame(
            [
                {
                    "Technical Skill": s.name,
                    "Category": s.category,
                    "Proficiency (1–5)": s.proficiency,
                    "Level": "Advanced" if s.proficiency >= 4 else ("Intermediate" if s.proficiency == 3 else "Developing"),
                }
                for s in sorted(profile.skills, key=lambda item: item.proficiency, reverse=True)
            ]
        )
        st.dataframe(skills_table, use_container_width=True, hide_index=True)

    with tab_careers:
        st.plotly_chart(create_career_match_chart(recommendations), use_container_width=True)

        st.markdown("### Detailed Career Path Breakdown")
        for idx, rec in enumerate(recommendations, start=1):
            badge = " · Selected Interest" if rec.interest_aligned else ""
            with st.expander(f"#{idx} {rec.title} — {rec.match_score:.1f}% Match{badge}", expanded=(idx == 1)):
                st.write(rec.summary)
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown("**Matched Skills**")
                    st.write(", ".join(rec.matched_skills) if rec.matched_skills else "None yet")
                    st.markdown("**Relevant Subjects**")
                    st.write(", ".join(rec.relevant_subjects))
                with c2:
                    st.markdown("**Missing Core Skills (Gaps)**")
                    st.write(", ".join(rec.missing_skills) if rec.missing_skills else "All core skills covered!")
                    st.markdown("**Recommended Next Steps**")
                    for step in rec.next_steps:
                        st.write(f"- {step}")

    with tab_report:
        st.markdown("### Personalized Student Performance Report")
        r_col1, r_col2 = st.columns(2)
        with r_col1:
            st.markdown("#### Key Strengths")
            for item in report.strengths:
                st.success(item)
        with r_col2:
            st.markdown("#### Areas for Improvement")
            for item in report.areas_for_improvement:
                st.warning(item)

        st.markdown("#### Personalized Action Plan")
        for idx, step in enumerate(report.action_plan, start=1):
            st.write(f"{idx}. {step}")

        md_report = report_to_markdown(report)
        txt_report = report_to_text(report)

        dl1, dl2 = st.columns(2)
        with dl1:
            st.download_button(
                label="Download Report (Markdown .md)",
                data=md_report,
                file_name=f"{profile.name.lower().replace(' ', '_')}_career_report.md",
                mime="text/markdown",
                use_container_width=True,
            )
        with dl2:
            st.download_button(
                label="Download Report (Plain Text .txt)",
                data=txt_report,
                file_name=f"{profile.name.lower().replace(' ', '_')}_career_report.txt",
                mime="text/plain",
                use_container_width=True,
            )


if __name__ == "__main__":
    main()
