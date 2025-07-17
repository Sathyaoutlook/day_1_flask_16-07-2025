from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h2>Welcome to the URL Short Previewer!</h2><p>Try /preview/google or /preview/youtube</p>'

@app.route('/preview/<site>')
def preview(site):
    description = {
        'google': "Google is a popular search engine.",
        'youtube': "YouTube is a video-sharing platform.",
        'github': "GitHub hosts code and version control.",
        'facebook': "Facebook is a social networking site.",
        'instagram': "Instagram is for sharing photos and stories."
    }

    message = description.get(site.lower(), f"This is {site}.com website.")

    return f"""
    <html>
    <head>
        <style>
            body {{
                font-family: Arial;
                background-color: #f9f9f9;
                padding: 40px;
                text-align: center;
            }}
            .preview {{
                border: 1px solid #ccc;
                padding: 20px;
                background-color: #fff;
                border-radius: 10px;
                display: inline-block;
            }}
        </style>
    </head>
    <body>
        <div class="preview">
            <h1>Preview: {site.title()}</h1>
            <p>{message}</p>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)
