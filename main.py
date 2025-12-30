import logging
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from openai import OpenAI

# -----------------------
# LOGGING CONFIG
# -----------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

app = FastAPI()
client = OpenAI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": req.message}
        ]
    )
    answer = response.choices[0].message.content
    return {"reply": answer}


@app.post("/chat-stream")
async def chat_stream(req: ChatRequest):
    logging.info(f"Incoming message: {req.message}")

    def event_stream():
        try:
            with client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": req.message}],
                stream=True,
            ) as stream:
                for chunk in stream:
                    content = chunk.choices[0].delta.content
                    if content:
                        yield content

        except Exception as e:
            logging.error(f"Streaming failed: {str(e)}")
            # Yield an error message to client
            yield "\n[Error: Streaming failed]"

    try:
        return StreamingResponse(event_stream(), media_type="text/plain")
    except Exception as e:
        logging.error(f"StreamingResponse failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
