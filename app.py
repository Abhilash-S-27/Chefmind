import os
from flask import Flask, render_template, request
from groq import Groq

app = Flask(__name__)

def get_client():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY environment variable is not set.")
    return Groq(api_key=api_key)

@app.route("/", methods=["GET", "POST"])
def index():
    recipe = None
    error = None

    if request.method == "POST":
        ingredients = request.form.get("ingredients", "").strip()
        diet = request.form.get("diet", "").strip()
        cuisine = request.form.get("cuisine", "").strip()

        if not ingredients or not diet or not cuisine:
            error = "Please fill in all fields."
        else:
            prompt = f"""
You are an expert chef.

Create a recipe using the information below.

Available ingredients:
{ingredients}

Dietary preference:
{diet}

Cuisine:
{cuisine}

Instructions:
- Respect the dietary preference.
- Use the available ingredients as the main ingredients.
- If additional ingredients are needed, list them separately under Missing Ingredients.
- Make the recipe suitable for the requested cuisine.
- Do not claim exact medical or nutritional values; give approximate nutrition information.

Provide:
1. Recipe Name
2. Ingredients Used
3. Missing Ingredients
4. Preparation Time
5. Cooking Time
6. Step-by-step Cooking Instructions
7. Approximate Nutrition Summary
8. Serving Suggestions
"""

            try:
                client = get_client()
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.7,
                )
                recipe = response.choices[0].message.content
            except Exception as exc:
                error = f"Unable to generate the recipe: {exc}"

    return render_template(
        "index.html",
        recipe=recipe,
        error=error
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
