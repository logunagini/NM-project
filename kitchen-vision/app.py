import streamlit as st
from PIL import Image
import os
from dotenv import load_dotenv

# Import services
from services.vision_service import detect_ingredients, categorize_ingredients
from services.recipe_service import generate_recipes, generate_grocery_list, suggest_substitutions
from services.health_service import evaluate_health
from utils.image_preprocess import preprocess_image

# Load environment variables
load_dotenv()
API_KEY = os.getenv('GEMINI_API_KEY')

st.set_page_config(page_title="Kitchen Vision", page_icon="🍳")

st.title("🍳 Kitchen Vision – AI Powered Pantry Analysis")

st.markdown("""
Upload a photo of your pantry to get AI-powered ingredient detection, recipe recommendations, and more!
""")

# File uploader
uploaded_file = st.file_uploader("Choose a pantry image (JPG, JPEG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display uploaded image
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Pantry Image", use_column_width=True)

    # Preprocess image
    with st.spinner("Preprocessing image..."):
        processed_image = preprocess_image(image)

    st.image(processed_image, caption="Processed Image", use_column_width=True)

    # Detect ingredients
    with st.spinner("Analyzing image with AI..."):
        ingredients = detect_ingredients(processed_image, API_KEY)

    st.subheader("Detected Ingredients")
    st.write(", ".join(ingredients))

    # Categorize
    categorized = categorize_ingredients(ingredients)
    st.subheader("Categorized Pantry Items")
    for cat, items in categorized.items():
        if items:
            st.write(f"**{cat}:** {', '.join(items)}")

    # Generate recipes
    with st.spinner("Generating recipes..."):
        recipes = generate_recipes(ingredients, API_KEY)

    st.subheader("Recommended Recipes")
    for i, recipe in enumerate(recipes, 1):
        st.write(f"**{i}. {recipe['name']}**")
        st.write(f"*Ingredients:* {', '.join(recipe['ingredients'])}")
        st.write(f"*Instructions:* {recipe['instructions']}")
        st.write(f"*Prep Time:* {recipe['time']}")
        st.write(f"*Difficulty:* {recipe['difficulty']}")

        # Health score
        health = evaluate_health(recipe)
        st.write(f"*Health Score:* {health['score']}/10 - {health['explanation']}")

        st.markdown("---")

    # Grocery list
    grocery_list = generate_grocery_list(recipes, ingredients)
    if grocery_list:
        st.subheader("Grocery List (Missing Ingredients)")
        st.write(", ".join(grocery_list))

        # Substitutions
        subs = suggest_substitutions(grocery_list)
        if subs:
            st.subheader("Ingredient Substitution Suggestions")
            for ing, alternatives in subs.items():
                st.write(f"**{ing}:** {', '.join(alternatives)}")
    else:
        st.success("You have all ingredients needed for these recipes!")

else:
    st.info("Please upload an image to get started.")

# Footer
st.markdown("---")
st.markdown("Built with Streamlit and Google Gemini AI.")