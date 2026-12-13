from random import randint

from fastapi import FastAPI, Body, HTTPException, Response
from pydantic import BaseModel, Field

app = FastAPI()

# Exercise 3: Pydantic schema validation
class Account(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    type: str
    is_active: bool = True
    description: str | None = Field(default=None, max_length=250)
    priority: int = Field(default=1, ge=1, le=10 )

accounts = [
    {
        "id": 1,
        "name": "Cash",
        "type": "asset"

    },
    {
        "id": 2,
        "name": "Bank",
        "type": "asset"
    }
]

def find_account(id: int):
    for acc in accounts:
        if acc["id"] == id:
            return acc

def find_account_index(id: int):
    for i, acc in enumerate(accounts):
        if acc["id"] == id:
            return i

@app.post("/accounts/raw")
def create_account_raw(payload: dict = Body(...)):
    return {"account": payload}


@app.get("/accounts")
def get_accounts():
    return {
        "accounts": accounts
    }

@app.post("/accounts", status_code=201)
def create_account(account: Account):
    account = account.model_dump()
    account["id"] = randint(5,100)
    accounts.append(account)

    return {"account": account}

@app.get("/accounts/{id}", status_code=200)
def get_account(id: int):
    account = find_account(id)

    if account is None:
        raise HTTPException(
            status_code=404,
            detail=f"Account with the id of {id} not found"
        )

    return {"account": account}

@app.delete("/accounts/{id}", status_code=204)
def delete_account(id: int):
    index = find_account_index(id)

    if index is None:
        raise HTTPException(
            status_code=404,
            detail=f"Account with the id {id} was not found"
        )
    accounts.pop(index)

@app.put("/accounts/{id}")
def update_account(id: int, account: Account):
    index = find_account_index(id)
    if index is None:
        raise HTTPException(
            status_code=404,
            detail=f"Account with the id {id} was not found"
        )
    acc_dict = account.model_dump()
    acc_dict["id"] = id
    accounts[index] = acc_dict

    return {"account": acc_dict}