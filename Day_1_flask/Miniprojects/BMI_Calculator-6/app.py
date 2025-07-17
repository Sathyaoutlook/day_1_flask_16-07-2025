from flask import Flask

app = Flask(__name__)


@app.route('/')
def usage_info():
    return """
    <h2>BMI Calculator</h2>
    <p>Usage: /bmi/&lt;weight_kg&gt;/&lt;height_cm&gt;</p>
    <p>Example: <a href='/bmi/70/170'>/bmi/70/170</a></p>
    <hr>
    """


@app.route('/bmi/<int:weight>/<int:height>')
def calculate_bmi(weight, height):
    height_m = height / 100  
    bmi = weight / (height_m ** 2)
    bmi = round(bmi, 2)

    
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 25:
        category = "Normal weight"
    elif 25 <= bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return f"""
    <h2>Your BMI Result</h2>
    <p><b>Weight:</b> {weight} kg</p>
    <p><b>Height:</b> {height} cm</p>
    <p><b>BMI:</b> {bmi}</p>
    <p><b>Category:</b> {category}</p>
    <hr>
    """


if __name__ == '__main__':
    app.run(debug=True)
