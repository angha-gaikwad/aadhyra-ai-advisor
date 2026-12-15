
from db import get_courses, save_recommendation
from ai_advisor import get_ai_recommendation


def main():

    print("\n========================================")
    print("       AADHYRA AI COURSE ADVISOR")
    print("========================================")

    # Step 1: Get student details and reject blank inputs

    while True:
        student_name = input("Enter student name: ").strip()

        if student_name:
            break

        print("Name cannot be empty. Please try again.")

    while True:
        student_level = input(
            "Enter current class/level (e.g., 10th, 11th, 12th, College): "
        ).strip()

        if student_level:
            break

        print("Level cannot be empty. Please try again.")

    while True:
        student_goal = input(
            "Enter your learning goal or interest: "
        ).strip()

        if student_goal:
            break

        print("Learning goal cannot be empty. Please try again.")

    try:
        # Step 2: Fetch active courses from Supabase
        print("\nFetching available courses from Supabase...")

        courses = get_courses()

        if not courses:
            print("No active courses found in Supabase.")
            return

        print(f"Found {len(courses)} courses.")

        # Step 3: Get AI recommendation
        print("\nAsking Gemini AI for a recommendation...")

        recommendation = get_ai_recommendation(
            student_name,
            student_level,
            student_goal,
            courses
        )

        # Step 4: Validate recommended course
        course_id = recommendation["recommended_course_id"]

        selected_course = next(
            (
                course for course in courses
                if str(course["id"]) == str(course_id)
            ),
            None
        )

        if selected_course is None:
            raise ValueError("Recommended course ID does not exist.")

        if recommendation["course_title"] != selected_course["title"]:
            raise ValueError("Recommended course title does not match its ID.")

        # Step 5: Display recommendation
        print("\n========================================")
        print("       YOUR AI COURSE RECOMMENDATION")
        print("========================================")

        print("Student :", student_name, f"({student_level})")
        print("Course  :", recommendation["course_title"])
        print("Reason  :", recommendation["reason"])
        print("Tip     :", recommendation["study_tip"])

        # Step 6: Save recommendation to Supabase
        print("\nSaving recommendation to Supabase...")

        saved_data = save_recommendation(
            student_name,
            student_level,
            student_goal,
            course_id,
            recommendation["reason"],
            recommendation["study_tip"]
        )

        if not saved_data:
            raise RuntimeError("Recommendation was not saved.")

        print("\n----------------------------------------")
        print("Status: Saved to Supabase!")
        print("----------------------------------------")

    except Exception as error:
        print(f"\nError: {error}")
        print("Please check your configuration and try again.")


if __name__ == "__main__":
    main()
