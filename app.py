from flask import Flask, request, jsonify, render_template
from textblob import TextBlob

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    # Sentiment analysis
    analysis = TextBlob(user_message)

    if "suicide" in user_message.lower() or "kill myself" in user_message.lower():
        response = "Please contact a professional immediately. India Mental Health Helpline: 1800-599-0019"
    elif analysis.sentiment.polarity < 0:
        response = "I'm sorry you're feeling this way. I'm here to listen."
    elif analysis.sentiment.polarity > 0:
        response = "That's good to hear! Keep taking care of yourself."
    else:
        response = "Tell me more about how you're feeling."

    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
    if __name__ == "__main__":
        app.run(debug=True)