from flask import Flask, render_template, request, jsonify
import json
import random
import os

app = Flask(__name__)

def load_scenarios():
    """Helper function to load and flatten the JSON data."""
    # This looks for the JSON file in the same folder as app.py
    base_path = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_path, 'scenarios.json')
    
    try:
        with open(json_path, 'r') as f:
            data = json.load(f)
            all_questions = []
            # Flatten categories into a single list for randomization
            for category, questions in data.items():
                for q in questions:
                    q['category'] = category
                    all_questions.append(q)
            return all_questions
    except FileNotFoundError:
        print(f"ERROR: scenarios.json not found at {json_path}")
        return []
    except json.JSONDecodeError:
        print("ERROR: scenarios.json has a syntax error (check your commas/brackets).")
        return []

@app.route('/', methods=['GET'])
def index():
    all_questions = load_scenarios()
    
    if not all_questions:
        return "<h1>Error: No questions found. Check your terminal for details.</h1>"

    # Pick 10 random questions for the lab session
    # If you have fewer than 10 questions, it will take all of them
    num_to_pick = min(len(all_questions), 10)
    session_questions = random.sample(all_questions, num_to_pick)
    
    return render_template('index.html', questions=session_questions)

if __name__ == '__main__':
    # host='0.0.0.0' is essential for GitHub Codespaces to map the port correctly
    # debug=True allows the server to auto-reload when you save changes
    app.run(debug=True, host='0.0.0.0', port=5000)