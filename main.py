from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "FastAPI работает на Vercel"}

@app.get("/hello")
def hello():
    return {"hello": "world"}
