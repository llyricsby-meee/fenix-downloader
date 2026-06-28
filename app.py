from flask import Flask, request, redirect

app = Flask(__name__)

# ये वो वेबसाइट्स हैं जो गाना डाउनलोड लिंक देती हैं
DOWNLOAD_SITES = [
    "https://loader.to/api/button/?url=",
    "https://en.savefrom.net/dl.php?url=",
    "https://ytmp3.cc/api/button/?url=",
    "https://yt1s.com/api/button/?url="
]

@app.route('/download')
def download():
    url = request.args.get('url')
    if not url:
        return "URL missing!", 400

    # बोट यहाँ पहली साइट ट्राई करेगा, फेल हुई तो अगली पर जाएगा
    for site in DOWNLOAD_SITES:
        try:
            return redirect(site + url)
        except:
            continue

    return "सभी साइट्स बिजी हैं, बाद में ट्राई करो!", 503

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
