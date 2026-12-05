from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate, PostResponse

app = FastAPI()

@app.get("/hello-world")
def hello_world():
    return {"message": "Hello World"}

text_posts = {}
@app.post("/create")
def create_post(post:PostCreate) -> PostResponse:
    new_post = {"title": post.title, "content": post.content}
    post_id = max(text_posts.keys(), default=0) + 1
    text_posts[post_id] = new_post
    return new_post

@app.get("/posts")
def get_all_posts(limit: int) -> PostResponse:
    if limit:
        return list(text_posts.items())[:limit]
    return text_posts


@app.get("/posts/{id}")
def get_post(id: int) -> PostResponse:
    if id not in text_posts:
        raise HTTPException(status_code=404, details="post not found")
    return text_posts.get(id)