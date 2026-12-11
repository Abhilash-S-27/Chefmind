# 🤖 Groq-Agent | AI Research Assistant

An intelligent AI-powered research assistant built using **Python, Groq LLM, and LangChain**. It can search the web, retrieve information from Wikipedia, answer research questions, and save research results into files.

## ✨ Features

- 🧠 **AI-Powered Research:** Uses Groq LLM (`openai/gpt-oss-20b`) to understand and answer user queries.
- 🌐 **Web Search:** Retrieves information using DuckDuckGo.
- 📚 **Wikipedia Search:** Finds factual and encyclopedic information.
- 🛠️ **AI Tool Calling:** Automatically selects the appropriate tools based on user queries.
- 💬 **Chat History:** Maintains conversation context across queries.
- 📄 **Save Research:** Exports research results into text files.
- 📊 **Structured Responses:** Generates organized JSON responses using Pydantic.
- 🖥️ **Web Interface:** Provides an interactive interface using Flask.
- ⚡ **Live Progress Streaming:** Displays AI thinking and tool execution progress using Server-Sent Events (SSE).
- ⌨️ **Terminal Interface:** Supports research directly through the command line.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | Large Language Model |
| LangChain | AI agent and tool integration |
| Flask | Web application |
| Pydantic | Structured output validation |
| Wikipedia | Knowledge retrieval |
| DuckDuckGo | Web searching |
| HTML, CSS, JavaScript | Frontend interface |

## 📂 Project Structure

```text
Groq-Agent/
│
├── templates/
│   └── index.html
│
├── app.py
├── main.py
├── tools.py
├── test_api.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/Abhilash-S-27/Groq-Agent.git
```

**2. Navigate to the project**

```bash
cd Groq-Agent
```

**3. Install the dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure your Groq API key**

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/

## 🚀 Run the Project

### Option 1: Terminal-based AI Agent

```bash
python main.py
```

### Option 2: Flask Web Application

```bash
python app.py
```

Open your browser and visit:

http://localhost:5000

## 🔍 Available Research Tools

**1. Wikipedia Search**

Searches Wikipedia and retrieves summaries for factual information.

**2. Web Search**

Uses DuckDuckGo to retrieve information about current events and other topics.

**3. Save Research**

Saves research content into text files when requested.

**4. Date and Time**

Provides date and time information when relevant.

## 🔄 Working Process

1. User enters a research question.
2. Groq LLM processes the query.
3. LangChain agent decides which tools are required.
4. The agent searches Wikipedia or the web.
5. Retrieved information is processed by the LLM.
6. A structured research response is generated.
7. Results are displayed in the terminal or web interface.
8. Users can request their research to be saved.

## 🔐 Environment Variables

Keep your API key secure.

- Never upload your `.env` file to GitHub.
- Add `.env` to `.gitignore`.
- Never expose your Groq API key publicly.

## 👨‍💻 Author

**Abhilash S**

GitHub: https://github.com/Abhilash-S-27

## ⭐ Support

If you find this project useful, consider giving it a star!

---

**Built with Python, Groq and LangChain ❤️**
