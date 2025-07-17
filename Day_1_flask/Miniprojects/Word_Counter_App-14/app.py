from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h2>Welcome to Word Counter!</h2><p>Try /wordcount/your+text+here or /wordcount/help</p>'

@app.route('/wordcount/help')
def wordcount_help():
    return """
    <div style="font-family: Arial; padding: 20px;">
        <h2 style="color: darkblue;">Word Count Help</h2>
        <p>Use the URL format: <strong>/wordcount/your+text+here</strong></p>
        <p>Example: <i>/wordcount/Flask+is+a+micro+web+framework</i></p>
    </div>
    """

@app.route('/wordcount/<text>')
def wordcount(text):
    words = text.split()
    count = len(words)
    return f"""
    <div style="font-family: Verdana; padding: 20px;">
        <h2 style="color: green;">Word Count Result</h2>
        <p><strong>Input Text:</strong> {text.replace('+', ' ')}</p>
        <p><strong>Total Words:</strong> {count}</p>
    </div>
    """

if __name__ == '__main__':
    app.run(debug=True)
