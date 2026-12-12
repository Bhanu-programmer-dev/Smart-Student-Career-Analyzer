"""Input validation and structured error handling for student inputs."""

import re
from typing import Iterable, List, Mapping, Sequence, Tuple

from analyzer.catalog import CAREER_TRACKS, SKILL_TO_CATEGORY
from analyzer.models import SkillRating, StudentProfile, SubjectMark


class ValidationError(ValueError):
    """Raised when one or more student profile inputs fail validation."""

    def __init__(self, errors: Sequence[str]) -> None:
        self.errors = list(errors)
        super().__init__("\n".join(self.errors))


def validate_student_profile(
    name: str,
    course: str,
    semester: int,
    subjects: Iterable[Tuple[str, float]],
    skill_ratings: Mapping[str, int],
    career_interests: Sequence[str],
) -> StudentProfile:
    """Validate and normalize raw form inputs into a StudentProfile."""
    errors: List[str] = []

    clean_name = " ".join(name.strip().split())
    if not clean_name:
        errors.append("Student name cannot be empty.")
    elif len(clean_name) < 2:
        errors.append("Student name must be at least 2 characters long.")
    elif not re.fullmatch(r"[A-Za-z][A-Za-z\s.\-']*", clean_name):
        errors.append(
            "Student name should only contain letters, spaces, periods, hyphens, or apostrophes."
        )

    clean_course = course.strip()
    if not clean_course:
        errors.append("Please select or enter a valid course name.")

    if not isinstance(semester, int) or semester < 1 or semester > 12:
        errors.append("Semester must be a whole number between 1 and 12.")

    parsed_subjects: List[SubjectMark] = []
    seen_subjects = set()
    for idx, (raw_subject, raw_marks) in enumerate(subjects, start=1):
        subj_name = " ".join(str(raw_subject).strip().split())
        if not subj_name:
            errors.append(f"Subject #{idx} must have a non-empty name.")
            continue

        normalized_key = subj_name.lower()
        if normalized_key in seen_subjects:
            errors.append(f"Duplicate subject detected: '{subj_name}'. Subject names must be unique.")
            continue
        seen_subjects.add(normalized_key)

        try:
            numeric_marks = float(raw_marks)
        except (TypeError, ValueError):
            errors.append(f"Marks for '{subj_name}' must be a valid number.")
            continue

        if numeric_marks < 0 or numeric_marks > 100:
            errors.append(f"Marks for '{subj_name}' must be between 0 and 100.")
            continue

        parsed_subjects.append(SubjectMark(subject=subj_name, marks=round(numeric_marks, 2)))

    if len(parsed_subjects) < 3:
        errors.append("Please enter at least 3 valid subjects to generate a reliable analysis.")

    parsed_skills: List[SkillRating] = []
    for skill_name, proficiency in skill_ratings.items():
        clean_skill = skill_name.strip()
        if not clean_skill:
            continue
        if not isinstance(proficiency, int) or proficiency < 1 or proficiency > 5:
            errors.append(f"Proficiency for skill '{clean_skill}' must be between 1 and 5.")
            continue
        category = SKILL_TO_CATEGORY.get(clean_skill, "Other Technical Skills")
        parsed_skills.append(SkillRating(name=clean_skill, category=category, proficiency=proficiency))

    if not parsed_skills:
        errors.append("Please select and rate at least 1 technical skill.")

    valid_interests: List[str] = []
    for interest in career_interests:
        clean_interest = interest.strip()
        if clean_interest in CAREER_TRACKS and clean_interest not in valid_interests:
            valid_interests.append(clean_interest)

    if not valid_interests:
        errors.append("Please select at least 1 career interest.")

    if errors:
        raise ValidationError(errors)

    return StudentProfile(
        name=clean_name,
        course=clean_course,
        semester=semester,
        subjects=parsed_subjects,
        skills=parsed_skills,
        career_interests=valid_interests,
    )
