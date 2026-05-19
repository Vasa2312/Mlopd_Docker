# Import packages
import json
from transformers import pipeline

# Define constants
MODEL_DIR = '/app/src/local_model'
MAX_TOKENS = 1024
INGREDIENT_SYSTEM_PROMPT = '''
You are a baking assistant that identifies correct ingredients for cookie recipes.

Some ingredients in the user list may be distractors. Identify only ingredients that make sense for a recipe and ignore the rest.

Return the correct ingredients strictly as JSON that follows this schema:
{
  "ingredients": [string],
}

Rules:
- Do not include explanations or extra text.
'''.strip()
INGREDIENT_USER_PROMPT = 'Identify the correct cookie ingredients from this list:\n'
RECIPE_SYSTEM_PROMPT = '''
You are a baking assistant that writes clear, correct cookie recipes.

Return the recipe strictly as JSON that follows this schema:
{
  "ingredients": [string],
  "steps": [string]
}

Rules:
- Do not include explanations or extra text.
'''.strip()
RECIPE_USER_PROMPT = 'Create a cookie recipe using the ingredients from this list:\n'

# Define functions to create messages
def create_ingredient_messages(ingredients: str) -> list[dict]:
    return [
        {'role': 'system', 'content': INGREDIENT_SYSTEM_PROMPT},
        {'role': 'user', 'content': INGREDIENT_USER_PROMPT + ingredients},
    ]

def create_recipe_messages(ingredients: str) -> list[dict]:
    return [
        {'role': 'system', 'content': RECIPE_SYSTEM_PROMPT},
        {'role': 'user', 'content': RECIPE_USER_PROMPT + ingredients},
    ]

# Define functions to parse response
def parse_response(response: list) -> tuple:
    text = response[0]['generated_text']
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f'Invalid JSON in model response: {text.strip()}') from exc

# Create text-generation pipeline
pipe = pipeline(
    'text-generation',
    model=MODEL_DIR
)

def generate(ingredients: str):
    ingredients_messages = create_ingredient_messages(ingredients)
    response = pipe(
        ingredients_messages,
        max_new_tokens=MAX_TOKENS,
        return_full_text=False,
    )
    response = parse_response(response)
    ingredients = '\n'.join(response['ingredients'])
    recipe_messages = create_recipe_messages(ingredients)
    response = pipe(
        recipe_messages,
        max_new_tokens=MAX_TOKENS,
        return_full_text=False,
    )
    return parse_response(response)
