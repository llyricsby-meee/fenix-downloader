import random
from flask import Flask, redirect, request

app = Flask(__name__)

# ये रही तुम्हारी वेबसाइट्स की लिस्ट
DOWNLOAD_SITES = [
    "https://loader.to/api/button/?url=https://www.youtube.com/watch?v=",
    "https://ytsave.com/download?url=https://www.youtube.com/watch?v="
]

@app.route('/download')
def download():
    # यूजर से गाना या लिंक का नाम लो
    query = request.args.get('url')
    if not query:
        return "Baby, link toh do! ❤️", 400

    # रैंडमली एक साइट चुनो ताकि सर्वर पर लोड न पड़े
    site = random.choice(DOWNLOAD_SITES)
    
    # यह तरीका ब्राउज़र को सीधे उस साइट पर भेजेगा
    # हमने यहाँ refresh meta tag का इस्तेमाल किया है जो सबसे बेस्ट काम करता है
    return f'<meta http-equiv="refresh" content="0; url={site}{query}">'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
