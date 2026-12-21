from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

API_KEY = "AQ.Ab8RN6KH74dbAlr9HrpCbJKyYOB_76RaQuDAbFkbJGP9g2oSBg"
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

PAGE = """
<!DOCTYPE html>
<html>
<head>
  <title>AI Chatbot</title>
  <style>
    body { font-family: Arial; max-width: 450px; margin: 40px auto; }
    #chat { border: 1px solid #aaa; height: 320px; overflow-y: auto; padding: 10px; }
    .user { color: blue; }
    .bot { color: green; }
    input { width: 75%; padding: 8px; }
    button { padding: 8px; }
  </style>
</head>
<body>
  <h2>AI Chatbot</h2>
  <div id="chat"></div>
  <input id="msg" placeholder="Type here...">
  <button onclick="send()">Send</button>

  <script>
    function show(who, text, css) {
      let p = document.createElement("p");
      p.className = css;
      p.textContent = who + ": " + text;
      let chat = document.getElementById("chat");
      chat.appendChild(p);
      chat.scrollTop = chat.scrollHeight;
    }

    async function send() {
      let box = document.getElementById("msg");
      let text = box.value;
      if (text == "") return;

      show("You", text, "user");
      box.value = "";

      let res = await fetch("/reply", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: text})
      });
      let data = await res.json();
      show("Bot", data.reply, "bot");
    }

    document.getElementById("msg").addEventListener("keypress", function(e) {
      if (e.key == "Enter") send();
    });
  </script>
</body>
</html>
"""

@app.route("/")
def home():
    return PAGE

@app.route("/reply", methods=["POST"])
def reply():
    user_msg = request.get_json()["message"]
    try:
        res = requests.post(
            URL,
            headers={"x-goog-api-key": API_KEY, "Content-Type": "application/json"},
            json={"contents": [{"parts": [{"text": user_msg}]}]},
            timeout=30,
        )
        data = res.json()
        answer = data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        answer = "Error: " + str(res.text if "res" in locals() else "could not connect")
    return jsonify({"reply": answer})

app.run(debug=True)