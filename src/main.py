from fastapi import FastAPI
from routes import pipeline, chat

app = FastAPI(title="Meeting Intelligence API")

app.include_router(pipeline.router)
app.include_router(chat.router)