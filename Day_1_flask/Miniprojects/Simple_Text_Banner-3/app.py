from flask import Flask

app = Flask(__name__)


@app.route('/')
def home():
    return """
    <h1>Welcome to Text Banner Generator</h1>
    <p>Enter your banner text using this URL format:</p>
    <p><a href='/banner/Hello'>/banner/Hello</a></p>
    <p>Or customize size:</p>
    <p><a href='/banner/Welcome/2'>/banner/Welcome/2</a> (h2 size)</p>
    <hr>
    """


@app.route('/banner/<text>')
def banner_default(text):
    return f"""
    <h1>{text}</h1>
    <p><i>This is your banner in default size (h1).</i></p>
    <hr>
    """

# Route to generate banner with specified size (h1-h6)
@app.route('/banner/<text>/<int:size>')
def banner_with_size(text, size):
    if 1 <= size <= 6:
        return f"""
        <h{size}>{text}</h{size}>
        <p><i>This is your banner in h{size} size.</i></p>
        <hr>
        """
    else:
        return """
        <h3>Invalid size!</h3>
        <p>Please use a size between 1 and 6.</p>
        <hr>
        """


if __name__ == '__main__':
    app.run(debug=True)
