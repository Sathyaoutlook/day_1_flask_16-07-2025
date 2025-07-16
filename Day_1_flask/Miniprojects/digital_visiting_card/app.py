from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Sathya Abinaya</h1>
    <p>Profession: Web Developer</p>
    <p>Contact: sathya@example.com | +91-9876543210</p>
    """

@app.route('/about')
def about():
    return """
    <h2>About Me</h2>
    <p>I am a passionate developer with experience in Flask, Django, and MySQL.</p>
    """

@app.route('/skills/<name>')
def skills(name):
    return f"""
    <h2>Skills for {name}</h2>
    <ul>
        <li>Python</li>
        <li>Flask</li>
        <li>HTML/CSS</li>
    </ul>
    """

if __name__ == '__main__':
    app.run(debug=True)
