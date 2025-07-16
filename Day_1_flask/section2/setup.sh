#!/bin/bash
echo "Creating virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing Flask..."
pip install Flask

echo "Freezing dependencies..."
pip freeze > requirements.txt

echo "Setup complete!"
