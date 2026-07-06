from pipeline import run_evaluation


print("=" * 60)

print("AI MODEL EVALUATION PIPELINE")

print("=" * 60)


print("\nStarting model evaluation...\n")


results = run_evaluation()


print("\nEvaluation completed.\n")


print(results)


print(
    "\nResults saved to evaluation_results.csv"
)