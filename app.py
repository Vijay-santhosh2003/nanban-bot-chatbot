from flask import Flask, request, jsonify, render_template
import json

app = Flask(__name__)

with open("responses.json") as file:
    data = json.load(file)

def get_response(user_input):
    user_input = user_input.lower()

    for key in data:
        if key in user_input:
            return data[key]

    return "Sorry, I don't understand. Please contact college office."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    message = request.json["message"]
    reply = get_response(message)
    return jsonify({"response": reply})

if __name__ == "__main__":
    app.run(debug=True)
