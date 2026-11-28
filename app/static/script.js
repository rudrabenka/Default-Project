// This small script calls the backend API when the button is clicked.
// It shows that the frontend (browser) can talk to the backend (FastAPI).

const refreshButton = document.getElementById("refresh-btn");
const messageBox = document.getElementById("message-box");
const statusText = document.getElementById("status");

async function refreshMessage() {
    refreshButton.disabled = true;
    statusText.textContent = "Loading...";

    try {
        const response = await fetch("/api/message");

        if (!response.ok) {
            throw new Error("Server returned status " + response.status);
        }

        const data = await response.json();
        messageBox.textContent = data.message;
        statusText.textContent = "Updated at " + new Date().toLocaleTimeString();
    } catch (error) {
        statusText.textContent = "Could not load message: " + error.message;
    } finally {
        refreshButton.disabled = false;
    }
}

refreshButton.addEventListener("click", refreshMessage);
