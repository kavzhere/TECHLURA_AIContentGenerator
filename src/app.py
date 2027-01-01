\
import streamlit as st
import time

from llm import generate_content
from prompts import (
    zero_shot_prompt,
    few_shot_prompt,
    structured_prompt
)

st.set_page_config(
    page_title="GlowWrite | AI Beauty Copywriter",
    page_icon="💎",
    layout="wide"
)

# BLUE AND WHITE THEME
st.markdown("""
<style>
.stApp {
    background: #f4f8ff;
    color: #17365d;
}

.main-title {
    color: #174a85;
    text-align: center;
    font-size: 45px;
    font-weight: 800;
}

.subtitle {
    text-align: center;
    color: #6481a5;
    font-size: 17px;
}

div.stButton > button {
    background: #2463a6;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: 600;
}

div.stButton > button:hover {
    background: #174a85;
    color: white;
}

.product-card {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #dce8f7;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown(
    '<div class="main-title">💎 GlowWrite</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered cosmetic product description generator'
    '</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# PRODUCT INPUT
st.subheader("✨ Create Your Product Description")

product_name = st.text_input(
    "Enter Product Name",
    placeholder="Example: Vaseline Gluta Hya"
)

if st.button("Generate Descriptions ✨", use_container_width=True):

    if not product_name.strip():
        st.warning("Please enter a product name.")

    else:
        product = {
            "product_name": product_name.strip(),
            "category": "Not provided",
            "ingredients": "Not provided",
            "features": "Not provided",
            "target_audience": "Not specified"
        }

        strategies = {
            "Zero-shot": zero_shot_prompt,
            "Few-shot": few_shot_prompt,
            "Structured": structured_prompt
        }

        results = {}

        progress = st.progress(0)

        for index, (name, prompt_function) in enumerate(
            strategies.items()
        ):
            with st.spinner(f"Generating {name} description..."):
                try:
                    prompt = prompt_function(product)

                    results[name] = generate_content(
                        prompt,
                        temperature=0.2
                    )

                except Exception as error:
                    results[name] = f"Generation failed: {error}"

            progress.progress((index + 1) / 3)

            if index < 2:
                time.sleep(5)

        st.session_state["results"] = results
        st.session_state["product_name"] = product_name.strip()

        progress.empty()
        st.success("Descriptions generated successfully!")

# DISPLAY THREE STRATEGIES
if "results" in st.session_state:

    st.divider()
    st.subheader("🌟 Generated Descriptions")

    tabs = st.tabs([
        "Zero-shot",
        "Few-shot",
        "Structured"
    ])

    for tab, name in zip(
        tabs,
        ["Zero-shot", "Few-shot", "Structured"]
    ):
        with tab:
            st.markdown(f"### {name} Prompting")

            result = st.session_state["results"][name]

            st.markdown(result)

            # Copy-friendly text block
            st.code(result, language=None)

            st.download_button(
                "Download Description",
                data=result,
                file_name=f"{name.lower()}_description.txt",
                mime="text/plain",
                key=f"download_{name}"
            )

    st.caption(
        "AI-generated drafts. Verify product information "
        "and claims before publishing."
    )

# FEATURED PRODUCTS
st.divider()

st.title("🛍️ Explore Beauty Products")

st.write(
    "Discover selected cosmetic products and visit "
    "their official product pages."
)

products = [
    {
        "name": "Cetaphil Gentle Skin Cleanser",
        "category": "Face Cleanser",
        "url": "https://www.cetaphil.in/products/cleansers/gentle-skin-cleanser/8906005274105.html"
    },
    {
        "name": "Minimalist Vitamin C 10% Serum",
        "category": "Face Serum",
        "url": "https://beminimalist.co/products/vitamin-c-ethyl-ascorbic-acid-10-acetyl-glucosamine-1"
    },
    {
        "name": "Minimalist Vitamin C + E + Ferulic 16%",
        "category": "Face Serum",
        "url": "https://beminimalist.co/products/vitamin-c-e-ferulic-16"
    }
]

col1, col2 = st.columns(2)

for index, item in enumerate(products):

    with [col1, col2][index % 2]:

        st.markdown(
            f"""
            <div class="product-card">
                <h4>{item['name']}</h4>
                <p>Category: {item['category']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.link_button(
            "View Official Product ↗",
            item["url"],
            use_container_width=True
        )

st.divider()

st.markdown(
    "<center>💙 GlowWrite | Powered by Python, Streamlit and Gemini AI</center>",
    unsafe_allow_html=True
)
