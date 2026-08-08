from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from config import APP_NAME
from schemas.assessment import AssessmentRequest
from services.ai_services import analyze_symptoms
from ollama import chat
from schemas.assessment import AssessmentRequest, ChatRequest

CHAT_MODEL = "llama3.2:3b"

app = FastAPI(
    title=APP_NAME,
    description="Educational AI-powered healthcare information assistant",
    version="1.0.0"
)


# Serve static files
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


# Templates
templates = Jinja2Templates(directory="templates")


# Home page
@app.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# Health check
@app.get("/health")
async def health_check():

    return {
        "status": "healthy"
    }


# Symptom assessment
@app.post("/assess")
async def assess_symptoms(data: AssessmentRequest):

    try:

        ai_response = analyze_symptoms(
            name=data.name,
            age=data.age,
            gender=data.gender,
            symptoms=data.symptoms
        )

        return {
            "success": True,
            "patient": {
                "name": data.name,
                "age": data.age,
                "gender": data.gender,
                "symptoms": data.symptoms
            },
            "assessment": {
                "status": "completed",
                "message": ai_response
            }
        }

    except Exception as error:

        return {
            "success": False,
            "assessment": {
                "status": "error",
                "message": "Unable to contact the local AI model."
            },
            "error": str(error)
        }





@app.post("/chat")
async def chat_with_ai(data: ChatRequest):

    try:
        response = chat(
            model=CHAT_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": """
You are an educational healthcare assistant.

Provide general health information in simple language.

Rules:
- Do not provide a confirmed medical diagnosis.
- Do not prescribe medicines or dosages.
- Do not pretend to be a doctor.
- Explain when professional medical care may be needed.
- Mention emergency warning signs when appropriate.
- Do not invent medical information.
- Keep answers clear and concise.
"""
                },
                {
                    "role": "user",
                    "content": data.message
                }
            ]
        )

        return {
            "success": True,
            "message": response["message"]["content"]
        }

    except Exception as error:

        return {
            "success": False,
            "message": "Unable to connect to the AI assistant.",
            "error": str(error)
        }