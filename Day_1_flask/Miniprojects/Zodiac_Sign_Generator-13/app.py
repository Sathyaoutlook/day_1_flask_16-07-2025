from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h3>Welcome to Zodiac Generator!</h3><p>Try /zodiac/2000-12-25 or /zodiac/help</p>"

@app.route('/zodiac/help')
def zodiac_help():
    return """
    <h2>Zodiac Help</h2>
    <p>Please enter your birthdate in the format: <strong>YYYY-MM-DD</strong></p>
    <p>Example: <i>/zodiac/1995-04-22</i></p>
    <hr>
    """

@app.route('/zodiac/<date>')
def zodiac_result(date):
    try:
        year, month, day = map(int, date.split('-'))
    except ValueError:
        return "<p><strong>Error:</strong> Invalid date format. Use YYYY-MM-DD</p>"

   
    zodiac = ""
    if month == 1:
        zodiac = "Capricorn"
    elif month == 2:
        zodiac = "Aquarius"
    elif month == 3:
        zodiac = "Pisces"
    elif month == 4:
        zodiac = "Aries"
    elif month == 5:
        zodiac = "Taurus"
    elif month == 6:
        zodiac = "Gemini"
    elif month == 7:
        zodiac = "Cancer"
    elif month == 8:
        zodiac = "Leo"
    elif month == 9:
        zodiac = "Virgo"
    elif month == 10:
        zodiac = "Libra"
    elif month == 11:
        zodiac = "Scorpio"
    elif month == 12:
        zodiac = "Sagittarius"
    else:
        zodiac = "Unknown"

    return f"""
    <h2>Zodiac Result</h2>
    <p><strong>Date Entered:</strong> {date}</p>
    <p><i>Your Zodiac Sign is:</i> <strong>{zodiac}</strong></p>
    <hr>
    """

if __name__ == '__main__':
    app.run(debug=True)
