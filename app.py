from flask import Flask, render_template, request
import re
from urllib.parse import urlparse

app = Flask(__name__)

def predict_website(url):
    suspicious_words = [
        'login', 'verify', 'update',
        'banking', 'password', 'secure',
        'account', 'free', 'confirm'
    ]

    score = 0

    if '@' in url:
        score += 2
    if len(url) > 75:
        score += 1
    if '-' in url:
        score += 1
    if any(word in url.lower() for word in suspicious_words):
        score += 1

    if score >= 2:
        return "Phishing"
    else:
        return "Legitimate"

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None

    if request.method == 'POST':
        url = request.form.get('url', '').strip()

        if url:
            result = predict_website(url)

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)