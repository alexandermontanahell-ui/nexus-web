from flask import Flask, render_template, jsonify
import platform
import socket
import secrets
import string
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/system")
def system():
    return jsonify({
        "platform": platform.system(),
        "python": platform.python_version(),
        "machine": platform.machine(),
        "hostname": socket.gethostname()
    })

@app.route("/api/password")
def password():
    chars = string.ascii_letters + string.digits + "!@#$%&*"
    result = "".join(secrets.choice(chars) for _ in range(16))
    return jsonify({"password": result})

@app.route("/api/ip")
def ip():
    try:
        result = requests.get("https://api.ipify.org", timeout=10)
        return jsonify({"ip": result.text})
    except Exception:
        return jsonify({"error": "IP unavailable"}), 500

@app.route("/api/dns/<domain>")
def dns(domain):
    try:
        address = socket.gethostbyname(domain)
        return jsonify({"domain": domain, "ip": address})
    except Exception:
        return jsonify({"error": "Domain not found"}), 404

@app.route("/api/health")
def health():
    return jsonify({"status": "online"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
