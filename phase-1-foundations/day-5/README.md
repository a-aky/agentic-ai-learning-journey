# Day 5 – LLM API CLI Chatbot

A simple command-line chatbot built with Python and the OpenAI API. The application accepts user questions, sends them to an LLM, and displays the generated responses in the terminal.

## Features

- Command-line interaction with an LLM.
- Uses the OpenAI Python SDK.
- Loads API configuration from environment variables.
- Keeps API credentials outside the source code using a `.env` file.
- Uses system instructions to define the assistant's behavior.
- Handles API errors and unexpected exceptions.
- Supports continuous interaction until the user enters `exit`.

## Technologies

- Python
- OpenAI Python SDK
- python-dotenv
- OpenAI Responses API

## Project Structure

```text
day5_llm_api/
│
├── chatbot.py
├── requirements.txt
├── .env                 # Local configuration; not committed
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.10 or a compatible version supported by the installed dependencies.
- An OpenAI API key.
- Access to an API-supported model.

**Note:** ChatGPT subscriptions and OpenAI API billing are separate. API access and available credits depend on your account.

## Setup and Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd day5_llm_api
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=your_api_supported_model
```

Replace the placeholder values with your own configuration. Never commit this file or share your API key.

### 5. Run the application

```bash
python chatbot.py
```

## Usage

Once the application starts, enter a question in the terminal.

Example:

```text
IT Support AI Assistant
Type 'exit' to close the application.

You: What does HTTP 500 mean?

Assistant: HTTP 500 indicates an internal server error...
```

Enter `exit` to close the application.

## Configuration and Security

- API credentials are loaded from environment variables using `python-dotenv`.
- The `.env` file is excluded through `.gitignore`.
- Do not hardcode API keys in Python source files.
- Do not print or expose API credentials in application logs.

## Current Limitations

This is an introductory LLM API application, not a complete autonomous agent.

- Conversation history is not persisted between requests.
- No external tools or function calling are implemented.
- No RAG or document retrieval is implemented.
- No database or long-term memory is implemented.
- No automated evaluation or retry mechanism is implemented.

These capabilities can be explored in later stages of the Agentic AI roadmap.

## Learning Objectives

This project demonstrates the fundamentals of:

- Connecting a Python application to an LLM API.
- Understanding API clients and model providers.
- Using system instructions and user input.
- Managing API credentials securely.
- Handling API errors.
- Building a basic command-line LLM application.

---

**Learning Project:** Agentic AI Roadmap – Day 5  
**Project:** LLM API CLI Chatbot