
from flask import Flask, render_template, request
app = Flask(__name__)

def detect_scam(text):
    text_lower = text.lower()
    score = 0
    found_words = []

    scam_keywords = [
        "otp", "win", "won", "lottery", "prize", "bank", "kyc",
        "click", "link", "verify", "account", "reward",
        "offer", "free", "gift"
    ]

    urgency_words = [
        "urgent", "hurry", "immediately", "now", "limited time",
        "act fast", "call now"
    ]

    # Keyword detection
    for word in scam_keywords:
        if word in text_lower:
            score += 1
            found_words.append(word)

    # OTP detection (strong)
    if "otp" in text_lower:
        score += 3
        found_words.append("otp")

    # Lottery / money scam
    if ("win" in text_lower or "won" in text_lower) and (
        "₹" in text_lower or "lakhs" in text_lower or "rupees" in text_lower
    ):
        score += 3
        found_words.append("lottery scam")

    # Fake reward pattern
    if "congratulations" in text_lower and "won" in text_lower:
        score += 2
        found_words.append("fake reward")

    # Urgency detection
    for word in urgency_words:
        if word in text_lower:
            score += 2
            found_words.append("urgency")

    # Link detection
    if "http" in text_lower or "bit.ly" in text_lower or "tinyurl" in text_lower:
        score += 2
        found_words.append("suspicious link")

    # Money trap
    if "₹" in text_lower or "rupees" in text_lower or "cash" in text_lower:
        score += 1
        found_words.append("money related")

    # Call scam
    if "call" in text_lower:
        score += 1
        found_words.append("unknown call request")

    # Final decision
    if score >= 3:
        return "Scam", found_words
    elif score == 2:
        return "Suspicious", found_words
    else:
        return "Safe", found_words
       

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    message = ""
    reasons = []
    if request.method == "POST":
        message = request.form["message"]
        result, reasons = detect_scam(message)
    return render_template("index.html", result=result, reasons=reasons)

if __name__ == "__main__":
    app.run(debug=True)