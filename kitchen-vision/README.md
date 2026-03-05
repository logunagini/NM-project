# Kitchen Vision – AI Powered Pantry Analysis and Smart Recipe Recommendation System

This is a Streamlit web application that allows users to upload a pantry image and get AI-powered analysis including detected ingredients, categorized pantry items, recipe recommendations, health scores, grocery lists, and ingredient substitutions.

## Features

- Upload pantry images (JPG, JPEG, PNG)
- Image preprocessing with OpenCV
- AI vision detection using Google Gemini API
- Ingredient categorization (Dry Storage, Cold Storage, Frozen, Fresh Produce)
- Recipe generation with cooking instructions
- Missing ingredient identification and grocery list generation
- Ingredient substitution suggestions
- Health evaluation with scores and explanations

## Tech Stack

- Python
- Streamlit
- OpenCV
- Google Gemini API
- Pillow
- NumPy
- python-dotenv

## Installation

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Set up your Google Gemini API key in `.env`
4. Run the app: `streamlit run app.py`

## Project Structure

```
kitchen-vision/
├── app.py
├── services/
│   ├── vision_service.py
│   ├── recipe_service.py
│   └── health_service.py
├── utils/
│   └── image_preprocess.py
├── assets/
├── requirements.txt
├── .env
└── README.md
```