
import pandas as pd

# Load the complete evaluation dataset
df = pd.read_csv("results/full_evaluation.csv")

# Evaluation criteria
score_columns = ["relevance", "accuracy", "tone", "format"]

# Calculate average scores for each temperature and strategy
summary = df.groupby(
    ["temperature", "strategy"]
)[score_columns].mean().round(2)

# Calculate overall average
summary["overall_average"] = summary[score_columns].mean(axis=1).round(2)

print("\nFINAL PROMPT STRATEGY EVALUATION")
print(summary)

# Save final summary
summary.to_csv("results/final_evaluation_summary.csv")

print("\nFinal evaluation summary saved successfully!")
