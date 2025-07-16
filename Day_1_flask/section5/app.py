from flask import Flask, request

app = Flask(__name__)

# 41. Define a route /hello that returns a welcome message.
@app.route('/hello')
def hello():
    return "Welcome to Flask!"

# 42. Add a route /user/<username> and return a dynamic message with the username.
@app.route('/user/<username>')
def show_user(username):
    return f"Hello, {username}! Nice to meet you."

# 43. Add multiple routes pointing to the same function.
@app.route('/greet')
@app.route('/hi')
def greet():
    return "Hello from multiple routes!"

# 44. Add different HTTP methods (GET, POST) in a route and print the method used.
@app.route('/method-check', methods=['GET', 'POST'])
def method_check():
    return f"You used {request.method} method."

# 45. Explain what happens when you define two functions with the same route.
# ❌ The below two functions use the same route `/conflict`
# Flask will only use the **last defined** function and override the first.
@app.route('/conflict')
def first_conflict():
    return "First function - will be overridden."

@app.route('/conflict')
def second_conflict():
    return "Second function - this one will be used."

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
