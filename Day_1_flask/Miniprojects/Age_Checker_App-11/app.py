from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h3>Welcome to the Age Checker App!</h3>
    <p>Use the URL format: /age/&lt;name&gt;/&lt;year&gt;</p>
    <p>Example: <code>/age/Alex/2000</code></p>
    """

@app.route('/age/<name>/<int:year>')
def age_checker(name, year):
    current_year = datetime.now().year
    if year >= current_year:
        return """
        <html>
            <body style="background-color:#ffdddd; text-align:center; padding-top:50px; font-family:sans-serif;">
                <h2 style="color:red;">Invalid year entered!</h2>
                <p>Please enter a year less than the current year.</p>
            </body>
        </html>
        """
    age = current_year - year
    return f"""
    <html>
        <body style="background-color:#d0f0c0; text-align:center; padding-top:50px; font-family:sans-serif;">
            <h2 style="color:green;">Hi {name}, you are {age} years old.</h2>
        </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)
