import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/process_ai', methods=['POST'])
def process_ai():
    return jsonify({"status": "success", "message": "Kings Media Engine is Online!"})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=os.environ.get("PORT", 10000))
