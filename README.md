# AI Career Match -- Smart Career & Job Recommendation System

AI Career Match is a Django-based career and job recommendation web
application. It is designed to help students, fresh graduates, and job
seekers understand how their skills align with job requirements.

The system reads skills from an uploaded PDF resume (or manually entered
skills), compares them with a dataset of **15,000+ job postings**, and
presents job match percentages, matched and missing skills, and a
learning roadmap.

> **Project type:** MCA Mini Project\
> **Institution:** Teerthanker Mahaveer University, Moradabad\
> **Methodology:** Agile / Incremental Development

## Problem Statement

Students and job seekers often find it difficult to identify which
skills are required for different job roles. Comparing job descriptions
manually takes time, and the same skill may appear under different
names. Candidates may also struggle to understand which skills they are
missing and what they should learn next.

AI Career Match aims to bring resume skill extraction, job matching,
skill-gap analysis, and career guidance together in one platform.

## Key Features

-   **User authentication:** Registration, login, and secure sessions.
-   **Resume analysis:** Extracts text and skills from PDF resumes.
-   **Manual skill entry:** Supports entering skills without uploading a
    resume.
-   **Job recommendations:** Compares candidate skills with job
    requirements in a dataset of 15,000+ job postings.
-   **Job match percentage:** Displays a compatibility percentage for
    recommended jobs.
-   **Matched and missing skills:** Explains which required skills are
    present and which are missing.
-   **Skill-gap analysis:** Highlights areas where candidates can
    improve.
-   **Learning roadmap:** Organizes missing skills into learning
    guidance.
-   **AI Career Assistant:** Provides career-related responses using a
    rule-based chatbot.
-   **Dashboard and analytics:** Displays profile, job recommendations,
    and skill charts.
-   **Responsive interface:** Uses Bootstrap 5 for responsive pages and
    forms.

## How It Works

1.  The user registers or logs in.
2.  The user uploads a PDF resume or enters skills manually.
3.  The application extracts skills from the resume.
4.  Skill names are normalized to support consistent comparison.
5.  Candidate skills are compared with the required skills in the
    job-postings dataset.
6.  The system calculates a job match percentage and identifies matched
    and missing skills.
7.  Recommended jobs, skill-gap insights, and a learning roadmap are
    presented to the user.

### Matching Logic

The project uses rule-based weighted skill matching.

For a simple match calculation:

``` text
Match % = (Number of matched required skills / Total required skills) × 100
```

Where:

-   `U` = User skills
-   `R` = Skills required by a job
-   Matched skills = `U ∩ R`
-   Missing skills = `R − U`

**Example**

A job requires: Python, SQL, Django, Git\
Candidate has: Python, Django, HTML

-   Matched skills: Python, Django
-   Missing skills: SQL, Git
-   Match percentage: 2 / 4 × 100 = **50%**

The exact recommendations depend on the dataset, skill vocabulary, and
matching rules.

## Technology Stack

  Technology                    Purpose
  ----------------------------- ---------------------------------------
  Python                        Application and backend logic
  Django                        Web framework
  Pandas                        Dataset handling and preparation
  PyPDF2                        Reading text from PDF resumes
  SQLite                        Local database
  HTML / CSS                    Web page structure and styling
  Bootstrap 5                   Responsive UI components
  JavaScript                    Frontend interactivity
  Chart.js                      Skill charts and visualizations
  Regex / Rule-based patterns   Skill extraction and matching support

## Methodology

The project follows an Agile / incremental approach:

1.  Requirement analysis
2.  Dataset collection and preparation using Pandas
3.  Resume parsing and skill extraction using PyPDF2
4.  Skill normalization and matching logic
5.  Django integration, Bootstrap UI development, and testing

## Getting Started

The following are general Django setup steps. Update paths or commands
if your project uses a different configuration.

### Prerequisites

-   Python 3.12 (or a compatible Python version)
-   pip
-   Git

### Installation

1.  Clone the repository:

    ``` bash
    git clone https://github.com/<your-username>/AI-Career-Match.git
    cd AI-Career-Match
    ```

2.  Create and activate a virtual environment:

    **Windows (PowerShell):**

    ``` powershell
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    ```

    **macOS / Linux:**

    ``` bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  Install dependencies:

    ``` bash
    pip install -r requirements.txt
    ```

4.  Configure environment variables and application settings as required
    by your local setup. Do not commit secret keys, passwords, or
    private configuration files.

5.  Apply database migrations:

    ``` bash
    python manage.py migrate
    ```

6.  Start the development server:

    ``` bash
    python manage.py runserver
    ```

7.  Open the local development address shown in the terminal (typically
    `http://127.0.0.1:8000/`).

## Dataset

The project uses a Kaggle job-postings CSV dataset containing **15,000+
job postings** for skill-based matching.

Before publishing the dataset, check its license and redistribution
terms. If redistribution is not permitted, do not upload the original
dataset. Instead, add instructions explaining where authorized users can
obtain it and where to place the CSV file.

## Project Structure

The exact folder names may differ in the repository. A typical Django
layout may look like this:

``` text
AI-Career-Match/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── <django_project>/
├── <django_app>/
├── templates/
├── static/
├── dataset/
└── screenshots/
```

## Screenshots

Add screenshots of your own running application to a `screenshots/`
folder, then link them here. Suggested screenshots:

-   Login / registration page
-   Resume upload or manual skill-entry page
-   Job recommendations with match percentages
-   Matched and missing skills
-   Skill-gap chart and learning roadmap
-   AI Career Assistant
-   Dashboard

Example Markdown image syntax:

``` markdown
![Job recommendations](screenshots/job-recommendations.png)
```

## Team Members & Contributions

  -----------------------------------------------------------------------
  Team Member                         Role
  ----------------------------------- -----------------------------------
  Bhumika Sharma                      Frontend Developer & UI/UX Designer

  Kalpana                             Backend Developer & Database
                                      Manager

  Gracy Tyagi                         Data Science & AI Engineer -- NLP
                                      resume parser, matching algorithm,
                                      and AI chatbot
  -----------------------------------------------------------------------

**Project Guide:** Mr. Ashish Bishnoi\
**Course:** Mini Project Lab (MCA363)

## Future Scope

-   OAuth / social login (Google and LinkedIn)
-   Live job API integration
-   Advanced NLP and deep-learning-based skill extraction
-   Resume builder
-   More personalized learning recommendations
-   Improved security, privacy, and scalability

## Limitations

-   Recommendation quality depends on the quality and coverage of the
    job-postings dataset.
-   Skill matching depends on the skill vocabulary and normalization
    rules.
-   PDF extraction quality may vary depending on whether the uploaded
    PDF contains readable text.
-   The system provides career guidance and does not guarantee
    interviews, job offers, or selection.

## References

-   [Django Documentation](https://docs.djangoproject.com/)
-   [Kaggle](https://www.kaggle.com/)
-   [PyPDF2 Documentation](https://pypdf2.readthedocs.io/)
-   [Pandas Documentation](https://pandas.pydata.org/docs/)
-   [Python Documentation](https://docs.python.org/3/)
-   [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)
-   [Chart.js Documentation](https://www.chartjs.org/docs/)
-   [SQLite Documentation](https://www.sqlite.org/docs.html)

------------------------------------------------------------------------

**AI Career Match -- turning candidate skills into clearer career
insights.**
