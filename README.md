# 🍳 ChefMind – AI-Powered Recipe Generator

**ChefMind** is an AI-powered recipe generation web application that helps users create delicious recipes using the ingredients they already have.

Powered by the Groq AI API, ChefMind generates personalized recipes based on available ingredients, dietary preferences, and cuisine choices.

## ✨ Features

- 🤖 **AI Recipe Generation** – Generates recipes using artificial intelligence.
- 🥕 **Ingredient-Based Recipes** – Suggests recipes using available ingredients.
- 🥗 **Dietary Preferences** – Supports different dietary requirements.
- 🌎 **Multiple Cuisines** – Generates recipes based on selected cuisines.
- 📝 **Step-by-Step Instructions** – Provides easy-to-follow cooking instructions.
- ⏱️ **Cooking Time** – Displays preparation and cooking time.
- 🛒 **Missing Ingredients** – Identifies additional ingredients required.
- 📊 **Nutrition Summary** – Provides approximate nutritional information.
- 💻 **Simple Web Interface** – Easy-to-use interface built with Flask.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| Groq API | AI-powered recipe generation |
| GPT-OSS-20B | Language model |
| HTML | Webpage structure |
| CSS | Styling and design |
| JavaScript | Frontend interactions |
| Gunicorn | Production server |

## 📂 Project Structure

```text
Chefmind/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   └── index.html
│
├── app.py
├── requirements.txt
├── render.yaml
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Abhilash-S-27/Chefmind.git
```

### 2. Navigate to the project folder

```bash
cd Chefmind
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Groq API Key

Create a `.env` file or configure the environment variable in your terminal.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/

On Windows PowerShell, you can set it using:

```powershell
$env:GROQ_API_KEY="your_api_key"
```

### 6. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://localhost:5000
```

## 🔄 How It Works

1. User opens the ChefMind web application.
2. User enters available ingredients.
3. User selects dietary preferences.
4. User chooses a cuisine.
5. Flask receives the submitted information.
6. The Groq API processes the recipe-generation prompt.
7. The AI generates a personalized recipe.
8. The generated recipe is displayed on the webpage.

## 🍽️ Recipe Output

ChefMind generates the following information:

- Recipe Name
- Ingredients Used
- Missing Ingredients
- Preparation Time
- Cooking Time
- Step-by-Step Cooking Instructions
- Approximate Nutrition Summary
- Serving Suggestions

## 🔐 Security

- Keep your Groq API key private.
- Never upload your `.env` file to GitHub.
- Use environment variables to manage API credentials.
- Add `.env` to `.gitignore`.

## 🚀 Future Improvements

- User registration and login.
- Save and manage favorite recipes.
- Recipe image generation.
- Calorie and nutrition tracking.
- Voice-based ingredient input.
- Personalized meal planning.
- Download recipes as PDF.

## 👨‍💻 Author

**Abhilash S**

GitHub: https://github.com/Abhilash-S-27

## ⭐ Support

If you find ChefMind useful, consider giving this repository a ⭐ on GitHub!

---

**Built with ❤️ using Python, Flask and Groq AI.**
