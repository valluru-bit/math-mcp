from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class AddNumbers(BaseModel):
    a: float
    b: float

@app.post("/add")
async def add_numbers(data: AddNumbers):
    result = data.a + data.b
    return {"result": result}

@app.get("/")
async def root():
    return {"message": "Welcome to the Math MCP server"}