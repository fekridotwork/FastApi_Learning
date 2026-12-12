from fastapi import FastAPI, Body
from pydantic import BaseModel, Field

app = FastAPI()


# Exercise 1: GET endpoint
@app.get("/accounts")
def get_accounts():
    return {
        "accounts": ["Cash", "Bank", "Revenue"]
    }


# Exercise 2: POST endpoint with raw request body
@app.post("/accounts/raw")
def create_account_raw(payload: dict = Body(...)):
    return {"account": payload}


# Exercise 3: Pydantic schema validation
class Account(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    type: str
    is_active: bool = True
    description: str | None = Field(default=None, max_length=250)
    priority: int = Field(default=1, ge=1, le=10 )

@app.post("/accounts")
def create_account(account: Account):
    return {"account": account}