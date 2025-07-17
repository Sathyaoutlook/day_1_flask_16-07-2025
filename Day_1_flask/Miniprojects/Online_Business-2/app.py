from flask import Flask
from datetime import datetime

app = Flask(__name__)


@app.route('/')
def home():
    now = datetime.now()
    current_hour = now.hour
    if 9 <= current_hour < 18:
        status = "<b>We are open!</b>"
    else:
        status = "<b>Sorry, we are closed.</b>"

    return f"""
    <h1>Welcome to Our Business</h1>
    <p>{status}</p>
    <hr>
    <p>Current server time: {now.strftime('%H:%M:%S')}</p>
    """


@app.route('/contact')
def contact():
    return """
    <h2>Contact Us</h2>
    <p>Email: <b>support@business.com</b></p>
    <p>Phone: <b>+91-9876543210</b></p>
    <hr>
    <p><i>We typically respond within 24 hours.</i></p>
    """


if __name__ == '__main__':
    app.run(debug=True)
