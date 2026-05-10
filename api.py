from fastapi import FastAPI
from pydantic import BaseModel

from main import analyze_deal

app = FastAPI()

class DealRequest(BaseModel):
    deal: str

@app.get("/")
def home():
    return{"message":"Backend is running"}

@app.post("/analyze")
def analyze(data: DealRequest):

    try:
        result = analyze_deal(data.deal)

        return {
            "analysis": result
        }

    except Exception as e:

        return {
            "error": str(e)
        }