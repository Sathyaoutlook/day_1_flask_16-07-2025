from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h2>Welcome to the Day/Night Greeter!</h2><p>Use /greet/&lt;hour&gt; to get a greeting.</p>'

@app.route('/greet/<int:hour>')
def greet_by_hour(hour):
    if 0 <= hour < 12:
        greeting = "Good Morning"
    elif 12 <= hour < 18:
        greeting = "Good Afternoon"
    elif 18 <= hour <= 23:
        greeting = "Good Night"
    else:
        return "<h3>Invalid hour. Please enter a value between 0 and 23.</h3>"

    return f"<h2>{greeting}!</h2><p>Hour entered: {hour}</p>"

@app.route('/greet/info')
def greet_info():
    return """
    <h2>Greet Info</h2>
    <p>Use /greet/&lt;hour&gt; to get a greeting based on the time of day.</p>
    <ul>
        <li>0 - 11 : Good Morning</li>
        <li>12 - 17 : Good Afternoon</li>
        <li>18 - 23 : Good Night</li>
    </ul>
    """

if __name__ == '__main__':
    app.run(debug=True)
