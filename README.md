# AI Food & Recipe Assistant

A beginner-friendly web application that uses Python, Flask, and the Groq API to generate recipes from ingredients available at home.

## Features

- Accepts available ingredients
- Accepts dietary preference
- Accepts cuisine type
- Generates a recipe with an LLM
- Shows ingredients used and missing ingredients
- Provides preparation and cooking time
- Provides cooking steps
- Provides approximate nutrition information
- Provides serving suggestions

## Technologies

- Python
- Flask
- Groq API
- HTML
- CSS
- Gunicorn
- Render (for deployment)

## Local Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set your Groq API key

Windows PowerShell:

```powershell
$env:GROQ_API_KEY="YOUR_GROQ_API_KEY"
```

Windows Command Prompt:

```cmd
set GROQ_API_KEY=YOUR_GROQ_API_KEY
```

Do not commit your API key to GitHub.

### 3. Run locally

```bash
python app.py
```

Open:

http://127.0.0.1:5000

## Render Deployment

1. Push this project to a GitHub repository.
2. Create a Web Service on Render.
3. Connect the GitHub repository.
4. Render can use `render.yaml`, or set:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. In Render Environment Variables, add:
   - Key: `GROQ_API_KEY`
   - Value: your Groq API key
6. Deploy.

The API key must be stored as a Render environment variable, not inside the source code.
