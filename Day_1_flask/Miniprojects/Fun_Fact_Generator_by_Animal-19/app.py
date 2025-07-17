from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h2 style="color: darkgreen;">Welcome to Animal Fun Fact Generator</h2>
    <p>Try these:</p>
    <ul>
        <li><a href="/fact/cat">/fact/cat</a></li>
        <li><a href="/fact/dog">/fact/dog</a></li>
        <li><a href="/fact/elephant">/fact/elephant</a></li>
        <li><a href="/fact/lion">/fact/lion</a></li>
    </ul>
    '''

@app.route('/fact/<animal>')
def fact(animal):
    animal = animal.lower()
    facts = {
        "cat": "Cats sleep for 70% of their lives!",
        "dog": "Dogs have a sense of time and can miss their owners!",
        "elephant": "Elephants can recognize themselves in mirrors!"
    }

    fact = facts.get(animal, "No facts available for this animal.")

    return f'''
    <div style="font-family: Arial; background-color: #f4f4f4; padding: 30px;">
        <h2 style="color: darkblue;">Fun Fact about {animal.title()}</h2>
        <ul>
            <li>{fact}</li>
        </ul>
        <hr>
        <p><a href="/">Back to home</a></p>
    </div>
    '''

if __name__ == '__main__':
    app.run(debug=True)
