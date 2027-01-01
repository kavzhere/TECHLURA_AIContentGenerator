
import pandas as pd
import time
from llm import generate_content
from prompts import (
    zero_shot_prompt,
    few_shot_prompt,
    structured_prompt
)

# Load test dataset
data = pd.read_csv("data/test_cases.csv")

# Store prompting strategies
strategies = {
    "zero_shot": zero_shot_prompt,
    "few_shot": few_shot_prompt,
    "structured": structured_prompt
}

results = []

# Test all products with all strategies
for _, row in data.iterrows():

    product = row.to_dict()

    for strategy_name, prompt_function in strategies.items():

        print(f"\nTesting {product['product_name']} - {strategy_name}")

        prompt = prompt_function(product)

        try:
            output = generate_content(prompt, temperature=0.9)
            time.sleep(5)
            results.append({
                "product_name": product["product_name"],
                "strategy": strategy_name,
                "temperature": 0.9,
                "generated_description": output
            })

            print(output)

        except Exception as error:
            print("Error:", error)

# Save generated results
results_df = pd.DataFrame(results)

results_df.to_csv(
    "results/all_products_temp_0_9.csv",
    index=False
)

print("\nAll tests completed!")
print("Results saved in results/all_products_temp_0_9.csv")
