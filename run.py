from fastapi import FASTAPI

from app.routes import chatbot 

app = FASTAPI(
    title="ECMS AI Assistant",
    description="AI-powered assistant for Engineering College Management System",
    version="1.0.0",
)

app.include_router(
    chatbot.router,
    prefix="",
    tags=["Chatbot"]
)
