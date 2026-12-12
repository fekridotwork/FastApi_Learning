from fastapi import FastAPI, Body
from pydantic import BaseModel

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
    name: str
    type: str


@app.post("/accounts")
def create_account(account: Account):
    return {"account": account}