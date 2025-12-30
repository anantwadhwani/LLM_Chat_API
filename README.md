# LLM Chat API (FastAPI + OpenAI)

## A FastAPI backend that exposes:
POST /chat
POST /chat-stream
Integrates with OpenAI GPT models.

## How to run
git clone <repo>
cd project
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY="..."
uvicorn main:app --reload

## Features

JSON validation
streaming responses
error handling
logging