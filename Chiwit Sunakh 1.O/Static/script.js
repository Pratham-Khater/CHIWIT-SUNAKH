const input = document.getElementById("user-input");
const button = document.getElementById("send-btn");
const chatBox = document.getElementById("chat-box");


async function sendMessage() {

    const message = input.value.trim();

    if (message === "")
        return;


    chatBox.innerHTML += `

    <div class="message user">

        <div class="bubble">
            ${message}
        </div>

        <div class="avatar">
            👤
        </div>

    </div>

    `;


    input.value = "";

    chatBox.scrollTop = chatBox.scrollHeight;


    const botMessage = document.createElement("div");

    botMessage.className = "message bot";


    botMessage.innerHTML = `

        <div class="avatar mini-logo">

            <div class="eye left"></div>
            <div class="eye right"></div>
            <div class="mouth"></div>

        </div>


        <div class="bubble typing">

            CHIWIT is thinking<span>.</span><span>.</span><span>.</span>

        </div>

    `;


    chatBox.appendChild(botMessage);

    chatBox.scrollTop = chatBox.scrollHeight;


    await new Promise(resolve => setTimeout(resolve, 1200));


    const response = await fetch("/chat", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: message
        })

    });


    const data = await response.json();


    await new Promise(resolve => setTimeout(resolve, 500));


    botMessage.querySelector(".bubble").innerHTML = data.reply;


    chatBox.scrollTop = chatBox.scrollHeight;

}



button.onclick = sendMessage;



input.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});


input.focus();