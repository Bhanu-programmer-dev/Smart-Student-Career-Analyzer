# Smart Student Skill & Career Analyzer
https://share.google/niEhWnsiuv0ToLTvy
An interactive, beginner-friendly Python and Streamlit dashboard that helps college students evaluate their academic performance, analyze technical skill readiness, discover aligned career paths, and generate a personalized performance report—without relying on any paid APIs or external services.

---

## Features

1. **Clean Student Dashboard**: Interactive sidebar profile builder and tabular subject marks editor powered by Streamlit.
2. **Automatic Academic Calculations**: Computes total marks, maximum marks, overall percentage, estimated 10-point GPA, grade tier, highest/lowest subjects, and score consistency.
3. **Technical Skill Analysis**: Evaluates proficiency across five categories (Programming Languages, Web & App Development, Data & AI, Cloud & DevOps, Core CS & Security).
4. **Career Path Recommendations**: Weighted rule-based matching engine combining technical skills, proficiency ratings, career interests, and relevant academic subjects to rank top career paths and pinpoint skill gaps.
5. **Strengths & Areas for Improvement**: Automatically highlights high-performing subjects, top skill clusters, and targeted focus areas.
6. **Interactive Plotly Visualizations**:
   - Subject-wise marks bar chart with student average and distinction benchmark lines
   - Technical skill category polar radar chart
   - Career path compatibility horizontal bar chart
   - Skill portfolio category donut chart
7. **Personalized Performance Report Export**: Generates a structured study and career action plan downloadable as `.md` (Markdown) or `.txt` (Plain Text).
8. **Input Validation & Error Handling**: Validates student names, semester bounds, unique subject names, 0–100 marks limits, and required selections with clear error messages.

---

## Project Structure

```text
smart-student-career-analyzer/
├── app.py                     # Main Streamlit dashboard UI
├── analyzer/
│   ├── __init__.py            # Package exports
│   ├── models.py              # Dataclasses for inputs, summaries, and reports
│   ├── catalog.py             # Curated courses, skills, and career track specs
│   ├── validator.py           # Input validation and ValidationError handling
│   ├── metrics.py             # Marks totals, percentage, GPA, and skill metrics
│   ├── recommender.py         # Career compatibility scoring and skill gap engine
│   ├── charts.py              # Plotly chart builders
│   └── report.py              # Personalized performance report & exporters
├── tests/
│   └── test_analyzer.py       # Unit tests using Python's built-in unittest
├── requirements.txt           # Python dependencies
├── .gitignore                 # Git ignore rules
└── README.md                  # Project documentation
```

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/smart-student-career-analyzer.git
cd smart-student-career-analyzer
```

### 2. Create and Activate a Virtual Environment

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Streamlit server from the project root:

```bash
streamlit run app.py
```

The dashboard will open automatically in your browser at `http://localhost:8501`.

---

## Running Unit Tests

Verify all validation, academic calculations, career matching, and report formatting logic using Python's built-in test runner:

```bash
python -m unittest discover -s tests -v
```

---

## Tech Stack

- **Language:** Python 3.10+
- **Web UI Framework:** Streamlit
- **Data Visualization:** Plotly
- **Tabular Data:** Pandas
- **Testing:** `unittest` (Standard Library)
