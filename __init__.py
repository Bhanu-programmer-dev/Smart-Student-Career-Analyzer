"""Core package for the Smart Student Skill & Career Analyzer."""

from analyzer.metrics import analyze_academics, analyze_skills
from analyzer.models import (
    AcademicSummary,
    CareerRecommendation,
    PerformanceReport,
    SkillAnalysis,
    SkillRating,
    StudentProfile,
    SubjectMark,
)
from analyzer.recommender import recommend_careers
from analyzer.report import build_performance_report, report_to_markdown, report_to_text
from analyzer.validator import ValidationError, validate_student_profile

__all__ = [
    "AcademicSummary",
    "CareerRecommendation",
    "PerformanceReport",
    "SkillAnalysis",
    "SkillRating",
    "StudentProfile",
    "SubjectMark",
    "ValidationError",
    "analyze_academics",
    "analyze_skills",
    "build_performance_report",
    "recommend_careers",
    "report_to_markdown",
    "report_to_text",
    "validate_student_profile",
]
