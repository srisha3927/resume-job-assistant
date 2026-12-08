
import os
import time

from dotenv import load_dotenv
from groq import (
    Groq,
    AuthenticationError,
    BadRequestError,
    RateLimitError,
    APITimeoutError,
    APIConnectionError,
    APIStatusError,
)

from .config import ENV_FILE


def get_groq_config():
    """Load and validate Groq configuration."""

    load_dotenv(ENV_FILE)

    try:
        timeout = float(os.getenv("GROQ_TIMEOUT", "45"))
        max_retries = int(os.getenv("GROQ_MAX_RETRIES", "2"))

        if timeout <= 0:
            raise ValueError("GROQ_TIMEOUT must be greater than zero.")

        if max_retries < 0:
            raise ValueError("GROQ_MAX_RETRIES cannot be negative.")

    except ValueError as error:
        raise ValueError(
            f"Invalid Groq configuration: {error}"
        ) from error

    return {
        "api_key": os.getenv("GROQ_API_KEY"),
        "model": os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        "timeout": timeout,
        "max_retries": max_retries,
    }


def get_groq_client(config):
    """Initialize Groq client using the supplied configuration."""

    if not config["api_key"]:
        raise ValueError(
            "GROQ_API_KEY is missing. Check your .env file."
        )

    return Groq(
        api_key=config["api_key"],
        timeout=config["timeout"],
        max_retries=0,
    )


def extract_response_content(response):
    """Validate and extract content from Groq API response."""

    if not response or not response.choices:
        raise RuntimeError(
            "Groq returned an empty response or no choices."
        )

    message = response.choices[0].message

    if not message:
        raise RuntimeError(
            "Groq response does not contain a message."
        )

    content = message.content

    if not isinstance(content, str) or not content.strip():
        raise RuntimeError(
            "Groq returned empty or invalid message content."
        )

    return content.strip()


def create_completion(messages, max_tokens):
    """Execute Groq API request with timeout and retry handling."""

    config = get_groq_config()
    client = get_groq_client(config)

    max_retries = config["max_retries"]

    for attempt in range(max_retries + 1):

        try:
            response = client.chat.completions.create(
                model=config["model"],
                messages=messages,
                temperature=0.2,
                max_completion_tokens=max_tokens,
            )

            return extract_response_content(response)

        except AuthenticationError as error:
            raise RuntimeError(
                "Groq authentication failed. Check your API key."
            ) from error

        except BadRequestError as error:
            raise RuntimeError(
                "Groq rejected the request. Check the model "
                "and request parameters."
            ) from error

        except RateLimitError as error:
            if attempt == max_retries:
                raise RuntimeError(
                    "Groq rate limit exceeded. Please try again later."
                ) from error

        except (APITimeoutError, APIConnectionError) as error:
            if attempt == max_retries:
                raise RuntimeError(
                    "Groq connection or timeout failure after "
                    "multiple attempts."
                ) from error

        except APIStatusError as error:
            if error.status_code < 500 or attempt == max_retries:
                raise RuntimeError(
                    f"Groq API returned HTTP {error.status_code}."
                ) from error

        # Exponential backoff: 2 seconds, 4 seconds, etc.
        delay = 2 ** (attempt + 1)

        print(
            f"Temporary Groq API failure. "
            f"Retrying in {delay} seconds..."
        )

        time.sleep(delay)

    raise RuntimeError("Groq request failed.")
