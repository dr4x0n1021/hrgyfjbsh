# Health check server - Render uchun
from flask import Flask, jsonify
import os
from config import WEBHOOK_PORT

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "ok",
        "message": "Dr4x0n Bot ishga tushgan"
    }), 200

@app.route('/ping', methods=['GET'])
def ping():
    """Ping endpoint"""
    return jsonify({"pong": True}), 200

@app.route('/', methods=['GET'])
def index():
    """Index page"""
    return jsonify({
        "bot": "Dr4x0n Bot",
        "status": "running",
        "version": "1.0.0"
    }), 200

if __name__ == "__main__":
    port = int(os.getenv('PORT', WEBHOOK_PORT))
    app.run(host='0.0.0.0', port=port, debug=False)
