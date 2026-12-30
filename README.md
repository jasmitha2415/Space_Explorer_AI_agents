# 🚀 Space Explorer AI

Space Explorer AI is a Python-based AI agent that answers space-related questions using a Large Language Model (LLM) and NASA's Astronomy Picture of the Day (APOD) API.

The project demonstrates how an AI agent can understand user queries, decide when to use an external tool, retrieve real-time data, and generate meaningful responses.

## ✨ Features

- Answers space-related questions in simple English.
- Uses Groq API for LLM-powered responses.
- Integrates NASA's Astronomy Picture of the Day API.
- Implements LLM Function Calling (Tool Calling).
- Retrieves NASA data when required.
- Maintains conversation history.
- Handles API errors and exceptions.
- Interactive command-line interface.

## 🛠️ Technologies Used

- Python
- Groq API
- LLM – `openai/gpt-oss-20b`
- NASA APOD API
- Requests
- JSON
- Python-dotenv

## ⚙️ How It Works

1. The user enters a space-related question.
2. The question is sent to the Groq LLM.
3. The LLM decides whether NASA data is required.
4. If required, the Python application executes the NASA API tool.
5. NASA returns astronomy picture information.
6. The retrieved data is sent back to the LLM.
7. The LLM generates the final response for the user.

## 📂 Project Structure

```text
space-explorer-ai/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

## 🔧 Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/space-explorer-ai.git
```

**2. Navigate to the project directory**

```bash
cd space-explorer-ai
```

**3. Create a virtual environment**

```bash
python3 -m venv .venv
```

**4. Activate the virtual environment**

Mac/Linux:

```bash
source .venv/bin/activate
```

**5. Install dependencies**

```bash
pip install groq requests python-dotenv
```

**6. Configure API key**

Create a `.env` file in the project directory:

```text
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

**7. Run the application**

```bash
python main.py
```

## 💬 Example Usage

```text
================================
       SPACE EXPLORER AI
================================

Ask me anything about space!
Type 'exit' to stop.

You: Tell me about black holes.

Space Explorer AI: [AI-generated explanation]

You: Tell me about NASA's latest astronomy picture.

Space Explorer AI: [NASA picture information and explanation]
```

## 🎯 Learning Objectives

This project helped me understand and implement:

- How LLM APIs interact with Python applications.
- How function calling works in AI agents.
- How an LLM decides when to use external tools.
- How external APIs provide information to an AI agent.
- How conversation history is maintained.
- How to handle API responses and errors.

## 🚀 Future Improvements

- Integrate NASA Mars Rover API.
- Add asteroid tracking capabilities.
- Display NASA images directly in the application.
- Build a web-based user interface.
- Improve agent memory and conversation management.
- Integrate additional space-related data sources.

## 👩‍💻 Author

Developed as a hands-on project to explore AI agents, LLMs, API integrations, and space technology.

**Built with curiosity for AI and space exploration.** 🌌
