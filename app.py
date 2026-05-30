from flask import Flask, render_template, request, jsonify
from google import genai

app = Flask(__name__)

client = genai.Client(
    api_key="your_api_key_here"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_message = request.json["message"]

        print("User Message:", user_message)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_message
        )

        print("Gemini Response:", response.text)

        return jsonify({
            "response": response.text
        })

    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({
            "response": str(e)
        }), 500

if __name__ == "__main__":
    app.run(debug=True)