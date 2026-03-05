import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Simple nutritional data (approximate per serving)
NUTRITION_DATA = {
    "chicken": {"calories": 200, "protein": 25, "fiber": 0, "fat": 10},
    "beef": {"calories": 250, "protein": 20, "fiber": 0, "fat": 15},
    "fish": {"calories": 150, "protein": 20, "fiber": 0, "fat": 5},
    "eggs": {"calories": 70, "protein": 6, "fiber": 0, "fat": 5},
    "milk": {"calories": 100, "protein": 8, "fiber": 0, "fat": 3},
    "rice": {"calories": 200, "protein": 4, "fiber": 1, "fat": 0},
    "pasta": {"calories": 200, "protein": 7, "fiber": 2, "fat": 1},
    "vegetables": {"calories": 50, "protein": 2, "fiber": 3, "fat": 0},
    "fruits": {"calories": 80, "protein": 1, "fiber": 2, "fat": 0},
    "nuts": {"calories": 160, "protein": 6, "fiber": 2, "fat": 14},
    "beans": {"calories": 120, "protein": 8, "fiber": 6, "fat": 1},
    "cheese": {"calories": 100, "protein": 7, "fiber": 0, "fat": 8},
    "butter": {"calories": 100, "protein": 0, "fiber": 0, "fat": 11},
    "sugar": {"calories": 50, "protein": 0, "fiber": 0, "fat": 0},
    "flour": {"calories": 100, "protein": 3, "fiber": 1, "fat": 0},
    "tomatoes": {"calories": 20, "protein": 1, "fiber": 1, "fat": 0},
    "lettuce": {"calories": 10, "protein": 1, "fiber": 1, "fat": 0},
    "onions": {"calories": 40, "protein": 1, "fiber": 1, "fat": 0},
    "carrots": {"calories": 30, "protein": 1, "fiber": 2, "fat": 0},
    "potatoes": {"calories": 80, "protein": 2, "fiber": 2, "fat": 0},
    "apples": {"calories": 80, "protein": 0, "fiber": 2, "fat": 0},
    "bananas": {"calories": 100, "protein": 1, "fiber": 2, "fat": 0}
}

def evaluate_health(recipe: dict) -> dict:
    """
    Evaluate the health score of a recipe based on simple heuristics.

    Args:
        recipe (dict): Recipe dict with ingredients

    Returns:
        dict: Health score and explanation
    """
    ingredients = recipe.get('ingredients', [])
    total_calories = 0
    total_protein = 0
    total_fiber = 0
    total_fat = 0

    for ing in ingredients:
        ing_lower = ing.lower()
        data = NUTRITION_DATA.get(ing_lower, {"calories": 50, "protein": 1, "fiber": 1, "fat": 1})  # Default
        total_calories += data["calories"]
        total_protein += data["protein"]
        total_fiber += data["fiber"]
        total_fat += data["fat"]

    # Heuristic scoring
    score = 5  # Base

    if total_protein > 20:
        score += 2
    elif total_protein > 10:
        score += 1

    if total_fiber > 5:
        score += 2
    elif total_fiber > 2:
        score += 1

    if total_fat < 10:
        score += 1
    elif total_fat > 20:
        score -= 1

    if total_calories < 300:
        score += 1
    elif total_calories > 600:
        score -= 1

    score = max(1, min(10, score))

    explanation = f"Calories: {total_calories}, Protein: {total_protein}g, Fiber: {total_fiber}g, Fat: {total_fat}g. "

    if score >= 8:
        explanation += "Excellent balance of nutrients."
    elif score >= 6:
        explanation += "Good nutritional profile."
    elif score >= 4:
        explanation += "Moderate health benefits."
    else:
        explanation += "Consider adding more vegetables or lean proteins."

    return {"score": score, "explanation": explanation}