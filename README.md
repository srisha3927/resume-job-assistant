
# AI Job Application Assistant

## Overview

The **AI Job Application Assistant** is an AI-powered application designed to help job seekers throughout their job search journey.

Whether someone is a student, an experienced professional, changing careers, or returning to work after a career break, the application helps them understand job requirements, evaluate their suitability, improve their applications, and prepare for interviews.

Instead of analyzing a resume against a job description only once, the long-term goal is to build a reusable career profile that provides personalized assistance for multiple job applications.

## Key Features

### 1. Career Profile
- Upload and extract information from PDF resumes.
- Build a reusable candidate profile containing skills, experience, education, and projects.
- Maintain career preferences and professional achievements.

### 2. AI-Powered Job Analysis
- Analyze job descriptions using an LLM.
- Dynamically identify required and preferred skills.
- Compare job requirements with the candidate's profile.
- Identify matching skills and missing or unverified skills.
- Highlight transferable skills, including experience relevant to career changes.
- Provide an explainable job suitability recommendation based on resume evidence.

### 3. Application Assistance
- Suggest improvements to tailor resumes for specific job opportunities.
- Generate personalized cover letters.
- Help prepare answers to job application questions.
- Ensure suggestions are based on the candidate's actual experience.

### 4. Interview Preparation
- Generate job-specific interview questions.
- Provide suggested answers based on the candidate's experience.
- Help candidates prepare for technical and behavioral interviews.

### 5. Job Application Tracking
- Save analyzed job descriptions.
- Track application status and interview progress.
- Maintain job-specific resume versions and interview notes.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming Languages | Python 3, Java 21 |
| AI / LLM Integration | Groq Cloud, Large Language Models |
| Backend | Python AI Service, Spring Boot |
| Frontend | Angular (planned) |
| APIs | REST APIs |
| Database | PostgreSQL (planned) |
| Document Processing | pypdf |
| Version Control | Git, GitHub |

## Architecture (Planned)

The application is intended to use a modular architecture:

1. **Angular Frontend** – User interface for career profiles, job analysis, and application tracking.
2. **Spring Boot Backend** – REST APIs, authentication, business logic, and database operations.
3. **Python AI Service** – Resume processing, job description analysis, and LLM integration.
4. **LLM Provider** – AI-powered analysis and content generation.
5. **PostgreSQL** – Persistent storage for candidate profiles, jobs, and application history.

## Development Roadmap

- [x] Extract text from PDF resumes.
- [x] Read job descriptions from text files.
- [x] Perform initial skill matching.
- [x] Integrate an LLM using Groq Cloud.
- [ ] Generate structured JSON job analysis.
- [ ] Dynamically extract required and preferred job skills.
- [ ] Match job requirements with resume evidence.
- [ ] Identify transferable skills and missing evidence.
- [ ] Generate explainable job suitability recommendations.
- [ ] Generate tailored resume suggestions and cover letters.
- [ ] Generate interview questions and suggested answers.
- [ ] Develop Python REST APIs.
- [ ] Build Spring Boot backend integration.
- [ ] Develop Angular frontend.
- [ ] Integrate PostgreSQL for profile and application management.

## Project Goal

The goal is to build a practical AI-powered product that goes beyond basic resume matching by providing job seekers with a reusable career profile, evidence-based recommendations, personalized application assistance, and job search management.

The project will be developed incrementally, with a focus on practical AI integration, modular backend development, and real-world application architecture.

## Setup

1. Clone the repository.
2. Create a `documents` folder in the project root if it does not exist.
3. Place your personal resume PDF inside the `documents` folder.
4. Update `RESUME_LOCATION` in your local `.env` file.
5. Add your job description in `documents/job_description.txt`.
6. Configure your Groq API key in `.env`.

**Note:** Personal resumes and `.env` files are excluded from Git to protect privacy and sensitive information.
