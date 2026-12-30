from pydantic import BaseModel, Field
from typing import List, Optional

class ChatMessage(BaseModel):
    question: str = Field(..., min_length=2, max_length=1000, description="The question asked by the user.")