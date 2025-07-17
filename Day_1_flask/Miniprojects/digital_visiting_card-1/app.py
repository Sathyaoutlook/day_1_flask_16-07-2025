from flask import Flask

app = Flask(__name__)


@app.route('/')
def home():
    return """
    <h1>John Doe</h1>
    <p><b>Profession:</b> Software Developer</p>
    <p><b>Contact:</b> johndoe@example.com | +91-9876543210</p>
    <hr>
    """


@app.route('/about')
def about():
    return """
    <h2>About Me</h2>
    <p>I am a passionate software developer with 5 years of experience in full stack development.</p>
    <p>I specialize in building scalable web applications using Python and JavaScript.</p>
    <hr>
    """


@app.route('/skills/<name>')
def skills(name):
    return f"""
    <h2>Skills of {name.title()}</h2>
    <ul>
        <li>Python</li>
        <li>Flask</li>
        <li>React</li>
        <li>SQL</li>
    </ul>
    <hr>
    """


if __name__ == '__main__':
    app.run(debug=True)
