from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from config import APP_NAME

from schemas.assessment import (
    AssessmentRequest,
    ChatRequest
)

from services.ai_services import (
    analyze_symptoms,
    chat_with_memory
)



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
templates = Jinja2Templates(
    directory="templates"
)


# Chatbot conversation memory
conversation_history = []


# ==========================================
# HOME PAGE
# ==========================================

@app.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
async def health_check():

    return {
        "status": "healthy"
    }


# ==========================================
# SYMPTOM ASSESSMENT
# ==========================================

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


# ==========================================
# CHATBOT
# ==========================================

@app.post("/chat")
async def chat_with_ai(data: ChatRequest):

    try:

        # Add user's message
        conversation_history.append({
            "role": "user",
            "content": data.message
        })

        # Send complete conversation to Ollama
        ai_response = chat_with_memory(
            conversation_history
        )

        # Add AI response to conversation
        conversation_history.append({
            "role": "assistant",
            "content": ai_response
        })

        return {
            "success": True,
            "message": ai_response
        }

    except Exception as error:

        return {
            "success": False,
            "message": "Unable to connect to the AI assistant.",
            "error": str(error)
        }

# ==========================================
# RESET CHAT
# ==========================================

@app.post("/chat/reset")
async def reset_chat():

    conversation_history.clear()

    return {
        "success": True,
        "message": "Conversation cleared."
    }