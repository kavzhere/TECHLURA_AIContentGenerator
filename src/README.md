# Generative AI Content Generator for Cosmetic Products

## Project Overview

This project is a Generative AI-powered content generator designed to create product descriptions for cosmetic and skincare products.

It uses Google's Gemini API to generate descriptions based on product details such as product name, category, ingredients, features, and target audience.

The project compares three prompting strategies: Zero-shot, Few-shot, and Structured prompting.

## Objectives

- Generate cosmetic product descriptions using Generative AI.
- Compare different prompting strategies.
- Experiment with different temperature settings.
- Evaluate generated outputs based on relevance, accuracy, tone, and format.
- Identify hallucinations and limitations in AI-generated content.

## Technologies Used

- Python
- Google Gemini API
- Pandas
- Python-dotenv
- Streamlit (optional web interface)

## Project Structure

```text
TECHLURA_AIContentGenerator/
│
├── data/
│   └── test_cases.csv
│
├── src/
│   ├── llm.py
│   ├── prompts.py
│   ├── main.py
│   └── evaluate.py
│
├── results/
│   ├── all_products_temp_0_2.csv
│   ├── all_products_temp_0_9.csv
│   ├── evaluation.csv
│   ├── full_evaluation.csv
│   ├── evaluation_summary.csv
│   ├── final_evaluation_summary.csv
│   └── results_analysis.md
│
├── notebooks/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── PROJECT_REPORT.md
└── README.md
```

## Prompting Strategies

### 1. Zero-shot Prompting
Generates product descriptions directly from instructions without examples.

### 2. Few-shot Prompting
Uses sample descriptions to guide the AI in generating similar content.

### 3. Structured Prompting
Uses role-based instructions and a predefined output format to generate organized descriptions.

## Temperature Settings

Two temperature values were tested:

- **0.2:** More controlled and consistent generation.
- **0.9:** More variation and creativity.

## Dataset

A custom dataset containing 12 cosmetic product test cases was used.

Each test case includes:
- Product name
- Category
- Ingredients
- Features
- Target audience

A total of 72 outputs were generated across the three prompting strategies and two temperature settings.

## Evaluation Criteria

Generated descriptions were manually evaluated using a scale of 1 to 5.

- Relevance
- Accuracy
- Tone
- Format

### Best Result

Structured prompting at temperature 0.2 achieved the highest overall average score of **4.67/5**.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd TECHLURA_AIContentGenerator
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the API key

Create a `.env` file in the project root.

Add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your own API key. Never upload your actual `.env` file to GitHub.

### 7. Run the project

To generate product descriptions:

```bash
python src/main.py
```

To calculate evaluation results:

```bash
python src/evaluate.py
```

## Limitations

- Generated descriptions may contain unsupported product claims.
- Output quality depends on the prompt and input information.
- AI-generated content requires human review.
- API usage may be subject to rate limits.

## Future Enhancements

- Develop a Streamlit-based web application.
- Add a download option for generated descriptions.
- Support additional product categories.
- Improve content validation and accuracy.

## Conclusion

This project demonstrates how Generative AI and prompt engineering can be used to automate cosmetic product description generation. The experiments show that structured prompting provides the best overall performance among the tested strategies.

---

**Developed as part of the TECHLURA Generative AI Internship Programme.**