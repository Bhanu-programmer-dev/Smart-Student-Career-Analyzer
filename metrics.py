"""Academic and technical skill analysis logic."""

from collections import defaultdict
import statistics
from typing import Dict, List

from analyzer.models import AcademicSummary, SkillAnalysis, StudentProfile


def _grade_from_percentage(percentage: float) -> tuple[str, float]:
    """Convert percentage into an academic grade label and estimated 10-point GPA."""
    if percentage >= 90:
        return "A+ (Outstanding)", round(min(10.0, percentage / 10.0 + 0.3), 2)
    if percentage >= 80:
        return "A (Distinction)", round(percentage / 10.0 + 0.2, 2)
    if percentage >= 70:
        return "B+ (First Class)", round(percentage / 10.0 + 0.1, 2)
    if percentage >= 60:
        return "B (Above Average)", round(percentage / 10.0, 2)
    if percentage >= 50:
        return "C (Satisfactory)", round(percentage / 10.0, 2)
    return "Needs Improvement", round(max(0.0, percentage / 10.0), 2)


def analyze_academics(profile: StudentProfile) -> AcademicSummary:
    """Compute total marks, percentage, consistency, and subject strengths."""
    total_marks = round(sum(item.marks for item in profile.subjects), 2)
    max_total_marks = round(sum(item.max_marks for item in profile.subjects), 2)
    percentage = round((total_marks / max_total_marks) * 100.0, 2) if max_total_marks > 0 else 0.0

    grade_label, gpa_estimate = _grade_from_percentage(percentage)

    sorted_subjects = sorted(profile.subjects, key=lambda s: s.marks, reverse=True)
    highest_subject = sorted_subjects[0]
    lowest_subject = sorted_subjects[-1]

    marks_list = [s.marks for s in profile.subjects]
    std_dev = statistics.pstdev(marks_list) if len(marks_list) > 1 else 0.0
    consistency_score = round(max(0.0, min(100.0, 100.0 - std_dev * 2.0)), 1)

    strong_subjects = [s for s in sorted_subjects if s.marks >= 75.0]
    improvement_subjects = [s for s in sorted(profile.subjects, key=lambda s: s.marks) if s.marks < 65.0]

    return AcademicSummary(
        total_marks=total_marks,
        max_total_marks=max_total_marks,
        percentage=percentage,
        grade_label=grade_label,
        gpa_estimate=gpa_estimate,
        highest_subject=highest_subject,
        lowest_subject=lowest_subject,
        consistency_score=consistency_score,
        strong_subjects=strong_subjects,
        improvement_subjects=improvement_subjects,
    )


def analyze_skills(profile: StudentProfile) -> SkillAnalysis:
    """Evaluate technical skill proficiency across categories."""
    total_skills = len(profile.skills)
    avg_proficiency = round(
        sum(s.proficiency for s in profile.skills) / total_skills, 2
    ) if total_skills else 0.0

    grouped: Dict[str, List[int]] = defaultdict(list)
    for skill in profile.skills:
        grouped[skill.category].append(skill.proficiency)

    category_averages: Dict[str, float] = {
        cat: round(sum(vals) / len(vals), 2)
        for cat, vals in grouped.items()
    }
    category_counts: Dict[str, int] = {
        cat: len(vals)
        for cat, vals in grouped.items()
    }

    top_category = max(
        category_averages.keys(),
        key=lambda cat: (category_averages[cat], category_counts[cat]),
    )

    sorted_skills = sorted(profile.skills, key=lambda s: s.proficiency, reverse=True)
    strong_skills = [s for s in sorted_skills if s.proficiency >= 4]
    developing_skills = [s for s in sorted(profile.skills, key=lambda s: s.proficiency) if s.proficiency <= 2]

    return SkillAnalysis(
        total_skills=total_skills,
        average_proficiency=avg_proficiency,
        category_averages=category_averages,
        category_counts=category_counts,
        top_category=top_category,
        strong_skills=strong_skills,
        developing_skills=developing_skills,
    )
