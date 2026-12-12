from fastapi import FastAPI
from fastapi import Body

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/posts")
def get_posts():
    return {"data": "These are my posts"}

# @app.get("/accounts")
# def get_accounts():
#     {
#         "accounts": ["Cash", "Bank", "Recenue"]
#     }

@app.post("/createposts")
def create_posts(payload: dict = Body(...)):
    print(payload)
    return {"new_post": payload}


# @app.post("/accounts")
# def create_account(payload: dict = Body(...)):
#     return {"account": payload}