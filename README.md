Updated Project Plan
AI-Powered Healthcare Diagnosis Assistant
1. Project Objective

Build a web-based healthcare assistant that uses a free/pretrained Generative AI model to provide preliminary symptom-related information through a conversational interface.

The application will allow users to:

Enter their symptoms.
Provide basic information such as age and gender if needed.
Receive an AI-generated preliminary assessment.
Get general information about possible conditions.
Ask follow-up healthcare questions through a chatbot.
Save and view previous assessments.
Access important healthcare safety/disclaimer information.

Important: The application will be an educational prototype and should not claim to provide a confirmed medical diagnosis or replace a qualified healthcare professional.

2. Technology Stack
Component	Technology
Frontend	HTML5
Styling	CSS3
Client-side logic	JavaScript
Backend	FastAPI
Server	Uvicorn
Generative AI	Free/pretrained AI model/API
Database	MySQL
Configuration	Python-dotenv
API communication	REST + JSON
Model training	None
ML training dataset	Not required
3. Main Architecture
                    USER
                      │
                      ▼
          ┌─────────────────────┐
          │ HTML/CSS/JavaScript │
          └──────────┬──────────┘
                     │
                     ▼
              ┌─────────────┐
              │   FastAPI   │
              │   Backend   │
              └──────┬──────┘
                     │
          ┌──────────┴──────────┐
          │                     │
          ▼                     ▼
   Generative AI            MySQL
      Service              Database
          │                     │
          ▼                     ▼
   AI Assessment          Assessment History
          │                     │
          └──────────┬──────────┘
                     ▼
                   USER
4. Core Modules
Module 1 — Home Page

The home page will introduce the project.

It will contain:

Project name
Short description
"Start Assessment" button
"AI Chatbot" button
Disclaimer
Navigation menu

Example:

┌─────────────────────────────────────────┐
│       AI HEALTHCARE ASSISTANT           │
│                                         │
│  Your AI-powered health information     │
│  assistant                              │
│                                         │
│       [ Start Assessment ]              │
│       [ Ask AI Assistant ]              │
│                                         │
│  ⚠ For educational purposes only.       │
└─────────────────────────────────────────┘
5. Module 2 — Symptom Assessment

The user will enter symptoms.

For example:

Name: Arpita
Age: 21
Gender: Female

Symptoms:
☑ Fever
☑ Headache
☑ Cough
☑ Fatigue
☐ Vomiting
☐ Nausea

The information will be sent to FastAPI.

User
 ↓
Symptom Form
 ↓
JavaScript
 ↓
POST /assess
 ↓
FastAPI
6. Module 3 — Generative AI Service

This is the main AI component.

We will not train an AI model.

Instead:

User symptoms
      ↓
FastAPI
      ↓
AI Service
      ↓
Free/pretrained AI model
      ↓
AI response
      ↓
FastAPI
      ↓
Website

The AI can generate:

Possible explanations
General information
Common associated symptoms
General precautionary information
Questions the user may want to discuss with a doctor
Example

User enters:

Fever, cough and headache

The AI could respond with:

These symptoms can occur with several conditions, including common respiratory infections. The symptoms alone are not sufficient to establish a diagnosis. Consider consulting a healthcare professional, especially if symptoms are severe or persistent.

7. Module 4 — AI Chatbot

The chatbot will allow users to ask general questions.

Example:

User:
What are common symptoms of dehydration?

AI:
Common signs can include thirst, dry mouth,
dark urine, tiredness and dizziness...

The chatbot will communicate through:

POST /chat
Chat flow
User
 ↓
Chatbot UI
 ↓
chatbot.js
 ↓
FastAPI /chat
 ↓
AI Service
 ↓
Generative AI
 ↓
Response
 ↓
Chatbot UI
8. Module 5 — MySQL Database

The database will store assessment history.

Database:

healthcare_db
users
id
name
age
gender
created_at
assessment_history
id
user_id
symptoms
ai_response
created_at

We should avoid storing unnecessary sensitive information.

9. Module 6 — History

The user will be able to see previous assessments.

Example:

Assessment History

------------------------------------------------
Date          Symptoms
------------------------------------------------
08-Aug-2026   Fever, Cough, Headache
07-Aug-2026   Fatigue, Headache
------------------------------------------------

Clicking an assessment can display its AI response.

10. Module 7 — Safety & Disclaimer

This is especially important because the project is healthcare-related.

Every assessment page should include something like:

Important: This application provides general health information and an AI-generated preliminary assessment for educational purposes. It does not provide a definitive medical diagnosis and should not replace advice from a qualified healthcare professional.

We will also handle potentially urgent situations carefully and encourage appropriate professional/emergency care rather than trying to make a definitive determination.

11. Updated Folder Structure
AI-Healthcare-Diagnosis-Assistant/
│
├── main.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── templates/
│   ├── index.html
│   ├── assessment.html
│   ├── result.html
│   ├── chatbot.html
│   ├── history.html
│   └── about.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   ├── script.js
│   │   ├── assessment.js
│   │   ├── chatbot.js
│   │   └── history.js
│   │
│   └── images/
│       └── logo.png
│
├── services/
│   ├── ai_service.py
│   └── database_service.py
│
├── utils/
│   ├── validation.py
│   └── prompts.py
│
└── database/
    └── database.sql
12. FastAPI API Plan
Endpoint	Method	Purpose
/	GET	Home page
/assessment	GET	Assessment page
/assess	POST	Send symptoms to AI
/chat	POST	Chat with AI
/history	GET	Get previous assessments
/history	POST	Save assessment
/about	GET	About/disclaimer

FastAPI will also provide interactive API documentation through:

/docs
13. Development Roadmap

We will develop the project in these phases.

Phase 1 — Environment Setup

Install:

Python
VS Code
MySQL

Create:

Virtual Environment
Phase 2 — FastAPI Setup

Create:

main.py
requirements.txt

Run the first FastAPI application.

Test:

/docs
Phase 3 — Frontend

Create:

index.html
assessment.html
result.html
chatbot.html
history.html
about.html

Then add:

style.css
Phase 4 — Symptom Assessment

Create the form:

Name
Age
Gender
Symptoms
Additional information

Then JavaScript sends the data to:

POST /assess
Phase 5 — Generative AI Integration

Create:

services/ai_service.py

The service will communicate with the selected free/pretrained AI model.

We'll use environment variables for API credentials when the provider requires an API key.

.env

will contain the secret instead of putting it inside the source code.

Phase 6 — AI Prompt Design

Create:

utils/prompts.py

We'll design prompts that instruct the AI to:

Provide general health information.
Avoid claiming certainty.
Avoid pretending to be a doctor.
Mention when professional consultation is appropriate.
Give clear, understandable responses.
Avoid unsafe medical instructions.
Phase 7 — AI Chatbot

Create:

chatbot.html
chatbot.js

Connect them to:

POST /chat

Then test conversations.

Phase 8 — MySQL Integration

Create:

database/database.sql
services/database_service.py

Connect:

FastAPI → MySQL

Test saving and retrieving assessment history.

Phase 9 — History Page

Create:

history.html
history.js

Display:

Date
Symptoms
AI assessment
Phase 10 — Validation & Error Handling

Handle:

Empty symptoms
Invalid age
Very long input
AI API failure
Database failure
Internet/API unavailable
Invalid requests
Phase 11 — UI Improvement

Add:

Responsive design
Healthcare-themed interface
Cards
Navigation
Loading indicators
Error messages
Chat bubbles
Mobile compatibility
Phase 12 — Testing

We'll test the complete system.

Frontend
   ↓
FastAPI
   ↓
AI
   ↓
Database

We'll also test failure cases.

Phase 13 — Documentation

Prepare:

Project report
System architecture
Database diagram
API documentation
Screenshots
Testing results
Limitations
Future scope
Phase 14 — College Presentation

Prepare PPT sections:

Introduction
Problem Statement
Objectives
Existing System
Proposed System
Technologies Used
System Architecture
Modules
AI Integration
Database
Screenshots
Testing
Advantages
Limitations
Future Scope
Conclusion
14. What We Are NOT Using

To keep the project zero-training, we have removed:

❌ train_model.py
❌ Random Forest
❌ Scikit-learn
❌ ML training
❌ Training dataset
❌ diagnosis_model.pkl
❌ label_encoder.pkl

The Generative AI is already pretrained.

Pretrained AI
      ↓
API
      ↓
Our FastAPI application
15. Final Project Workflow
                   USER
                     │
                     ▼
              HOME PAGE
                     │
                     ▼
            SYMPTOM ASSESSMENT
                     │
                     ▼
              FASTAPI /assess
                     │
                     ▼
               AI SERVICE
                     │
                     ▼
          PRETRAINED AI MODEL
                     │
                     ▼
             AI ASSESSMENT
                     │
             ┌───────┴───────┐
             ▼               ▼
          Display          MySQL
           Result           History
             │               │
             └───────┬───────┘
                     ▼
                 CHATBOT
                     │
                     ▼
             AI INFORMATION
16. Final Project Features
Essential Features

✅ FastAPI backend
✅ HTML/CSS/JavaScript frontend
✅ Symptom assessment
✅ Pretrained Generative AI
✅ AI chatbot
✅ MySQL database
✅ Assessment history
✅ Input validation
✅ Error handling
✅ Healthcare disclaimer

Advanced Features We Can Add Later

⭐ Voice input
⭐ Text-to-speech
⭐ Multiple-language support
⭐ PDF assessment report
⭐ Doctor/hospital information section
⭐ Dark mode
⭐ Admin dashboard
⭐ Analytics dashboard

We should first build the essential version, get it working, and then add advanced features if time permits.

🎓 Final Project Description

For your report, we can describe it as:

AI-Powered Healthcare Diagnosis Assistant is a web-based educational healthcare assistance system that uses FastAPI as its backend and a pretrained Generative AI model to provide preliminary symptom-related information and conversational health assistance. The system allows users to enter symptoms, receive AI-generated health information, ask follow-up questions through a chatbot, and maintain assessment history using MySQL. The system does not train its own AI model and is not intended to provide a definitive medical diagnosis.

This is now our updated master plan. The next step should be Phase 1: setting up Python, VS Code, MySQL, the project folder, virtual environment, and FastAPI.


# Step 4 — Create a virtual environment

## Run:
 ```
python -m venv venv
```
## Then activate it on Windows:
```
venv\Scripts\activate
```
## If successful, your terminal should start with something similar to:
```
(venv) PS C:\...\AI-Healthcare-Diagnosis-Assistant>
```
# Step 5 — Install the initial packages

## Run:
```
pip install fastapi uvicorn jinja2 python-multipart python-dotenv mysql-connector-python
```
# Step 7 — Save installed packages

## Run:
```
pip freeze > requirements.txt
```
## Then start the server:
```
uvicorn main:app --reload
```
## You should see something similar to:
```
Uvicorn running on http://127.0.0.1:8000
```
## Open:
```
http://127.0.0.1:8000
```
## Our development sequence will be:
```
Step 1  → Environment + FastAPI       ← WE ARE HERE
Step 2  → Project configuration
Step 3  → Frontend
Step 4  → Symptom assessment
Step 5  → Free AI integration
Step 6  → AI chatbot
Step 7  → MySQL
Step 8  → Assessment history
Step 9  → Validation + safety
Step 10 → UI improvement
Step 11 → Testing
Step 12 → Report + PPT + Viva
```
# 1. Download the model

## Run:
```
ollama pull llama3.2:3b
```
## Wait until the download finishes.

## Then check:
```
ollama list
```
## You should see llama3.2:3b.
# 2. Test the model

## Run:
```
ollama run llama3.2:3b
```
## Then type:
```
Explain fever in simple language.
```
## You should receive an AI-generated response.

## To exit:
```
/bye
```
# 3. Install the Python package

## With (venv) active:
```
pip install ollama
```
## Then verify:
```
pip show ollama
```