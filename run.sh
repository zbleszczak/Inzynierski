#!/bin/bash

# Activate virtual environment if it exists
if [ -d "../venv" ]; then
    source ../venv/bin/activate
fi

echo "==========================================="
echo "  Egzamin Inżynierski - Learning App"
echo "==========================================="
echo ""
echo "✓ No API costs - using hard-coded answers"
echo "✓ 130 questions available"
echo "✓ Polish education standards"
echo ""
echo "Access the app at: http://localhost:5002"
echo ""
python app.py
