from flask import Flask, render_template, request, jsonify
from chatbot import get_response
from database import log_interaction

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json["message"]
    bot_response = get_response(user_msg)
    log_interaction(user_msg, bot_response)
    return jsonify({"reply": bot_response})

if __name__ == "__main__":
    app.run(debug=True)
