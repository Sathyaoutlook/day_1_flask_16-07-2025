from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h2>Welcome to the Simple Calculator!</h2><p>Use /calc/&lt;operation&gt;/&lt;num1&gt;/&lt;num2&gt; to perform calculation.</p>'

@app.route('/calc/<op>/<int:num1>/<int:num2>')
def calculate(op, num1, num2):
    if op == 'add':
        result = num1 + num2
        return f"<h2>{num1} + {num2} = {result}</h2>"
    elif op == 'sub':
        result = num1 - num2
        return f"<h2>{num1} - {num2} = {result}</h2>"
    elif op == 'mul':
        result = num1 * num2
        return f"<h2>{num1} × {num2} = {result}</h2>"
    elif op == 'div':
        if num2 == 0:
            return "<h2>Division by zero is not allowed.</h2>"
        result = num1 / num2
        return f"<h2>{num1} ÷ {num2} = {result:.2f}</h2>"
    else:
        return "<h2>Invalid operation. Visit /ops to see valid operations.</h2>"

@app.route('/ops')
def list_operations():
    return """
    <h2>Valid Operations</h2>
    <ul>
        <li>add - Addition</li>
        <li>sub - Subtraction</li>
        <li>mul - Multiplication</li>
        <li>div - Division</li>
    </ul>
    """

if __name__ == '__main__':
    app.run(debug=True)
