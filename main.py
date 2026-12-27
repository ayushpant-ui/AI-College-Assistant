from fastapi import FASTAPI
from fastapi.middleware.cors import CORSMiddleware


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

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
