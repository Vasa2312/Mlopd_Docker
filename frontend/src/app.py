import requests
import gradio as gr

FRONTEND_PORT = 7860
BACKEND_URL = 'http://172.31.194.226:8000/recipe'

def get_recipe(ingredients: str) -> str:
    ingredients = ingredients.strip()
    if not ingredients:
        return '<p>Please enter some ingredients.</p>'
    body = {'ingredients': ingredients}
    try:
        response = requests.get(BACKEND_URL, json=body, timeout=300)
        response.raise_for_status()
        json_recipe = response.json()
        return format_recipe(json_recipe)
    except requests.RequestException as exc:
        return f'<p>Backend request failed: {exc}</p>'
    except ValueError:
        return '<p>Backend returned invalid JSON.</p>'

def format_recipe(recipe: dict) -> str:
    ingredients_html = ''.join(
        f'<li>{ingredient}</li>'
        for ingredient in recipe['ingredients']
    )
    steps_html = ''.join(
        f'<li>{step}</li>'
        for step in recipe['steps']
    )
    return f'''
    <div style="padding: 16px; line-height: 1.6;">
        <h2>Ingredients</h2>
        <ul>
            {ingredients_html}
        </ul>
        <h2>Steps</h2>
        <ol>
            {steps_html}
        </ol>
    </div>
    '''

with gr.Blocks(title='Cookiemancer', fill_height=True) as demo:
    gr.HTML('<h1 style="text-align: center;">Cookiemancer</h1>')

    with gr.Row(equal_height=True):
        with gr.Column(scale=1):
            ingredients = gr.Textbox(
                label='Ingredients',
                placeholder='Enter one ingredient per line.',
                lines=30,
                max_lines=30,
            )
        with gr.Column(scale=1):
            html_recipe = gr.HTML(
                label='Recipe',
            )

    with gr.Row():
        with gr.Column(scale=1):
            pass
        with gr.Column(scale=0):
            generate_button = gr.Button('Generate Recipe', size='lg')
        with gr.Column(scale=1):
            pass

    generate_button.click(
        fn=get_recipe,
        inputs=ingredients,
        outputs=html_recipe,
    )

demo.launch()
