from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from .llm import generate

app = FastAPI(title='Cookiemancer API')

class RecipeRequest(BaseModel):
    ingredients: str

class RecipeResponse(BaseModel):
    ingredients: List[str]
    steps: List[str]

@app.get('/recipe', response_model=RecipeResponse)
def get_recipe(body: RecipeRequest) -> RecipeResponse:
    ingredients = body.ingredients
    llm_recipe = generate(ingredients)
    return RecipeResponse(
        ingredients=llm_recipe['ingredients'],
        steps=llm_recipe['steps']
    )
