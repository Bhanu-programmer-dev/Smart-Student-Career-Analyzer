"""Career recommendation engine combining skills, interests, and subject alignment."""

from typing import Dict, List

from analyzer.catalog import CAREER_TRACKS
from analyzer.models import AcademicSummary, CareerRecommendation, StudentProfile


def recommend_careers(
    profile: StudentProfile,
    academics: AcademicSummary,
    top_n: int = 5,
) -> List[CareerRecommendation]:
    """Score and rank career tracks based on technical skills, interests, and marks."""
    skill_map: Dict[str, int] = {skill.name: skill.proficiency for skill in profile.skills}
    interest_set = set(profile.career_interests)

    recommendations: List[CareerRecommendation] = []

    for title, spec in CAREER_TRACKS.items():
        core_skills = spec["core_skills"]
        bonus_skills = spec["bonus_skills"]
        key_keywords = spec["key_subjects"]

        # 1. Core skill coverage weighted by proficiency (up to 60 points)
        core_points = 0.0
        matched_skills: List[str] = []
        missing_skills: List[str] = []

        for req in core_skills:
            prof = skill_map.get(req, 0)
            if prof > 0:
                matched_skills.append(req)
                core_points += (prof / 5.0)
            else:
                missing_skills.append(req)

        core_score = (core_points / max(1, len(core_skills))) * 60.0

        # 2. Bonus skill alignment (up to 15 points)
        bonus_points = 0.0
        for bonus in bonus_skills:
            prof = skill_map.get(bonus, 0)
            if prof > 0:
                matched_skills.append(bonus)
                bonus_points += (prof / 5.0)
        bonus_score = (bonus_points / max(1, len(bonus_skills))) * 15.0

        # 3. Student career interest boost (15 points)
        interest_aligned = title in interest_set
        interest_score = 15.0 if interest_aligned else 0.0

        # 4. Relevant academic subject performance (up to 10 points)
        relevant_subjects = [
            subj
            for subj in profile.subjects
            if any(kw in subj.subject.lower() for kw in key_keywords)
        ]
        if relevant_subjects:
            avg_relevant = sum(s.marks for s in relevant_subjects) / len(relevant_subjects)
            academic_score = (avg_relevant / 100.0) * 10.0
            relevant_subject_names = [f"{s.subject} ({s.marks:.0f}%)" for s in relevant_subjects]
        else:
            academic_score = (academics.percentage / 100.0) * 7.0
            relevant_subject_names = ["Overall Academic Percentage"]

        total_score = round(min(100.0, core_score + bonus_score + interest_score + academic_score), 1)

        recommendations.append(
            CareerRecommendation(
                title=title,
                domain=spec["domain"],
                match_score=total_score,
                interest_aligned=interest_aligned,
                summary=spec["summary"],
                matched_skills=matched_skills,
                missing_skills=missing_skills,
                relevant_subjects=relevant_subject_names,
                next_steps=spec["next_steps"],
            )
        )

    recommendations.sort(
        key=lambda rec: (rec.match_score, rec.interest_aligned, len(rec.matched_skills)),
        reverse=True,
    )
    return recommendations[:top_n]
