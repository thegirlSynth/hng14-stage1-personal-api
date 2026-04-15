from fastapi import FastAPI
from fastapi.responses import JSONResponse



app = FastAPI()


@app.get("/")
def get_api():
    return JSONResponse (
        status_code=200,
        content={
            "message": "API is running"
            })

@app.get("/health")
def get_health():
    return JSONResponse (
        status_code=200,
        content={
            "message": "healthy"
            })

@app.get("/me")
def get_me():
    return JSONResponse (
        status_code=200, 
        content={
        "name": "Cynthia Uche",
        "email": "cynthianuchepro@gmail.com",
        "github": "https://github.com/thegirlSynth"
        })
