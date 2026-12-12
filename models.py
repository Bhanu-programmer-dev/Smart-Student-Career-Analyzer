"""Data models for the Smart Student Skill & Career Analyzer."""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(frozen=True)
class SubjectMark:
    """Represents a single academic subject and marks scored out of 100."""

    subject: str
    marks: float
    max_marks: float = 100.0


@dataclass(frozen=True)
class SkillRating:
    """Represents a technical skill and self-assessed proficiency (1 to 5)."""

    name: str
    category: str
    proficiency: int  # 1 = Beginner, 5 = Advanced


@dataclass(frozen=True)
class StudentProfile:
    """Validated student input profile used across the analysis pipeline."""

    name: str
    course: str
    semester: int
    subjects: List[SubjectMark]
    skills: List[SkillRating]
    career_interests: List[str]


@dataclass(frozen=True)
class AcademicSummary:
    """Calculated academic totals, percentage, grade tier, and subject insights."""

    total_marks: float
    max_total_marks: float
    percentage: float
    grade_label: str
    gpa_estimate: float
    highest_subject: SubjectMark
    lowest_subject: SubjectMark
    consistency_score: float
    strong_subjects: List[SubjectMark] = field(default_factory=list)
    improvement_subjects: List[SubjectMark] = field(default_factory=list)


@dataclass(frozen=True)
class SkillAnalysis:
    """Aggregated evaluation of a student's technical skill portfolio."""

    total_skills: int
    average_proficiency: float
    category_averages: Dict[str, float]
    category_counts: Dict[str, int]
    top_category: str
    strong_skills: List[SkillRating] = field(default_factory=list)
    developing_skills: List[SkillRating] = field(default_factory=list)


@dataclass(frozen=True)
class CareerRecommendation:
    """Ranked career path recommendation with skill gap breakdown."""

    title: str
    domain: str
    match_score: float
    interest_aligned: bool
    summary: str
    matched_skills: List[str]
    missing_skills: List[str]
    relevant_subjects: List[str]
    next_steps: List[str]


@dataclass(frozen=True)
class PerformanceReport:
    """Complete personalized student skill and career performance report."""

    generated_on: str
    profile: StudentProfile
    academics: AcademicSummary
    skills: SkillAnalysis
    recommendations: List[CareerRecommendation]
    strengths: List[str]
    areas_for_improvement: List[str]
    action_plan: List[str]
