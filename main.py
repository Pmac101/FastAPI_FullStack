from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


posts: list[dict] = [
    {
        "id": 1,
        "author": "John Smith",
        "title": "FastAPI is awesome!",
        "content": "I love using FastAPI for building APIs.",
        "date_posted": "July 20,2025",
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Learning FastAPI",
        "content": "FastAPI is a powerful tool for building modern APIs.",
        "date_posted": "August 1,2025",
    },
]

# Adding 'include_in_schema=False' to the route excludes it from showing in the Swagger docs, which is useful for routes that are meant to serve HTML or are not part of the API documentation.
@app.get("/", response_class=HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class=HTMLResponse)
def home():
    return f"<h1>{posts[0]['title']}</h1>"

@app.get("/api/posts")
def get_posts():
    return posts