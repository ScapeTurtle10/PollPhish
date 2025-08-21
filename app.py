from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

# Telegram bot token and chat ID
BOT_TOKEN = "8439121941:AAHzTfzRFLhkmUgTIyq9CGO7hrGBzu7NPzY"
CHAT_ID = "7283864781"  

# Load the HTML file
with open("index.html", "r") as f:
    POLL_HTML = f.read()

@app.route("/")
def index():
    return render_template_string(POLL_HTML)

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    age = request.form.get("age")
    grade = request.form.get("grade")
    vote = request.form.get("vote")

    message = f"📊 New Poll Response:\n\n👤 Name: {name}\n🎂 Age: {age}\n🏫 Grade: {grade}\n🗳 Vote: {vote}"

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=payload)

    return "<h2>Thanks for voting! Your response has been recorded.</h2>"

if __name__ == "__main__":
    app.run(debug=True)
