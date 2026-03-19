# 🧠 LLM Code Debugging Assistant

## Overview
This project is an AI-powered code debugging assistant built using Llama models via the Ollama API.

It allows users to paste code and receive structured debugging feedback including:
- Error identification
- Explanation
- Beginner-friendly reasoning
- Corrected code

---

## 🚀 Features

- Multi-turn conversation support
- Debug mode for analyzing code
- Structured output formatting
- Beginner-friendly explanations
- Memory simulation using message history
- Runs locally using Ollama

---

## 🛠️ Tech Stack

- Python
- Ollama (Llama 3.2)
- OpenAI-compatible API

---

## ⚙️ Setup Instructions

### 1. Install Ollama
https://ollama.com

### 2. Pull model : ollama pull llama3.2
### 3. Install dependencies : pip install -r requirements.txt
### 4. Run the app : python app.py

---

## 🧪 Usage

### Commands

- `debug` → Enter debugging mode
- `clear` → Reset memory
- `history` → View conversation
- `exit` → Quit program

---

## 💡 Example
You: debug
Paste your code (type END to finish):
numbers = [1,2,3]
print(numbers[5])
END


### Output

Error Type: IndexError
What Went Wrong: Attempted to access an index that does not exist
Why It Happened: The list has only 3 elements (0–2)
Fixed Code:
print(numbers[2])


---

## 🧠 Concepts Demonstrated

- LLM inference
- Prompt engineering
- Context window
- Stateless → memory simulation
- Structured AI output design

---

## 📸 Demo

![Demo](demo.png)

---

## 🎯 Future Improvements

- Language detection (Python, Java, etc.)
- File upload support
- Web UI (Streamlit)
- RAG integration

---

## 👨‍💻 Author

Vishruth