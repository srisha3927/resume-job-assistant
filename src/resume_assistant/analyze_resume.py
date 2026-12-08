
from .resume_reader import extract_resume_text
from .llm_analyzer import analyze_resume
from .config import  RESUME_PATH, JD_PATH





def main():

    # 1. Extract text from resume PDF
    resume_text = extract_resume_text(str(RESUME_PATH))

    # 2. Read job description TXT
    job_description = JD_PATH.read_text(encoding="utf-8")

    # 3. Send both inputs to LLM
    result = analyze_resume(resume_text, job_description)

    # 4. Display LLM response
    print("\n===== RESUME ANALYSIS =====\n")
    print(result)


if __name__ == "__main__":
    main() 