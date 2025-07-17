from flask import Flask
import random

app = Flask(__name__)

quotes = [
    "Believe in yourself and all that you are.",
    "Every day is a second chance.",
    "Push yourself, because no one else is going to do it for you.",
    "Success doesn’t just find you—you have to go out and get it.",
    "It always seems impossible until it's done."
]

@app.route('/message')
def random_message():
    quote = random.choice(quotes)
    return f"""
    <html>
    <head>
        <style>
            body {{ background-color: #f0f8ff; font-family: Arial; text-align: center; margin-top: 100px; }}
            .box {{
                padding: 20px;
                background-color: #dff0d8;
                border: 2px solid #3c763d;
                color: #3c763d;
                border-radius: 10px;
                display: inline-block;
                font-size: 20px;
            }}
        </style>
    </head>
    <body>
        <div class="box">{quote}</div>
    </body>
    </html>
    """

@app.route('/message/<int:index>')
def indexed_message(index):
    if 0 <= index < len(quotes):
        quote = quotes[index]
    else:
        quote = "Invalid index. Please try between 0 and " + str(len(quotes) - 1)
    return f"""
    <html>
    <head>
        <style>
            body {{ background-color: #fff3cd; font-family: Arial; text-align: center; margin-top: 100px; }}
            .box {{
                padding: 20px;
                background-color: #ffeeba;
                border: 2px solid #856404;
                color: #856404;
                border-radius: 10px;
                display: inline-block;
                font-size: 20px;
            }}
        </style>
    </head>
    <body>
        <div class="box">{quote}</div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)
