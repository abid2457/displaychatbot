from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__, template_folder="templates")

API_KEY = "AIzaSyAiaiXRhxO5ANKKhkxGrZgrzZKLUmM-TuE"  # Replace with your Gemini API key
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel(model_name="models/gemini-1.5-flash")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_input = request.json.get("message")
    response = model.generate_content(user_input)
    return jsonify({"reply": response.text})

if __name__ == "__main__":
    app.run(debug=True)
