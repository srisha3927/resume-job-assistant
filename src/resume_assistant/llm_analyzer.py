from .groq_client import create_completion

def analyze_resume(resume_text, job_description):

    prompt = f"""
    You are an experienced technical recruiter and career advisor.

    Analyze the following resume against the job description.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}

    Provide your analysis using these sections:

    1. REQUIRED SKILLS
       Identify the important technical and professional skills
       required by the job description.

    2. MATCHING SKILLS
       Identify skills supported by evidence in the resume.

    3. MISSING OR WEAK SKILLS
       Identify requirements that are missing or not clearly
       demonstrated in the resume.

    4. EXPERIENCE MATCH
       Explain how the candidate's experience relates to the role.

    5. RESUME IMPROVEMENTS
       Suggest specific improvements based on the actual
       candidate's experience. Do not invent experience.

    6. INTERVIEW QUESTIONS
       Generate five relevant interview questions.

    Be accurate and do not assume that a skill is present
    unless the resume provides supporting evidence.
    """

    messages = [
        {
            "role": "system",
            "content": "You are a professional resume analysis assistant."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    return create_completion(messages, max_tokens=3000)






