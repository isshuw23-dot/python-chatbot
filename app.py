from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

def chatbot_response(user_input):

    prompt = f"""
    You are a professional customer support chatbot.

    Keep answers short and friendly.

    User: {user_input}
    """

    try:

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()

        return data["response"]

    except Exception as e:

        return f"Error: {str(e)}"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def get_bot_response():

    user_text = request.form["msg"]

    response = chatbot_response(user_text)

    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True)