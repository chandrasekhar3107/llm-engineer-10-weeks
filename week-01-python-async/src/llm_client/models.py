from pydantic import BaseModel
class LLMRequest(BaseModel):
    prompt: str
    temperature: float = 0.7