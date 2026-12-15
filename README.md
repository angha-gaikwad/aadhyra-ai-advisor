# Aadhyra AI Course Advisor

## Project Description

A Python-based AI Course Advisor that recommends suitable courses to students based on their name, current education level, and learning goals.

The application uses:
- **Python** for application logic.
- **Supabase** for storing and retrieving course information and recommendations.
- **Google Gemini AI** for personalized course recommendations.

## Project Features

1. Fetches all active courses from the Supabase database.
2. Accepts student name, current level, and learning goal.
3. Rejects blank inputs and asks the student to enter them again.
4. Uses Gemini AI to select one suitable course from the available courses.
5. Validates the AI-generated course ID against the actual Supabase course IDs.
6. Displays the recommended course, reason, and study tip.
7. Saves the recommendation in the `student_recommendations` table.

## Project Structure

```text
aadhyra-ai-advisor/
│
├── main.py
├── db.py
├── ai_advisor.py
├── schema.sql
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

The `venv/` folder is created locally and should not be submitted.

## Technologies Used

- Python 3.10+
- Supabase
- PostgreSQL
- Google Gemini API
- python-dotenv
- google-genai

## Prerequisites

Install the following before running the project:

- Python 3.10 or later
- Git
- A Supabase project
- A Google Gemini API key

## Installation and Setup

### 1. Clone or download the project

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd aadhyra-ai-advisor
```

If you have downloaded the project as a ZIP file, extract it and open the project folder in VS Code.

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

Add your own credentials:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_anon_or_publishable_key
AI_API_KEY=your_gemini_api_key
```

Do not upload the `.env` file or expose API keys publicly.

### 5. Configure Supabase

1. Create a Supabase project.
2. Open the SQL Editor.
3. Execute the SQL statements from `schema.sql`.
4. Verify that the `courses` and `student_recommendations` tables exist.
5. Confirm that the required Row Level Security policies are configured.

### 6. Run the application

```bash
python main.py
```

Enter the requested student details in the terminal.

The application fetches active courses, generates an AI recommendation, displays the result, and saves it in Supabase.

## Environment Variable Security

- Keep `.env` private.
- Use `.env.example` as a template without real credentials.
- Never expose the Supabase service-role key.
- Do not upload API keys to GitHub.

## Database Tables

### courses

Stores available courses, including their title, category, target level, skills, and active status.

### student_recommendations

Stores student details, recommended course ID, AI-generated reason, study tip, and creation timestamp.

## Error Handling and Validation

The application includes:

- Empty student input validation.
- AI response JSON parsing and validation.
- Recommended course ID verification.
- Error handling for Gemini API failures.
- Supabase database error handling.

## Expected Output

```text
========================================
       AADHYRA AI COURSE ADVISOR
========================================

Fetching available courses from Supabase...
Found 6 courses.

Asking Gemini AI for a recommendation...

========================================
       YOUR AI COURSE RECOMMENDATION
========================================

Student : Angha (Beginner)
Course  : Python Programming Foundations
Reason  : Personalized explanation of course suitability.
Tip     : Practice Python programming every day.

Status: Saved to Supabase!
```

## Submission Files

- main.py
- db.py
- ai_advisor.py
- schema.sql
- requirements.txt
- .env.example
- .gitignore
- README.md

Screenshots of a successful terminal run and the saved Supabase recommendation should accompany the submission.

---

**Project:** Aadhyra AI Course Advisor  
**Purpose:** AI-powered personalized student course recommendations