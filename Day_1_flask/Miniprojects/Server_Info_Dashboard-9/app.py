from flask import Flask, request
import os
import socket

app = Flask(__name__)

@app.route('/')
def server_info():
    ip_address = socket.gethostbyname(socket.gethostname())
    port = request.environ.get('SERVER_PORT', 'Unknown')
    debug_mode = os.environ.get('FLASK_DEBUG', '0')
    return f"""
    <h2>Server Info Dashboard</h2>
    <ul>
        <li><strong>IP Address:</strong> {ip_address}</li>
        <li><strong>Port:</strong> {port}</li>
        <li><strong>Environment:</strong> Debug = {debug_mode}</li>
    </ul>
    """

@app.route('/status')
def status():
    debug = os.environ.get('FLASK_DEBUG', '0')
    if debug == '1':
        return "Running in Debug Mode"
    else:
        return "Running in Production Mode"

if __name__ == '__main__':
    app.run(debug=True, port=8000)
