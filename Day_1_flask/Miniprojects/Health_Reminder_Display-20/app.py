from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h2>Welcome to the Health Reminder App</h2><p>Try /reminder/10 or /reminder/help</p>'

@app.route('/reminder/<int:hour>')
def reminder(hour):
    messages = [
        "Time to drink water!",
        "Stretch your legs for 5 minutes.",
        "Rest your eyes for a moment.",
        "Take deep breaths and relax.",
        "Check your posture."
    ]
    index = hour % len(messages)
    advice = messages[index]

    return f'''
    <html>
    <head>
        <style>
            body {{
                font-family: Verdana;
                background-color: #e8f5e9;
                padding: 40px;
                text-align: center;
            }}
            .box {{
                background-color: #c8e6c9;
                padding: 20px;
                border-radius: 10px;
                display: inline-block;
            }}
        </style>
    </head>
    <body>
        <div class="box">
            <h2>Health Reminder for Hour {hour}</h2>
            <p>{advice}</p>
        </div>
    </body>
    </html>
    '''

@app.route('/reminder/help')
def reminder_help():
    return '''
    <h3>How to Use /reminder/&lt;hour&gt;</h3>
    <p>Enter an hour between 0–23 like <code>/reminder/14</code> to receive a health reminder based on time.</p>
    <ul>
        <li>0–23 = Valid input hours</li>
        <li>Rotates 5 messages depending on the hour</li>
    </ul>
    <hr>
    <p>Example: <a href="/reminder/9">/reminder/9</a></p>
    '''

if __name__ == '__main__':
    app.run(debug=True)
