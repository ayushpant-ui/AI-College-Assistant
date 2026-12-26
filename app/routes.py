from fastapi import FastAPI, APIRouter

router = APIRouter()

router.get('/')
async def bootstrap():
    return { 
            "message": "ECMS AI Assistant initialized!"
        }

router.get('/chat')
async def chat():
    return {
        "message": "Chat endpoint is under construction."
    }

router.get()