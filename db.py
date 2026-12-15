
import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables
load_dotenv()

# Read Supabase credentials
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Validate credentials
if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError(
        "Missing SUPABASE_URL or SUPABASE_KEY. "
        "Please check your .env file."
    )

# Create Supabase connection
try:
    supabase: Client = create_client(
        SUPABASE_URL,
        SUPABASE_KEY
    )
except Exception as error:
    raise RuntimeError(
        f"Failed to connect to Supabase: {error}"
    ) from error


# Fetch all active courses
def get_active_courses():
    try:
        response = (
            supabase.table("courses")
            .select("*")
            .eq("is_active", True)
            .execute()
        )

        return response.data

    except Exception as error:
        raise RuntimeError(
            f"Failed to fetch active courses: {error}"
        ) from error


# Save AI recommendation
def save_recommendation(
    student_name,
    student_level,
    student_goal,
    course_id,
    ai_reason,
    study_tip
):
    data = {
        "student_name": student_name,
        "student_level": student_level,
        "student_goal": student_goal,
        "recommended_course_id": course_id,
        "ai_reason": ai_reason,
        "study_tip": study_tip
    }

    try:
        response = (
            supabase.table("student_recommendations")
            .insert(data)
            .execute()
        )

        if not response.data:
            raise RuntimeError(
                "Supabase did not return the saved record."
            )

        return response.data

    except Exception as error:
        raise RuntimeError(
            f"Failed to save recommendation: {error}"
        ) from error


# Backward compatibility with existing main.py
def get_courses():
    return get_active_courses()
