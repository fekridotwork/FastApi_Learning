from fastapi import FastAPI
from fastapi import Body
from pydantic import BaseModel

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str


@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/posts")
def get_posts():
    return {"data": "These are my posts"}


@app.post("/createposts")
def create_posts(post: Post):
    print(post)
    return {"new_post": post}

