from flask import Flask, render_template, request, jsonify
from aes_utils import aes_encrypt, aes_decrypt

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/encrypt", methods=["POST"])
def encrypt():
    data = request.json
    text = data.get("text")
    key = data.get("key")
    ciphertext = aes_encrypt(text, key)
    return jsonify({"ciphertext": ciphertext})

@app.route("/decrypt", methods=["POST"])
def decrypt():
    data = request.json
    text = data.get("text")
    key = data.get("key")
    plaintext = aes_decrypt(text, key)
    return jsonify({"plaintext": plaintext})

if __name__ == "__main__":
    app.run(debug=True)
