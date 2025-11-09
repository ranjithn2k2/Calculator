from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow frontend (React) to access API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CalculationRequest(BaseModel):
    expression: str

@app.post("/calculate")
def calculate(request: CalculationRequest):
    try:
        # Only allow digits, operators, and parentheses for safety
        allowed = "0123456789+-*/(). "
        if not all(ch in allowed for ch in request.expression):
            return {"error": "Invalid characters in expression"}

        result = eval(request.expression)
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}
