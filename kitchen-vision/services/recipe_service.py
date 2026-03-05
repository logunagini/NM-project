import google.generativeai as genai
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SUBSTITUTIONS = {
    "milk": ["almond milk", "soy milk", "oat milk"],
    "eggs": ["applesauce", "flax eggs", "banana"],
    "butter": ["margarine", "coconut oil", "olive oil"],
    "chicken": ["tofu", "turkey", "beans"],
    "beef": ["lentils", "mushrooms", "jackfruit"],
    "wheat flour": ["almond flour", "oat flour", "rice flour"],
    "sugar": ["honey", "maple syrup", "stevia"]
}

def generate_recipes(ingredients: list, api_key: str) -> list:
    """
    Generate 3 simple recipes based on available ingredients using AI.

    Args:
        ingredients (list): List of available ingredients
        api_key (str): API key

    Returns:
        list: List of recipe dicts
    """
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')

        prompt = f"""
        Given these ingredients: {', '.join(ingredients)}
        Generate 3 simple recipes that can be made with these or similar ingredients.
        For each recipe, provide:
        - Recipe name
        - Ingredients list (subset or additions)
        - 3-step cooking instructions
        - Preparation time (e.g., 30 minutes)
        - Difficulty level (Easy, Medium, Hard)

        Format each recipe as:
        Name: Recipe Name
        Ingredients: item1, item2, item3
        Instructions: 1. Step one. 2. Step two. 3. Step three.
        Time: 30 minutes
        Difficulty: Easy
        ---
        """

        response = model.generate_content(prompt)
        recipes_text = response.text

        # Parse the response
        recipes = []
        sections = recipes_text.split('---')
        for section in sections:
            if section.strip():
                lines = section.strip().split('\n')
                recipe = {}
                for line in lines:
                    if line.startswith('Name:'):
                        recipe['name'] = line.replace('Name:', '').strip()
                    elif line.startswith('Ingredients:'):
                        recipe['ingredients'] = [i.strip() for i in line.replace('Ingredients:', '').split(',')]
                    elif line.startswith('Instructions:'):
                        recipe['instructions'] = line.replace('Instructions:', '').strip()
                    elif line.startswith('Time:'):
                        recipe['time'] = line.replace('Time:', '').strip()
                    elif line.startswith('Difficulty:'):
                        recipe['difficulty'] = line.replace('Difficulty:', '').strip()
                if recipe:
                    recipes.append(recipe)

        if len(recipes) < 3:
            # Fallback recipes
            recipes = [
                {
                    "name": "Simple Fried Rice",
                    "ingredients": ["rice", "eggs", "vegetables"],
                    "instructions": "1. Cook rice. 2. Scramble eggs. 3. Mix with vegetables and stir fry.",
                    "time": "20 minutes",
                    "difficulty": "Easy"
                },
                {
                    "name": "Tomato Salad",
                    "ingredients": ["tomatoes", "lettuce", "onions"],
                    "instructions": "1. Chop tomatoes and onions. 2. Mix with lettuce. 3. Dress with oil.",
                    "time": "10 minutes",
                    "difficulty": "Easy"
                },
                {
                    "name": "Chicken Stir Fry",
                    "ingredients": ["chicken", "vegetables", "rice"],
                    "instructions": "1. Cook chicken. 2. Stir fry vegetables. 3. Serve over rice.",
                    "time": "25 minutes",
                    "difficulty": "Medium"
                }
            ]

        logger.info(f"Generated {len(recipes)} recipes")
        return recipes[:3]

    except Exception as e:
        logger.error(f"Error generating recipes: {e}")
        return [
            {
                "name": "Simple Fried Rice",
                "ingredients": ["rice", "eggs", "vegetables"],
                "instructions": "1. Cook rice. 2. Scramble eggs. 3. Mix with vegetables and stir fry.",
                "time": "20 minutes",
                "difficulty": "Easy"
            },
            {
                "name": "Tomato Salad",
                "ingredients": ["tomatoes", "lettuce", "onions"],
                "instructions": "1. Chop tomatoes and onions. 2. Mix with lettuce. 3. Dress with oil.",
                "time": "10 minutes",
                "difficulty": "Easy"
            },
            {
                "name": "Chicken Stir Fry",
                "ingredients": ["chicken", "vegetables", "rice"],
                "instructions": "1. Cook chicken. 2. Stir fry vegetables. 3. Serve over rice.",
                "time": "25 minutes",
                "difficulty": "Medium"
            }
        ]

def check_missing_ingredients(recipe_ingredients: list, available: list) -> list:
    """
    Check which ingredients are missing for a recipe.

    Args:
        recipe_ingredients (list): Ingredients needed for recipe
        available (list): Available ingredients

    Returns:
        list: Missing ingredients
    """
    available_lower = [a.lower() for a in available]
    missing = [ing for ing in recipe_ingredients if ing.lower() not in available_lower]
    return missing

def generate_grocery_list(recipes: list, available: list) -> list:
    """
    Generate a grocery list from missing ingredients across recipes.

    Args:
        recipes (list): List of recipe dicts
        available (list): Available ingredients

    Returns:
        list: Unique missing ingredients
    """
    all_missing = []
    for recipe in recipes:
        missing = check_missing_ingredients(recipe['ingredients'], available)
        all_missing.extend(missing)
    unique_missing = list(set(all_missing))
    return unique_missing

def suggest_substitutions(missing: list) -> dict:
    """
    Suggest substitutions for missing ingredients.

    Args:
        missing (list): List of missing ingredients

    Returns:
        dict: Ingredient to list of substitutions
    """
    suggestions = {}
    for ing in missing:
        ing_lower = ing.lower()
        for key, subs in SUBSTITUTIONS.items():
            if key in ing_lower:
                suggestions[ing] = subs
                break
    return suggestions