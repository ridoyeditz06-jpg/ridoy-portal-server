from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

APPS_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbzPP-rlRWyfB7UvTrJYNSTuq_1Rc2jrA_Sp09wIEaZObRAiBSRzmzW2NcmbmQD6Uqpl/exec"

@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "RIDOY MODS Server is Live!"})

@app.route('/api', methods=['POST'])
def proxy_api():
    try:
        data = request.get_json()
        response = requests.post(
            APPS_SCRIPT_URL, 
            json=data,
            headers={"Content-Type": "application/json"}
        )
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"success": False, "message": f"Server error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
