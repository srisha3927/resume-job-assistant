
import os
from pathlib import Path
from dotenv import load_dotenv



# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load environment variables
ENV_FILE = PROJECT_ROOT / ".env"
load_dotenv(ENV_FILE)

# Document paths
RESUME_PATH = Path(
    os.getenv(
        "RESUME_LOCATION",
        PROJECT_ROOT / "documents/sample_resume.pdf"
    )
)

JD_PATH = Path(
    os.getenv(
        "JD",
        PROJECT_ROOT / "documents/job_description.txt"
    )
)
