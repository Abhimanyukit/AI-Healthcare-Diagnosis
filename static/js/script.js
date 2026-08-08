const assessmentForm =
    document.getElementById("assessmentForm");

const resultBox =
    document.getElementById("result");

const resultText =
    document.getElementById("resultText");


assessmentForm.addEventListener("submit", async function (event) {

    event.preventDefault();


    const name =
        document.getElementById("name").value.trim();

    const ageValue =
        document.getElementById("age").value;

    const gender =
        document.getElementById("gender").value;

    const symptoms =
        document.getElementById("symptoms").value.trim();


    // Basic validation

    if (!symptoms) {

        alert("Please enter your symptoms.");

        return;
    }


    const age =
        ageValue ? Number(ageValue) : null;


    const requestData = {

        name: name || "User",

        age: age,

        gender: gender || null,

        symptoms: symptoms

    };


    try {

        resultText.innerHTML =
            "Analyzing your symptoms...";

        resultBox.classList.remove("hidden");


        const response = await fetch("/assess", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(requestData)

        });


        const data = await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail || "Something went wrong."
            );

        }


        resultText.innerHTML = `

            <strong>Patient:</strong>
            ${data.patient.name}

            <br><br>

            <strong>Symptoms received:</strong>
            ${data.patient.symptoms}

            <br><br>

            <strong>Status:</strong>
            ${data.assessment.status}

            <br><br>

            ${data.assessment.message}

        `;


    } catch (error) {

        resultBox.classList.remove("hidden");

        resultText.innerHTML = `

            <strong>Error:</strong>
            ${error.message}

        `;

        console.error(error);

    }

});

// ==========================================
// AI HEALTHCARE CHATBOT
// ==========================================

const chatInput = document.getElementById("chatInput");
const sendChat = document.getElementById("sendChat");
const chatMessages = document.getElementById("chatMessages");


function addChatMessage(message, sender) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add(
        sender === "user"
            ? "user-message"
            : "bot-message"
    );


    messageDiv.textContent = message;

    chatMessages.appendChild(messageDiv);

    chatMessages.scrollTop =
        chatMessages.scrollHeight;
}


async function sendChatMessage() {

    const message =
        chatInput.value.trim();


    // Don't send empty messages
    if (!message) {
        return;
    }


    // Show user's message
    addChatMessage(
        message,
        "user"
    );


    // Clear input
    chatInput.value = "";


    // Disable button while AI is responding
    sendChat.disabled = true;
    sendChat.textContent = "Thinking...";


    // Show temporary message
    const loadingMessage =
        document.createElement("div");

    loadingMessage.classList.add(
        "bot-message"
    );

    loadingMessage.textContent =
        "Thinking...";

    chatMessages.appendChild(
        loadingMessage
    );


    try {

        const response =
            await fetch("/chat", {

                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({
                    message: message
                })

            });


        const data =
            await response.json();


        // Remove "Thinking..."
        loadingMessage.remove();


        if (data.success) {

            addChatMessage(
                data.message,
                "bot"
            );

        } else {

            addChatMessage(
                "Sorry, I could not process your question.",
                "bot"
            );

            console.error(
                data.error
            );
        }


    } catch (error) {

        loadingMessage.remove();


        addChatMessage(
            "Unable to connect to the AI assistant.",
            "bot"
        );


        console.error(
            "Chatbot error:",
            error
        );

    }


    // Enable button again
    sendChat.disabled = false;
    sendChat.textContent = "Send";
}


// Send button
sendChat.addEventListener(
    "click",
    sendChatMessage
);


// Press Enter to send
chatInput.addEventListener(
    "keydown",
    function(event) {

        if (event.key === "Enter") {

            event.preventDefault();

            sendChatMessage();

        }

    }
);