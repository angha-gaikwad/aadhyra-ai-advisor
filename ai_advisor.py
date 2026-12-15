
import os
import json
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

API_KEY = os.getenv("AI_API_KEY")

if not API_KEY:
    raise ValueError(
        "AI_API_KEY is missing. Please check your .env file."
    )

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def get_ai_recommendation(student_name, student_level, student_goal, courses):

    prompt = f"""
    You are a helpful academic advisor for Aadhyra Academy
    and Aadhyra Innovations.

    Available Courses (choose ONLY from this list):
    {json.dumps(courses, indent=2)}

    Student Profile:
    - Name: {student_name}
    - Level: {student_level}
    - Goal: {student_goal}

    Task:
    Select the ONE best matching course from the list.

    Respond ONLY with valid JSON, without markdown fences
    or extra text, using this exact format:

    {{
        "recommended_course_id": "exact uuid from list",
        "course_title": "exact title from list",
        "reason": "2-3 personalized sentences explaining why this fits",
        "study_tip": "1 practical action the student can take this week"
    }}

    Do not invent a course.
    Use the exact course ID and title from the available courses.
    """

    try:
        # Send prompt to Gemini
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        # Check for empty response
        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        response_text = response.text.strip()

        # Remove Markdown code fences if present
        if response_text.startswith("```"):
            response_text = response_text.split("\n", 1)[1]
            response_text = response_text.rsplit("```", 1)[0].strip()

        # Parse JSON response
        try:
            result = json.loads(response_text)
        except json.JSONDecodeError as error:
            raise ValueError(
                "Gemini returned invalid JSON."
            ) from error

        # Check that response is a JSON object
        if not isinstance(result, dict):
            raise ValueError("Gemini response must be a JSON object.")

        # Validate required fields
        required_fields = [
            "recommended_course_id",
            "course_title",
            "reason",
            "study_tip"
        ]

        for field in required_fields:
            if field not in result or not isinstance(result[field], str) or not result[field].strip():
                raise ValueError(
                    f"Missing or empty field: {field}"
                )

        # Validate recommended course ID
        selected_course = next(
            (
                course for course in courses
                if str(course["id"]) == str(result["recommended_course_id"])
            ),
            None
        )

        if selected_course is None:
            raise ValueError(
                "Gemini returned a course ID that does not exist in Supabase."
            )

        # Validate exact course title
        if result["course_title"].strip() != selected_course["title"]:
            raise ValueError(
                "Gemini returned a course title that does not match the course ID."
            )

        return result

    except Exception as error:
        raise RuntimeError(
            f"Gemini recommendation failed: {error}"
        ) from error
