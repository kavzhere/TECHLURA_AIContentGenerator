
# Strategy 1: Zero-shot prompting

def zero_shot_prompt(product):
    return f"""
You are a professional cosmetics product copywriter.

Write an attractive product description using only the
information provided below.

Product: {product['product_name']}
Category: {product['category']}
Ingredients: {product['ingredients']}
Features: {product['features']}
Target Audience: {product['target_audience']}

Rules:
1. Do not invent ingredients or product benefits.
2. Do not make unsupported medical or skincare claims.
3. If information is missing, do not guess.
4. Use friendly and professional language.
5. Keep the description between 50 and 80 words.
"""


# Strategy 2: Few-shot prompting

def few_shot_prompt(product):
    return f"""
You are a cosmetics product copywriter.

Example:
Input:
Product: Rose Lip Balm
Category: Lip Care
Ingredients: Shea Butter
Features: Moisturizing lip balm

Output:
Discover a simple addition to your lip care routine
with Rose Lip Balm. Formulated with Shea Butter,
this moisturizing lip balm is designed for everyday use.

Now write a description for:

Product: {product['product_name']}
Category: {product['category']}
Ingredients: {product['ingredients']}
Features: {product['features']}
Target Audience: {product['target_audience']}

Rules:
- Use only the supplied information.
- Never invent product benefits or certifications.
- Do not make medical or guaranteed results claims.
- Keep it between 50 and 80 words.
"""


# Strategy 3: Role-based and structured prompting

def structured_prompt(product):
    return f"""
Role: You are an ethical cosmetics marketing specialist.

Task: Create a professional product description.

Product Details:
Name: {product['product_name']}
Category: {product['category']}
Ingredients: {product['ingredients']}
Features: {product['features']}
Target Audience: {product['target_audience']}

Output Format:
Product Title:
Product Description:
Key Features:

Strict Guidelines:
- Only use verified details supplied in the input.
- Never invent ingredients, benefits, or certifications.
- Avoid unsupported whitening, anti-aging, or medical claims.
- Clearly mention when information is not provided.
- Use attractive but honest marketing language.
"""
