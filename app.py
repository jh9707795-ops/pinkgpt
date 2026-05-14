from flask import Flask, request, jsonify, render_template_string
from groq import Groq
import os

app = Flask(__name__)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

HTML = """<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PinkGPT 💖</title>

<style>
body{margin:0;font-family:Arial;background:#120018;color:white;display:flex;justify-content:center;height:100vh}
.container{width:100%;max-width:600px;display:flex;flex-direction:column}
.chat{flex:1;overflow-y:auto;padding:10px}
.msg{margin:10px;padding:10px;border-radius:10px;white-space:pre-wrap}
.user{background:#ff69b4;margin-left:auto}
.bot{background:#222}
.input{display:flex;padding:10px}
input{flex:1;padding:10px;border:none}
button{padding:10px;background:#ff69b4;color:white;border:none;cursor:pointer}
</style>
</head>

<body>

<div class="container">
<div id="chat" class="chat"></div>

<div class="input">
<input id="msg" placeholder="Type..." onkeydown="if(event.key==='Enter'){sendMsg()}">
<button onclick="sendMsg()">Send</button>
</div>
</div>

<script>
function addMsg(text,cls){
    const div=document.createElement("div");
    div.className="msg "+cls;
    div.innerHTML=text.split("\\n").join("<br>");
    document.getElementById("chat").appendChild(div);
}

async function sendMsg(){
    const input=document.getElementById("msg");
    const text=input.value.trim();
    if(!text) return;

    addMsg(text,"user");
    input.value="";

    try{
        const res=await fetch("/chat",{
            method:"POST",
            headers:{"Content-Type":"application/json"},
            body:JSON.stringify({message:text})
        });

        const data=await res.json();
        addMsg(data.reply,"bot");

    }catch(e){
        addMsg("Error","bot");
    }
}
</script>

</body>
</html>"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    user_msg = data.get("message","")

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role":"system","content":"You are PinkGPT assistant."},
            {"role":"user","content":user_msg}
        ]
    )

    return jsonify({"reply": response.choices[0].message.content})

if __name__ == "__main__":
    if __name__ == "__main__":
    app.run()
