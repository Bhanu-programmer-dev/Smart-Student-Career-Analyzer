"""Unit tests for the Smart Student Skill & Career Analyzer core logic."""

import unittest

from analyzer.metrics import analyze_academics, analyze_skills
from analyzer.recommender import recommend_careers
from analyzer.report import build_performance_report, report_to_markdown, report_to_text
from analyzer.validator import ValidationError, validate_student_profile


class TestStudentAnalyzer(unittest.TestCase):
    """Verify validation, metrics, career matching, and report generation."""

    def setUp(self) -> None:
        self.valid_profile = validate_student_profile(
            name="Aarav Sharma",
            course="B.Tech Computer Science & Engineering",
            semester=5,
            subjects=[
                ("Data Structures & Algorithms", 88),
                ("Database Management Systems", 84),
                ("Operating Systems", 78),
                ("Computer Networks", 90),
                ("Software Engineering", 60),
            ],
            skill_ratings={
                "Python": 5,
                "SQL": 4,
                "Pandas & NumPy": 4,
                "Machine Learning": 3,
                "Git & GitHub": 4,
            },
            career_interests=["Data Scientist / ML Engineer"],
        )

    def test_academic_totals_and_percentage(self) -> None:
        summary = analyze_academics(self.valid_profile)
        self.assertEqual(summary.total_marks, 400.0)
        self.assertEqual(summary.max_total_marks, 500.0)
        self.assertEqual(summary.percentage, 80.0)
        self.assertEqual(summary.highest_subject.subject, "Computer Networks")
        self.assertEqual(summary.lowest_subject.subject, "Software Engineering")
        self.assertEqual(len(summary.improvement_subjects), 1)

    def test_skill_analysis_and_career_recommendation(self) -> None:
        academics = analyze_academics(self.valid_profile)
        skills = analyze_skills(self.valid_profile)
        self.assertEqual(skills.total_skills, 5)
        self.assertAlmostEqual(skills.average_proficiency, 4.0)

        recs = recommend_careers(self.valid_profile, academics, top_n=3)
        self.assertEqual(len(recs), 3)
        self.assertEqual(recs[0].title, "Data Scientist / ML Engineer")
        self.assertTrue(recs[0].interest_aligned)
        self.assertIn("Statistics", recs[0].missing_skills)

    def test_report_generation_outputs(self) -> None:
        academics = analyze_academics(self.valid_profile)
        skills = analyze_skills(self.valid_profile)
        recs = recommend_careers(self.valid_profile, academics, top_n=3)
        report = build_performance_report(self.valid_profile, academics, skills, recs)

        self.assertGreaterEqual(len(report.strengths), 2)
        self.assertGreaterEqual(len(report.areas_for_improvement), 1)
        self.assertGreaterEqual(len(report.action_plan), 2)

        md = report_to_markdown(report)
        txt = report_to_text(report)
        self.assertIn("Aarav Sharma", md)
        self.assertIn("Data Scientist / ML Engineer", txt)

    def test_validation_rejects_invalid_inputs(self) -> None:
        with self.assertRaises(ValidationError) as ctx:
            validate_student_profile(
                name=" ",
                course="B.Tech CSE",
                semester=15,
                subjects=[("Math", 105), ("Math", 80)],
                skill_ratings={},
                career_interests=[],
            )
        errors = ctx.exception.errors
        self.assertGreaterEqual(len(errors), 5)


if __name__ == "__main__":
    unittest.main()
