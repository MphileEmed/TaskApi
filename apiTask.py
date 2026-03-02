from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

my_api = FastAPI()

class Payload(BaseModel):
    data: str

@my_api.post("/webhook")
def sort_characters(payload: Payload):
    if not isinstance(payload.data, str):
        raise HTTPException(status_code=400, detail="data must be a string")

    sorted_chars = sorted(list(payload.data))
    return {"word": sorted_chars}