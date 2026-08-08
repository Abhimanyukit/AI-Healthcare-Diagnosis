from fastapi import FastAPI

app = FastAPI(title="AI Healthcare Diagnosis Assistant")


@app.get("/")
def home():
    return {
        "message": "AI Healthcare Diagnosis Assistant is running!"
    }