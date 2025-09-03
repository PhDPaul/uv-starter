from fastapi import FastAPI

app = FastAPI(title="MyApp")

@app.get("/")
def read_root():
    return {"hello": "world"}
