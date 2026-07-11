# Customer Support Chatbot

## Description
The Customer Support Chatbot is a Python-based AI chatbot that provides quick and intelligent responses to customer queries. The chatbot uses the Groq API for generating responses, maintains conversation memory, logs all interactions, and includes error handling with OpenAI to Groq fallback.

## Features
- AI-powered customer support responses
- Conversation memory to maintain chat history
- Error handling with API fallback (OpenAI → Groq)
- Chat logging to store user queries and chatbot responses
- Environment variable support using `.env`

## Technologies Used
- Python
- Groq API
- OpenAI API
- python-dotenv

## Project Structure
```
CustomerSupportChatbot/
│── chatbot.py
│── requirements.txt
│── .env
│── .gitignore
│── chat_log.txt
```

## Installation
1. Clone the repository.
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
3. Add your API keys in the `.env` file:
   ```
   OPENAI_API_KEY=your_openai_api_key
   GROQ_API_KEY=your_groq_api_key
   ```
4. Run the chatbot:
   ```
   python chatbot.py
   ```

## Example
```
You: Hello
Chatbot: Hello! How can I assist you today?

You: What is Python?
Chatbot: Python is a high-level programming language...
```

## Project Tasks Completed
- AI Response Generation
- Conversation Memory
- API Fallback (OpenAI →
