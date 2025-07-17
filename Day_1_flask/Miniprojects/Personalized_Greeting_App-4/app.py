from flask import Flask

app = Flask(__name__)


@app.route('/hello/<name>')
def hello(name):
    return f"""
    <h2>Hello, {name.title()}!</h2>
    <p>Welcome to the Personalized Greeting App.</p>
    <hr>
    """


@app.route('/greet/<name>/<int:time>')
def greet(name, time):
    if 5 <= time < 12:
        message = "Good Morning"
    elif 12 <= time < 18:
        message = "Good Afternoon"
    elif 18 <= time <= 23:
        message = "Good Evening"
    else:
        message = "Hello"

    return f"""
    <h2>{message}, {name.title()}!</h2>
    <p>The time you entered: {time}:00 hours</p>
    <hr>
    """


if __name__ == '__main__':
    app.run(debug=True)
