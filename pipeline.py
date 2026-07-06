import pandas as pd

from models import MODELS, run_model

from evaluator import (
    calculate_accuracy,
    calculate_relevancy,
    calculate_hallucination
)


def run_evaluation():

    dataset = pd.read_csv(
        "data/benchmark.csv"
    )

    results = []

    for _, row in dataset.iterrows():

        question = row["question"]

        expected_answer = row["expected_answer"]

        for model_name in MODELS:

            model_result = run_model(
                model_name,
                question
            )

            actual_answer = model_result["response"]

            accuracy = calculate_accuracy(
                expected_answer,
                actual_answer
            )

            relevancy = calculate_relevancy(
                question,
                actual_answer
            )

            hallucination = calculate_hallucination(
                expected_answer,
                actual_answer
            )

            results.append({
                "model": model_name,
                "question": question,
                "expected_answer": expected_answer,
                "actual_answer": actual_answer,
                "accuracy": accuracy,
                "relevancy": relevancy,
                "hallucination": hallucination,
                "latency": model_result["latency"]
            })

    results_df = pd.DataFrame(results)

    results_df.to_csv(
        "evaluation_results.csv",
        index=False
    )

    return results_df