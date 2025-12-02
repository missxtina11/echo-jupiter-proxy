from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

TARGETS = [
    "https://quote-api.jup.ag/v6/quote",
    "https://api.jup.ag/ultra/v1/order",
    "https://api.jup.ag/legacy/order",
]

@app.route("/api/v1/quote", methods=["GET"])
def proxy_quote():
    params = request.args
    headers = {
        "Accept": "application/json, text/plain, */*",
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Chrome/120.0",
        "Origin": "https://jup.ag",
        "Referer": "https://jup.ag",
    }

    for target in TARGETS:
        try:
            r = requests.get(target, params=params, headers=headers, timeout=10)
            if r.status_code == 200:
                return jsonify(r.json())
        except Exception as e:
            print(f"[Proxy] ⚠️ {target}: {e}")

    return jsonify({"error": "all Jupiter endpoints failed"}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
