from fastapi import FASTAPI 

app = FASTAPI(
    title="ECMS AI Assistant",
    description="AI-powered assistant for Engineering College Management System",
    version="1.0.0",
)

@app.get('/')
async def bootstrap():
    return {
        "message": "ECMS AI Assistant initialized!"
    }
