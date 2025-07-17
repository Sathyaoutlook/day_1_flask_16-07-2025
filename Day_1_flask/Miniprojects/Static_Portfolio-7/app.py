from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return """
    <h2>Welcome to Portfolio Page Generator</h2>
    <p>To view a portfolio, visit: <code>/portfolio/&lt;name&gt;</code></p>
    <p>Example: <a href="/portfolio/Sathya">/portfolio/Sathya</a></p>
    <hr>
    """

@app.route('/portfolio/<name>')
def portfolio_home(name):
    return f"""
    <h1>{name.title()}'s Portfolio</h1>
    <p>Welcome to {name.title()}'s personal portfolio page.</p>
    <p>Use the links below to view skills and projects.</p>
    <ul>
        <li><a href="/portfolio/{name}/skills">Skills</a></li>
        <li><a href="/portfolio/{name}/projects">Projects</a></li>
    </ul>
    <hr>
    """

@app.route('/portfolio/<name>/skills')
def portfolio_skills(name):
    skills = ["Python", "Flask", "HTML", "CSS", "SQL"]
    skill_list = ''.join(f"<li>{skill}</li>" for skill in skills)
    return f"""
    <h2>{name.title()}'s Skills</h2>
    <ul>{skill_list}</ul>
    <hr>
    """

@app.route('/portfolio/<name>/projects')
def portfolio_projects(name):
    projects = [
        {"title": "Task Manager", "tech": "Flask"},
        {"title": "Portfolio Website", "tech": "HTML/CSS"},
        {"title": "Data Dashboard", "tech": "Python & SQL"}
    ]
    project_table = "<table border='1' cellpadding='8'><tr><th>Project</th><th>Tech</th></tr>"
    for proj in projects:
        project_table += f"<tr><td>{proj['title']}</td><td>{proj['tech']}</td></tr>"
    project_table += "</table>"
    return f"""
    <h2>{name.title()}'s Projects</h2>
    {project_table}
    <hr>
    """

if __name__ == '__main__':
    app.run(debug=True)