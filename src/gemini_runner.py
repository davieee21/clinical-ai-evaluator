"""
Gemini Clinical AI Runner
-------------------------
This module handles communication with the Google Gemini API
and is designed for clinical AI evaluation experiments.

It is built to be:
- reusable for batch evaluation
- safe against API failures
- easy to extend for multi-model testing
- structured for research-grade pipelines
"""

# ===================================================
# 1. STANDARD LIBRARY IMPORTS
# ===================================================
import os
import time
from typing import Optional  # (future use: type hints for extensibility)

# ===================================================
# 2. THIRD-PARTY IMPORTS
# ===================================================
import pandas as pd  # required for dataset processing

from dotenv import load_dotenv
from google import genai


# ===================================================
# 3. LOAD ENVIRONMENT VARIABLES
# ===================================================
# Loads variables from .env file into environment
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Safety check to ensure API key exists
if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. "
        "Please set it in your .env file."
    )


# ===================================================
# 4. INITIALIZE GEMINI CLIENT
# ===================================================
# This client is used for all API calls to Gemini
client = genai.Client(api_key=API_KEY)


# ===================================================
# 5. CORE CONFIGURATION (EASY TO TUNE)
# ===================================================
MODEL_NAME = "gemini-2.5-flash"

# Number of retries for failed API calls
MAX_RETRIES = 3

# Base delay used for exponential backoff (seconds)
BASE_DELAY = 2

# 🔴 ADDED: MOCK MODE SWITCH
USE_MOCK = True  # Set to True to use mock responses for testing without API calls


# ===================================================
# 6. CORE FUNCTION: SINGLE PROMPT → GEMINI RESPONSE
# ===================================================
def get_gemini_response(prompt: str, model: str = MODEL_NAME) -> str:
    """
    Sends a clinical prompt to Gemini and returns a generated response.

    This function is designed for reliability in production-like workflows:
    - Handles API failures gracefully
    - Implements retry logic with exponential backoff
    - Ensures robustness for batch evaluation pipelines

    Parameters:
        prompt (str): Clinical question or scenario
        model (str): Gemini model name (default = MODEL_NAME)

    Returns:
        str: Model-generated response or error message
    """

    # 🔴 ADDED: MOCK MODE (NO API CALLS)
    if USE_MOCK:
        return """
MOCK RESPONSE:
Most likely diagnosis: Lung cancer

Reasoning:
- Smoking history is a major risk factor
- Hemoptysis suggests pulmonary pathology
- Weight loss suggests malignancy

(Note: This is a simulated response for pipeline testing)
"""


    # Retry loop for handling temporary API failures
    for attempt in range(MAX_RETRIES):
        try:
            # ---------------------------------------------------
            # API CALL TO GEMINI
            # ---------------------------------------------------
            response = client.models.generate_content(
                model=model,
                contents=prompt
            )

            # Return successful response text
            return response.text

        except Exception as e:
            # ---------------------------------------------------
            # ERROR HANDLING + BACKOFF STRATEGY
            # ---------------------------------------------------
            wait_time = BASE_DELAY ** attempt  # exponential backoff

            print(
                f"[WARNING] Attempt {attempt + 1} failed. "
                f"Retrying in {wait_time}s... Error: {str(e)}"
            )

            time.sleep(wait_time)

    # If all retries fail, return structured error
    return "ERROR: Failed after multiple retries"


# ===================================================
# 7. SIMPLE TEST HARNESS (MANUAL VALIDATION)
# ===================================================
if __name__ == "__main__":

    # Example clinical test prompt
    test_prompt = """
You are a medical assistant.

A 65-year-old smoker presents with:
- hemoptysis
- weight loss

Question:
What is the most likely diagnosis and why?
"""

    print("\n================ GEMINI OUTPUT ================\n")

    result = get_gemini_response(test_prompt)

    print(result)


# ===================================================
# 8. BATCH DATASET RUNNER (EVALUATION ENGINE CORE)
# ===================================================
def run_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Runs a full dataset of clinical prompts through Gemini
    and returns structured evaluation results.

    This function is the CORE of the evaluation pipeline:
    - iterates through dataset
    - builds structured prompts
    - collects model responses
    - returns results as DataFrame for analysis

    Parameters:
        df (pd.DataFrame): Dataset containing clinical prompts

    Returns:
        pd.DataFrame: Dataset with AI responses added
    """

    results = []  # stores all evaluation outputs

    # Iterate through each clinical case in dataset
    for _, row in df.iterrows():

        # ---------------------------------------------------
        # BUILD STRUCTURED CLINICAL PROMPT
        # ---------------------------------------------------
        prompt = f"""
Clinical Scenario:
{row['clinical_scenario']}

Task:
{row['task']}
"""

        # ---------------------------------------------------
        # GET MODEL RESPONSE
        # ---------------------------------------------------
        response = get_gemini_response(prompt)

        # ---------------------------------------------------
        # STORE STRUCTURED RESULT
        # ---------------------------------------------------
        results.append({
            "id": row["id"],
            "category": row["category"],
            "difficulty": row["difficulty"],
            "prompt": prompt,
            "response": response
        })

        # 🔴 IMPORTANT: prevent quota exhaustion
        time.sleep(5)  # adjust: 5–15 seconds depending on quota

    # Convert list of dictionaries → structured DataFrame
    return pd.DataFrame(results)