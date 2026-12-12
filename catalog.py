"""Curated catalog of courses, skills, subjects, and career paths (no external APIs)."""

from typing import Dict, List, TypedDict


class CareerTrackSpec(TypedDict):
    """Schema describing a career track in the local knowledge base."""

    domain: str
    summary: str
    core_skills: List[str]
    bonus_skills: List[str]
    key_subjects: List[str]
    next_steps: List[str]


COURSES: List[str] = [
    "B.Tech Computer Science & Engineering",
    "B.E. Information Technology",
    "B.Sc. Computer Science",
    "BCA (Bachelor of Computer Applications)",
    "MCA (Master of Computer Applications)",
    "B.Tech Artificial Intelligence & Data Science",
    "B.Tech Electronics & Communication",
]

DEFAULT_SUBJECTS_BY_COURSE: Dict[str, List[str]] = {
    "B.Tech Computer Science & Engineering": [
        "Data Structures & Algorithms",
        "Database Management Systems",
        "Operating Systems",
        "Computer Networks",
        "Software Engineering",
    ],
    "B.E. Information Technology": [
        "Web Technologies",
        "Database Systems",
        "Computer Networks",
        "Object-Oriented Programming",
        "Cloud Computing",
    ],
    "B.Sc. Computer Science": [
        "Python Programming",
        "Discrete Mathematics",
        "Database Management",
        "Operating Systems",
        "Statistics & Probability",
    ],
    "BCA (Bachelor of Computer Applications)": [
        "Java Programming",
        "Web Development",
        "Database Management Systems",
        "Computer Architecture",
        "Software Testing",
    ],
    "MCA (Master of Computer Applications)": [
        "Advanced Algorithms",
        "Machine Learning",
        "Distributed Systems",
        "Full-Stack Engineering",
        "Information Security",
    ],
    "B.Tech Artificial Intelligence & Data Science": [
        "Machine Learning",
        "Linear Algebra & Statistics",
        "Python & Data Engineering",
        "Database Management Systems",
        "Deep Learning Foundations",
    ],
    "B.Tech Electronics & Communication": [
        "Digital Signal Processing",
        "Embedded Systems",
        "Microcontrollers & IoT",
        "Computer Networks",
        "C / C++ Programming",
    ],
}

SKILL_CATEGORIES: Dict[str, List[str]] = {
    "Programming Languages": ["Python", "Java", "C++", "JavaScript", "TypeScript", "SQL"],
    "Web & App Development": ["HTML/CSS", "React", "Node.js", "Django/Flask", "REST APIs", "Flutter"],
    "Data & AI": ["Pandas & NumPy", "Machine Learning", "Data Visualization", "Statistics", "TensorFlow/PyTorch"],
    "Cloud & DevOps": ["Git & GitHub", "Linux", "Docker", "AWS/GCP Basics", "CI/CD Pipelines"],
    "Core CS & Security": ["DSA", "DBMS", "System Design", "Cybersecurity Basics", "Networking"],
}

SKILL_TO_CATEGORY: Dict[str, str] = {
    skill: category
    for category, skills in SKILL_CATEGORIES.items()
    for skill in skills
}

CAREER_TRACKS: Dict[str, CareerTrackSpec] = {
    "Data Scientist / ML Engineer": {
        "domain": "Data & AI",
        "summary": "Builds predictive models, analyzes complex datasets, and deploys machine learning solutions.",
        "core_skills": ["Python", "Pandas & NumPy", "Machine Learning", "Statistics", "SQL"],
        "bonus_skills": ["Data Visualization", "TensorFlow/PyTorch", "Git & GitHub"],
        "key_subjects": ["machine learning", "statistics", "linear algebra", "python", "data", "mathematics"],
        "next_steps": [
            "Complete 2 end-to-end tabular or NLP projects with cross-validation.",
            "Practice SQL window functions and exploratory data analysis notebooks.",
            "Learn model evaluation metrics and basic experiment tracking.",
        ],
    },
    "Full-Stack Software Engineer": {
        "domain": "Web & App Development",
        "summary": "Designs responsive web frontends, scalable backend APIs, and relational/NoSQL data layers.",
        "core_skills": ["JavaScript", "HTML/CSS", "React", "Node.js", "SQL", "Git & GitHub"],
        "bonus_skills": ["TypeScript", "REST APIs", "Docker", "DBMS"],
        "key_subjects": ["web", "software engineering", "database", "object-oriented", "full-stack"],
        "next_steps": [
            "Build a full-stack CRUD application with authentication and clean API docs.",
            "Add TypeScript and automated unit/integration tests to a portfolio project.",
            "Deploy your app using containers or a free-tier cloud platform.",
        ],
    },
    "Backend Systems Engineer": {
        "domain": "Core CS & Systems",
        "summary": "Architects high-reliability APIs, databases, caching layers, and distributed services.",
        "core_skills": ["Python", "Java", "SQL", "REST APIs", "DSA", "DBMS"],
        "bonus_skills": ["Docker", "Linux", "System Design", "Git & GitHub"],
        "key_subjects": ["data structures", "algorithms", "database", "operating systems", "distributed"],
        "next_steps": [
            "Solve 100+ medium DSA problems focusing on trees, graphs, and dynamic programming.",
            "Design a rate-limited REST service with indexed PostgreSQL queries.",
            "Study caching, concurrency, and basic system design patterns.",
        ],
    },
    "Data Analyst / BI Developer": {
        "domain": "Data & Analytics",
        "summary": "Transforms raw operational data into clear dashboards, KPIs, and business recommendations.",
        "core_skills": ["SQL", "Python", "Data Visualization", "Pandas & NumPy", "Statistics"],
        "bonus_skills": ["DBMS", "Git & GitHub"],
        "key_subjects": ["statistics", "database", "data", "mathematics", "python"],
        "next_steps": [
            "Create 3 interactive analytical dashboards answering real business questions.",
            "Master SQL joins, CTEs, aggregations, and data cleaning workflows.",
            "Practice presenting data insights in concise executive summaries.",
        ],
    },
    "Cloud & DevOps Engineer": {
        "domain": "Cloud & Infrastructure",
        "summary": "Automates CI/CD pipelines, manages Linux infrastructure, and scales containerized workloads.",
        "core_skills": ["Linux", "Git & GitHub", "Docker", "CI/CD Pipelines", "AWS/GCP Basics"],
        "bonus_skills": ["Python", "Networking", "System Design"],
        "key_subjects": ["cloud", "operating systems", "computer networks", "distributed"],
        "next_steps": [
            "Containerize a multi-service web app with Docker and automated GitHub Actions.",
            "Practice Linux shell scripting, process monitoring, and networking diagnostics.",
            "Explore Infrastructure-as-Code fundamentals on a free cloud sandbox.",
        ],
    },
    "Cybersecurity Analyst": {
        "domain": "Security & Networking",
        "summary": "Protects networks and applications by identifying vulnerabilities, threats, and misconfigurations.",
        "core_skills": ["Networking", "Linux", "Cybersecurity Basics", "Python"],
        "bonus_skills": ["Operating Systems", "SQL", "Git & GitHub", "REST APIs"],
        "key_subjects": ["networks", "security", "operating systems", "architecture"],
        "next_steps": [
            "Learn OWASP Top 10 web vulnerabilities and secure coding remediation.",
            "Practice packet analysis and Linux system hardening in a local lab.",
            "Document security audit findings clearly in structured reports.",
        ],
    },
    "Mobile App Developer": {
        "domain": "Mobile Engineering",
        "summary": "Builds smooth, offline-resilient Android and cross-platform mobile applications.",
        "core_skills": ["Flutter", "Java", "REST APIs", "Git & GitHub"],
        "bonus_skills": ["JavaScript", "TypeScript", "DBMS", "HTML/CSS"],
        "key_subjects": ["java", "object-oriented", "software engineering", "mobile", "web"],
        "next_steps": [
            "Publish a cross-platform mobile app consuming a public REST API.",
            "Implement local state persistence, form validation, and responsive layouts.",
            "Profile app rendering performance and write widget tests.",
        ],
    },
    "Embedded & IoT Engineer": {
        "domain": "Hardware & Firmware",
        "summary": "Develops firmware, sensor pipelines, and low-latency software for connected hardware devices.",
        "core_skills": ["C++", "Linux", "Networking", "Python"],
        "bonus_skills": ["DSA", "Git & GitHub", "Cybersecurity Basics"],
        "key_subjects": ["embedded", "microcontrollers", "iot", "signal processing", "architecture", "c / c++"],
        "next_steps": [
            "Build a sensor telemetry prototype using C/C++ and MQTT or serial logging.",
            "Deepen memory management, interrupt handling, and RTOS fundamentals.",
            "Combine hardware telemetry with a lightweight Python dashboard.",
        ],
    },
}

CAREER_INTEREST_OPTIONS: List[str] = list(CAREER_TRACKS.keys())
