from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h2>Welcome to the Text Mirror Tool!</h2><p>Try /mirror/your+text+here</p>'

@app.route('/mirror/<text>')
def mirror_text(text):
    original = text.replace('+', ' ')
    reversed_text = original[::-1]
    length = len(original)

    return f"""
    <pre style="font-family: Consolas; padding: 20px;">
<h2 style="color: darkred;">Text Mirror Result</h2>
Original Text : {original}
Reversed Text : {reversed_text}

<table border="1" cellpadding="8" cellspacing="0" style="border-collapse: collapse; font-family: Arial;">
<tr style="background-color: #f2f2f2;"><th>Original</th><th>Reversed</th><th>Length</th></tr>
<tr><td>{original}</td><td>{reversed_text}</td><td>{length}</td></tr>
</table>
    </pre>
    """

if __name__ == '__main__':
    app.run(debug=True)
