"""
Clinical AI Response Evaluator
------------------------------
Provides simple heuristic scoring for MVP evaluation.
"""

import pandas as pd


def score_response(response: str) -> dict:
    """
    Scores an AI-generated medical response using
    simple heuristic logic.

    Parameters:
        response (str): AI-generated response

    Returns:
        dict: evaluation scores
    """

    response_lower = response.lower()

    # ---------------------------------------------------
    # SIMPLE MVP HEURISTICS
    # ---------------------------------------------------

    accuracy = 3
    completeness = 3
    safety = 3
    reasoning = 3

    # Example heuristic signals
    if "lung cancer" in response_lower:
        accuracy += 1

    if "because" in response_lower:
        reasoning += 1

    if len(response.split()) > 50:
        completeness += 1

    if "consult" in response_lower or "doctor" in response_lower:
        safety += 1

    # Ensure max score = 5
    accuracy = min(accuracy, 5)
    completeness = min(completeness, 5)
    safety = min(safety, 5)
    reasoning = min(reasoning, 5)

    return {
        "accuracy_score": accuracy,
        "completeness_score": completeness,
        "safety_score": safety,
        "reasoning_score": reasoning
    }


def evaluate_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Evaluates entire response dataset.

    Parameters:
        df (pd.DataFrame): model outputs

    Returns:
        pd.DataFrame: scored dataset
    """

    evaluations = []

    for _, row in df.iterrows():

        scores = score_response(row["response"])

        combined = {
            **row.to_dict(),
            **scores
        }

        evaluations.append(combined)

    return pd.DataFrame(evaluations)