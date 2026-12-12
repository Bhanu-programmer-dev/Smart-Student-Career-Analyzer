"""Personalized student performance report builder and exporters."""

from datetime import date
from typing import List

from analyzer.models import (
    AcademicSummary,
    CareerRecommendation,
    PerformanceReport,
    SkillAnalysis,
    StudentProfile,
)


def build_performance_report(
    profile: StudentProfile,
    academics: AcademicSummary,
    skills: SkillAnalysis,
    recommendations: List[CareerRecommendation],
) -> PerformanceReport:
    """Synthesize strengths, improvement areas, and an actionable study plan."""
    strengths: List[str] = []
    areas_for_improvement: List[str] = []
    action_plan: List[str] = []

    # Academic strengths & gaps
    if academics.percentage >= 80:
        strengths.append(
            f"Strong overall academic standing at {academics.percentage:.1f}% ({academics.grade_label})."
        )
    elif academics.percentage >= 65:
        strengths.append(
            f"Solid academic foundation with {academics.percentage:.1f}% across {len(profile.subjects)} subjects."
        )
    else:
        areas_for_improvement.append(
            f"Overall percentage ({academics.percentage:.1f}%) has room to grow; target 70%+ through weekly practice."
        )

    strengths.append(
        f"Top academic subject is {academics.highest_subject.subject} ({academics.highest_subject.marks:.1f}/100)."
    )

    if academics.consistency_score >= 82:
        strengths.append(
            f"High score consistency across subjects (Consistency Index: {academics.consistency_score:.1f}/100)."
        )
    else:
        areas_for_improvement.append(
            f"Marks vary significantly between {academics.highest_subject.subject} and {academics.lowest_subject.subject}."
        )

    if academics.improvement_subjects:
        low_list = ", ".join(f"{s.subject} ({s.marks:.0f})" for s in academics.improvement_subjects[:3])
        areas_for_improvement.append(f"Prioritize core revision in: {low_list}.")
    elif academics.lowest_subject.marks < 75:
        areas_for_improvement.append(
            f"Boost {academics.lowest_subject.subject} ({academics.lowest_subject.marks:.0f}/100) into distinction range."
        )

    # Technical skill strengths & gaps
    if skills.strong_skills:
        top_names = ", ".join(f"{s.name} ({s.proficiency}/5)" for s in skills.strong_skills[:4])
        strengths.append(f"Advanced technical readiness in {top_names}.")
    else:
        areas_for_improvement.append(
            "Elevate at least 2 core technical skills to proficiency level 4 or 5 through hands-on projects."
        )

    strengths.append(
        f"Strongest skill cluster: {skills.top_category} (avg {skills.category_averages[skills.top_category]:.1f}/5)."
    )

    if skills.developing_skills:
        dev_names = ", ".join(s.name for s in skills.developing_skills[:4])
        areas_for_improvement.append(f"Foundational skills needing guided practice: {dev_names}.")

    # Career-driven gap & action plan
    if recommendations:
        best_fit = recommendations[0]
        if best_fit.missing_skills:
            missing = ", ".join(best_fit.missing_skills[:4])
            areas_for_improvement.append(
                f"To unlock higher readiness for {best_fit.title}, close skill gaps in: {missing}."
            )
            action_plan.append(
                f"Weeks 1–3: Learn core fundamentals of {best_fit.missing_skills[0]} and apply it in a mini-project."
            )
        else:
            action_plan.append(
                f"Weeks 1–3: Build a capstone portfolio project tailored for {best_fit.title}."
            )

        action_plan.extend(best_fit.next_steps[:2])

    if academics.lowest_subject.marks < 70:
        action_plan.append(
            f"Dedicate 3 focused study blocks/week to past papers and concept drills in {academics.lowest_subject.subject}."
        )
    else:
        action_plan.append(
            "Maintain strong semester momentum and document your projects clearly on GitHub with READMEs."
        )

    return PerformanceReport(
        generated_on=date.today().isoformat(),
        profile=profile,
        academics=academics,
        skills=skills,
        recommendations=recommendations,
        strengths=strengths,
        areas_for_improvement=areas_for_improvement,
        action_plan=action_plan,
    )


def report_to_markdown(report: PerformanceReport) -> str:
    """Format a PerformanceReport into a clean Markdown document for download."""
    lines = [
        "# Smart Student Skill & Career Performance Report",
        "",
        f"**Generated On:** {report.generated_on}",
        f"**Student Name:** {report.profile.name}",
        f"**Course:** {report.profile.course}",
        f"**Semester:** {report.profile.semester}",
        f"**Career Interests:** {', '.join(report.profile.career_interests)}",
        "",
        "## 1. Academic Summary",
        f"- **Total Marks:** {report.academics.total_marks:.1f} / {report.academics.max_total_marks:.0f}",
        f"- **Overall Percentage:** {report.academics.percentage:.2f}%",
        f"- **Performance Tier:** {report.academics.grade_label}",
        f"- **Estimated GPA (10-pt):** {report.academics.gpa_estimate:.2f}",
        f"- **Highest Subject:** {report.academics.highest_subject.subject} ({report.academics.highest_subject.marks:.1f}/100)",
        f"- **Lowest Subject:** {report.academics.lowest_subject.subject} ({report.academics.lowest_subject.marks:.1f}/100)",
        "",
        "### Subject-Wise Marks",
        "| Subject | Marks | Status |",
        "|---|---:|---|",
    ]
    for subj in report.profile.subjects:
        status = "Distinction" if subj.marks >= 80 else ("Proficient" if subj.marks >= 65 else "Needs Focus")
        lines.append(f"| {subj.subject} | {subj.marks:.1f} / 100 | {status} |")

    lines.extend(
        [
            "",
            "## 2. Technical Skill Analysis",
            f"- **Skills Selected:** {report.skills.total_skills}",
            f"- **Average Proficiency:** {report.skills.average_proficiency:.2f} / 5.0",
            f"- **Top Skill Domain:** {report.skills.top_category}",
            "",
            "| Skill | Category | Proficiency |",
            "|---|---|---:|",
        ]
    )
    for skill in sorted(report.profile.skills, key=lambda s: s.proficiency, reverse=True):
        lines.append(f"| {skill.name} | {skill.category} | {skill.proficiency} / 5 |")

    lines.extend(["", "## 3. Recommended Career Paths"])
    for idx, rec in enumerate(report.recommendations, start=1):
        matched = ", ".join(rec.matched_skills) if rec.matched_skills else "None yet"
        missing = ", ".join(rec.missing_skills) if rec.missing_skills else "No core gaps"
        lines.extend(
            [
                f"### {idx}. {rec.title} — {rec.match_score:.1f}% Match",
                f"- **Domain:** {rec.domain}",
                f"- **Summary:** {rec.summary}",
                f"- **Matched Skills:** {matched}",
                f"- **Skills to Develop:** {missing}",
            ]
        )

    lines.extend(["", "## 4. Key Strengths"])
    for item in report.strengths:
        lines.append(f"- {item}")

    lines.extend(["", "## 5. Areas for Improvement"])
    for item in report.areas_for_improvement:
        lines.append(f"- {item}")

    lines.extend(["", "## 6. Personalized Action Plan"])
    for idx, step in enumerate(report.action_plan, start=1):
        lines.append(f"{idx}. {step}")

    return "\n".join(lines) + "\n"


def report_to_text(report: PerformanceReport) -> str:
    """Format a PerformanceReport into clean plain text."""
    md = report_to_markdown(report)
    return md.replace("# ", "").replace("## ", "").replace("### ", "").replace("**", "")
