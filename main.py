from fastapi import FastAPI
from routes import items
from routes import users

app = FastAPI(
    title="FastAPI Example App",
    description="An example FastAPI project with proper structure",
    version="1.0.0"
)

app.include_router(items.router)
app.include_router(users.router)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI on Mac!"}
