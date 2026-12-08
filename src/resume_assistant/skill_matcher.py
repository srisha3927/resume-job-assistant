
import re
from pathlib import Path
from .resume_reader import extract_resume_text


def extract_required_skills(job_description):
    # Temporary starter vocabulary.
    # We can replace this with dynamic AI extraction later.
    known_skills = [
        "Python", "Java", "JavaScript", "SQL", "C#",
        "Spring Boot", "REST API", "Selenium", "Playwright",
        "Azure", "AWS", "Azure Data Factory", "Databricks",
        "PySpark", "ETL", "Power BI", "Docker",
        "Kubernetes", "Git", "Jenkins", "HTML", "CSS",
        "Excel", "Tableau"
    ]

    found = []

    for skill in known_skills:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, job_description, re.IGNORECASE):
            found.append(skill)

    return found


def match_skills(resume_text, required_skills):
    matched = []
    missing = []

    for skill in required_skills:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, resume_text, re.IGNORECASE):
            matched.append(skill)
        else:
            missing.append(skill)

    percentage = (
        len(matched) / len(required_skills) * 100
        if required_skills else 0
    )

    return matched, missing, round(percentage, 2)


if __name__ == "__main__":
    folder = Path(__file__).parent

    resume_path = input("Enter the path to your resume PDF: ").strip().strip('"')

    job_path = folder / "job_description.txt"

    try:
        resume_text = extract_resume_text(resume_path)


        job_description = job_path.read_text(encoding="utf-8")
        required = extract_required_skills(job_description)

        matched, missing, percentage = match_skills(
            resume_text, required
        )

        print("\n--- Resume Match Report ---")
        print(f"Required skills found: {len(required)}")
        print(f"Matched skills: {len(matched)}")
        print(f"Missing skills: {len(missing)}")

        print("\nMatched skills:")
        print(", ".join(matched) if matched else "None")

        print("\nSkills not found in resume:")
        print(", ".join(missing) if missing else "None")

        print(f"\nSkill match percentage: {percentage}%")

    except FileNotFoundError as error:
        print(f"File not found: {error}")
    except Exception as error:
        print(f"Error: {error}")