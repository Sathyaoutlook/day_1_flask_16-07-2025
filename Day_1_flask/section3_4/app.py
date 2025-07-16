# app.py

# 22. Import Flask correctly in your script
from flask import Flask

# 23. Create a basic Flask application instance
app = Flask(__name__)

# 24. Add a basic home route / that returns "Hello, Flask!"
@app.route('/')
def home():
    return "Hello, Flask!"

# 26. Add another route /about returning "This is the about page"
@app.route('/about')
def about():
    return "This is the about page"

# 27. Print something in the console when the server starts
print(">> Starting Flask server...")

# 29. Create an app.run(debug=True) statement and explain the debug mode
# Debug mode enables automatic reloading and shows detailed error pages.
if __name__ == '__main__':
    # 25. Run the app using python app.py and open it in the browser (http://localhost:5000)
    # 28. Comments are added above each section to explain what it does
    app.run(debug=True)
    #Task:30

    @app.route('/error')
    def cause_error():
        return "Oops"
    

# Section 4: Running the Flask Development Server

print("31. Run the Flask app using the flask run command:\n"
      "Set environment variable first:\n"
      "Windows:\n"
      "set FLASK_APP=app.py\n"
      "Linux/macOS:\n"
      "export FLASK_APP=app.py\n"
      "Then run:\n"
      "flask run")

print("\n32. Use the --debug flag to run the server in debug mode:\n"
      "Command:\n"
      "flask --app app.py --debug run")

print("\n33. Change the port from 5000 to 8000 and access it:\n"
      "Command:\n"
      "flask run --port=8000\n"
      "Visit: http://localhost:8000")

print("\n34. Enable auto-reloading using debug mode:\n"
      "Debug mode is enabled with:\n"
      "flask --app app.py --debug run\n"
      "Now, any code change will automatically reload the server.")

print("\n35. Add a print statement in your route and observe it on page refresh:\n"
      "@app.route('/')\n"
      "def home():\n"
      "    print('Home page accessed')\n"
      "    return 'Hello'\n"
      "Now refresh the browser and see the print in terminal.")

print("\n36. Run the Flask app in production mode (not using debug):\n"
      "Command:\n"
      "flask run --no-debug\n"
      "Or:\n"
      "set FLASK_ENV=production (Windows)\n"
      "export FLASK_ENV=production (Linux/macOS)")

print("\n37. python app.py vs flask run:\n"
      "- python app.py runs the app using __main__ block.\n"
      "- flask run uses Flask CLI and reads FLASK_APP env variable.\n"
      "- flask run is preferred for managing configurations via CLI.")

print("\n38. Set environment variables using a .env file:\n"
      "Create a .env file with:\n"
      "FLASK_APP=app.py\n"
      "FLASK_DEBUG=1\n"
      "Then run:\n"
      "flask run\n"
      "(Flask will auto-load .env if python-dotenv is installed)")

print("\n39. Access your app from another device in the same network:\n"
      "Run Flask with:\n"
      "flask run --host=0.0.0.0\n"
      "Find your IP address:\n"
      "ipconfig (Windows) / ifconfig (Linux/macOS)\n"
      "Access from another device: http://<your-ip>:5000")

print("\n40. Common issues when running Flask:\n"
      "- Port already in use: Use a different port (e.g., flask run --port=5001)\n"
      "- FLASK_APP not set: Set using 'set FLASK_APP=app.py'\n"
      "- Virtual environment not activated: Activate venv before running\n"
      "- Firewall blocking access from other devices")


