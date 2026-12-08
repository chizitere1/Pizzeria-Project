from flask import Flask, request, jsonify
from datetime import datetime, timedelta

app = Flask(__name__)

# Store checkout start times
checkout_sessions = {} 

# Start checkout
@app.route('/start_checkout', methods=['POST'])     
def start_checkout():

    username = request.json.get('username')

    checkout_sessions[username] = datetime.now()

    return jsonify({"message": "Checkout started!"})

# Check if 15 minutes have passed
@app.route('/check_timeout', methods=['GET'])
def check_timeout():

    username = request.args.get('username')

    start_time = checkout_sessions.get(username)

    if start_time:
        if datetime.now() - start_time >= timedelta(minutes=15):

            return jsonify({
                "popup": "Are you still purchasing?",
                "options": ["Yes", "No"]
            })

    return jsonify({"message": "Checkout is still active."})

# Continue checkout
@app.route('/continue_checkout', methods=['POST'])
def continue_checkout():

    username = request.json.get('username')

    checkout_sessions[username] = datetime.now()

    return jsonify({"message": "Checkout timer restarted!"})

# Cancel checkout
@app.route('/cancel_checkout', methods=['POST'])
def cancel_checkout():

    username = request.json.get('username')

    checkout_sessions.pop(username, None)

    return jsonify({"message": "Checkout cancelled."})


if __name__ == '__main__':


