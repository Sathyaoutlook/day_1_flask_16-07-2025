from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def status():
    hour = datetime.now().hour
    return "<h1>We are open!</h1>" if 9 <= hour <= 18 else "<h1>Closed</h1>"

@app.route('/contact')
def contact():
    return """
    <p><b>Email:</b> support@mybusiness.com</p>
    <p><b>Phone:</b> +91-9000012345</p>
    <hr>
    <p><b>Support Hours:</b> 9 AM – 6 PM</p>
    """

if __name__ == '__main__':
    app.run(debug=True)
