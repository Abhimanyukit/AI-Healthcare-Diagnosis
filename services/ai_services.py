from ollama import chat


MODEL_NAME = "llama3.2:3b"
conversation_history = []

SYSTEM_PROMPT = """
You are an educational healthcare information assistant.

Your job is to provide general health information based
on symptoms provided by a user.

Important rules:

1. Do not provide a confirmed medical diagnosis.
2. Do not prescribe medicines or dosages.
3. Explain that the response is not a substitute for
   professional medical advice.
4. Mention possible conditions only as possibilities.
5. Explain symptoms in simple language.
6. Mention warning signs that may require urgent medical care.
7. Suggest when the user should consult a qualified doctor.
8. Do not invent medical history or test results.
9. Keep the response clear and suitable for a college project.
"""


def analyze_symptoms(
    name: str,
    age: int | None,
    gender: str | None,
    symptoms: str
):

    user_prompt = f"""
Patient information:

Name: {name}
Age: {age if age is not None else "Not provided"}
Gender: {gender if gender else "Not provided"}

Reported symptoms:
{symptoms}

Please provide your response using these sections:

1. Symptom Summary
2. Possible Causes or Conditions
3. General Self-Care Information
4. Warning Signs
5. When to Consult a Doctor

Do not provide a confirmed diagnosis.
Do not prescribe medication.
"""

    response = chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    return response["message"]["content"]

def chat_with_memory(messages: list):

    ollama_messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    ollama_messages.extend(messages)

    response = chat(
        model=MODEL_NAME,
        messages=ollama_messages
    )

    return response["message"]["content"]