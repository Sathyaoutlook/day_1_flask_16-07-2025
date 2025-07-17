from flask import Flask

app = Flask(__name__)


quotes = [
    "Start your week with positive energy.",
    "Keep going, you're doing great!",
    "Halfway there. Stay focused!",
    "Push through — the weekend is near.",
    "Finish strong, success is close!",
    "Relax, it's the weekend!",
    "Recharge and reflect for the week ahead."
]


@app.route('/')
def today_quote():
    from datetime import datetime
    day_index = datetime.today().weekday()  
    quote = quotes[day_index]
    return f"""
    <h1 style='color:darkblue;'>Today's Quote</h1>
    <p style='font-size:18px; color:green;'><i>{quote}</i></p>
    <hr>
    """


@app.route('/quote/<day>')
def quote_by_day(day):
    day = day.lower()
    day_map = {
        'monday': 0,
        'tuesday': 1,
        'wednesday': 2,
        'thursday': 3,
        'friday': 4,
        'saturday': 5,
        'sunday': 6
    }

    if day in day_map:
        quote = quotes[day_map[day]]
        return f"""
        <h2 style='color:teal;'>Quote for {day.title()}</h2>
        <p style='font-size:18px; color:purple;'><i>{quote}</i></p>
        <hr>
        """
    else:
        return f"<h3 style='color:red;'>Invalid day! Please enter a valid weekday.</h3>"


if __name__ == '__main__':
    app.run(debug=True)
