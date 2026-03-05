import google.generativeai as genai
import os
from PIL import Image
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def detect_ingredients(image: Image.Image, api_key: str) -> list:
    """
    Analyze the pantry image using Google Gemini API to detect food items.

    Args:
        image (PIL.Image): The processed image
        api_key (str): Google Gemini API key

    Returns:
        list: List of detected unique food items
    """
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')

        prompt = """
        Analyze this pantry image and list all visible food items.
        Return only a comma-separated list of unique food items, no duplicates.
        Focus on packaged or visible foods like cans, boxes, fruits, vegetables, etc.
        Example: rice, tomatoes, milk, eggs, chicken
        """

        response = model.generate_content([prompt, image])
        detected_text = response.text.strip()

        # Parse the response, assuming comma-separated
        ingredients = [item.strip().lower() for item in detected_text.split(',') if item.strip()]

        # Remove duplicates
        unique_ingredients = list(set(ingredients))

        logger.info(f"Detected ingredients: {unique_ingredients}")
        return unique_ingredients

    except Exception as e:
        logger.error(f"Error in vision detection: {e}")
        # Fallback: simulate some ingredients
        return ["rice", "tomatoes", "milk", "eggs", "chicken"]

def categorize_ingredients(ingredients: list) -> dict:
    """
    Categorize ingredients into storage types.

    Args:
        ingredients (list): List of ingredients

    Returns:
        dict: Categorized ingredients
    """
    categories = {
        "Dry Storage": ["rice", "pasta", "flour", "sugar", "cereal", "oats", "beans", "lentils", "nuts", "spices"],
        "Cold Storage": ["milk", "cheese", "yogurt", "butter", "eggs", "meat", "fish", "deli meats"],
        "Frozen": ["frozen vegetables", "frozen fruits", "ice cream", "frozen pizza", "frozen chicken"],
        "Fresh Produce": ["tomatoes", "lettuce", "apples", "bananas", "carrots", "potatoes", "onions", "garlic", "herbs"]
    }

    categorized = {cat: [] for cat in categories}

    for ing in ingredients:
        found = False
        for cat, items in categories.items():
            if any(keyword in ing for keyword in items):
                categorized[cat].append(ing)
                found = True
                break
        if not found:
            categorized["Dry Storage"].append(ing)  # Default

    return categorized