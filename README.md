# 🌦️ Weather AI Agent (Chain of Thought + Tool Calling)

A simple AI Weather Agent built with **Python**, **Groq**, and **Pydantic** that demonstrates how an LLM can reason step by step and use external tools to answer user queries.

The project implements a basic **ReAct (Reason + Act)** style workflow where the model plans its actions, invokes tools when necessary, observes the results, and finally generates a response.

---

## ✨ Features

* 🤖 AI-powered conversational weather assistant
* 🧠 Chain-of-Thought style reasoning using structured steps
* 🛠️ Tool calling architecture
* 📦 Structured JSON responses with Pydantic validation
* 💬 Multi-turn conversation using message history
* 🌤️ Live weather lookup using the `wttr.in` API
* 🔄 Observation loop that feeds tool outputs back to the LLM

---

## 🏗️ Architecture

```text
                User
                  │
                  ▼
        System Prompt + Messages
                  │
                  ▼
              Groq LLM
                  │
        ┌─────────┴─────────┐
        │                   │
      PLAN               TOOL CALL
        │                   │
        │             Execute Python Tool
        │                   │
        │                   ▼
        │            Weather API (wttr.in)
        │                   │
        │                   ▼
        └──────────── OBSERVE ────────────┐
                                          │
                                          ▼
                                      Groq LLM
                                          │
                                          ▼
                                   Final OUTPUT
```

---

## 🛠️ Technologies Used

* Python 3.10+
* Groq API
* Pydantic
* Requests
* Python Dotenv

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/sayan-dey12/weather_agent.git
cd weather_agent
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_api_key_here
```

You can obtain an API key from the Groq Developer Console.

---

## ▶️ Running the Project

```bash
python agent_full.py
```

Example:

```text
👉🏻 What is the weather in Delhi?
```

Output:

```text
🧠 Seems like the user wants the current weather.
🧠 I should use the available weather tool.
🛠️ get_weather(delhi)
🛠️ get_weather(delhi) = The weather in Delhi is Cloudy +28°C
🤖 The current weather in Delhi is cloudy with a temperature of 28°C.
```

---

## 🧠 Agent Workflow

The agent follows a structured reasoning process.

### START

Receives the user's query.

```json
{
  "step": "START",
  "content": "User wants to know today's weather."
}
```

---

### PLAN

The model decides what to do next.

```json
{
  "step": "PLAN",
  "content": "The weather tool is required."
}
```

---

### TOOL

The model requests a tool call.

```json
{
  "step": "TOOL",
  "tool": "get_weather",
  "input": "Delhi"
}
```

---

### OBSERVE

Python executes the requested tool and returns the result to the model.

```json
{
  "step": "OBSERVE",
  "tool": "get_weather",
  "output": "The weather in Delhi is Cloudy +28°C"
}
```

---

### OUTPUT

The model generates the final response.

```json
{
  "step": "OUTPUT",
  "content": "The current weather in Delhi is cloudy with a temperature of 28°C."
}
```

---

## 🔧 Available Tool

### `get_weather(city: str)`

Returns the current weather information for the specified city.

Example:

```python
get_weather("Delhi")
```

Returns:

```text
The weather in Delhi is Cloudy +28°C
```

---

## 📜 JSON Output Format

Every model response follows this schema.

```json
{
  "step": "PLAN | TOOL | OUTPUT",
  "content": "string",
  "tool": "optional",
  "input": "optional"
}
```

---

## 💡 Learning Objectives

This project demonstrates:

* Chain-of-Thought prompting
* ReAct-style agent design
* Tool calling
* Structured outputs
* Pydantic validation
* Prompt engineering
* Conversation history management
* External API integration

---

## 🚀 Possible Improvements

* Add multiple tools (calculator, web search, file system, etc.)
* Native Groq/OpenAI function calling
* Streaming responses
* Tool input validation with dedicated Pydantic models
* Agent state management
* Memory and conversation summarization
* Error recovery and retry logic
* Multi-agent collaboration
* FastAPI backend
* Web interface using React or Next.js

---

## 📄 License

This project is intended for learning and experimentation with LLM agents and tool calling.
