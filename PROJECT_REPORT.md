Project Report: AI-Powered Cosmetic Product Description Generator

1. Introduction

The AI-Powered Cosmetic Product Description Generator is a Generative AI application designed to create engaging and professional product descriptions for cosmetic and skincare products.

The project uses Google's Gemini API to generate content through different prompting strategies and evaluates their performance.

2. Project Objective

Develop an AI-powered cosmetic product description generator.

Implement Zero-shot, Few-shot and Structured prompting strategies.

Compare the output quality of different prompting techniques.

Study the effect of different temperature settings.

Evaluate generated descriptions based on relevance, accuracy, tone and format.

3. Technologies Used

Programming Language: Python

AI Model: Google Gemini

API Integration: Google GenAI

Frontend: Streamlit

Data Processing: Pandas

Development Environment: Visual Studio Code

4. Prompting Strategies

Zero-shot Prompting

The model generates product descriptions using instructions without providing examples.

Few-shot Prompting

The model receives sample examples to understand the expected writing style and output format.

Structured Prompting

The model receives detailed instructions and a predefined structure to generate consistent product descriptions.

5. Dataset and Experimentation

A custom dataset containing 12 cosmetic product test cases was used.

Experiments were conducted using three prompting strategies at two temperature settings:

Temperature 0.2

Temperature 0.9

A total of 72 outputs were generated and evaluated.

6. Evaluation Criteria

The generated outputs were evaluated using four criteria:

Relevance: Whether the description matches the product.

Accuracy: Whether the generated information is factually supported.

Tone: Whether the writing is professional and engaging.

Format: Whether the output follows the expected structure.

Each criterion was scored on a scale of 1 to 5.

7. Evaluation Results

Temperature

Strategy

Overall Average

0.2

Zero-shot

4.04

0.2

Few-shot

4.06

0.2

Structured

4.67

0.9

Zero-shot

3.96

0.9

Few-shot

4.17

0.9

Structured

4.64

The highest overall score was achieved by Structured Prompting at temperature 0.2, with an average score of 4.67 out of 5.

8. Observations

Structured prompting produced the most consistent output.

Zero-shot prompting generated relevant descriptions but showed lower accuracy scores.

Few-shot prompting improved some aspects of content generation.

Temperature 0.2 performed slightly better for structured prompting than temperature 0.9.

Generated product information should be verified before publishing to avoid unsupported claims.

9. Application Development

A Streamlit web application named GlowWrite was developed.

The application allows users to enter a cosmetic product name and generate descriptions using three prompting strategies:

Zero-shot

Few-shot

Structured

The generated descriptions are displayed separately, with options to copy and download the results.

10. Conclusion

This project demonstrates how Generative AI and prompt engineering can be used to automate cosmetic product description generation.

The experiments show that structured prompting at temperature 0.2 achieved the best overall evaluation score.

The project also demonstrates the integration of a Gemini API with Python and Streamlit to build a functional AI-powered application.

11. Future Enhancements

Add more cosmetic product datasets.

Improve factual accuracy and reduce unsupported claims.

Add product category selection.

Improve the user interface.

Support additional languages.

Project: TECHLURA AI Content Generator
Application Name: GlowWrite
Technologies: Python, Gemini AI, Streamlit