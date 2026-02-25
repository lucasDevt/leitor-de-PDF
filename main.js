const wrapper = document.getElementById("chatWrapper");
const chatBox = document.getElementById("chatBox");
const messageInput = document.getElementById("messageInput");
const title = document.getElementById("title");
const inputArea = document.getElementById("inputArea");


let firstMessage = true;


messageInput.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});


function sendMessage() {
    const text = messageInput.value.trim();
    if (!text) return;


    if (firstMessage) {
        wrapper.classList.add("active");
        inputArea.classList.remove("centered");
        inputArea.classList.add("bottom");
        title.style.display = "none";
        firstMessage = false;
    }


    addMessage(text, "user-message");


    setTimeout(() => {
        addMessage("Aqui vai a resposta do seu chat 🤖", "bot-message");
    }, 600);


    messageInput.value = "";
}


function addMessage(text, type) {
    const msg = document.createElement("div");
    msg.classList.add("message", type);
    msg.innerText = text;
    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}