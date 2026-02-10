from flask import Flask, render_template, request, jsonify
import os
from datetime import datetime
import re
from odpowiedzi import ANSWERS

app = Flask(__name__)

# Store questions and answers history
qa_history = []
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, 'pytania.md')


def load_questions():
    questions = []
    file_path = os.path.join(BASE_DIR, 'pytania.md')
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        lines = content.split('\n')
        current_section = "General"
        for line in lines:
            line = line.strip()
            if "Zagadnienia dla kierunku" in line or "specjalność: Programowanie" in line:
                current_section = "Programming"
                continue
            match = re.match(r'^(\d+)\.\s+(.+)$', line)
            if match:
                num = match.group(1)
                text = match.group(2)
                questions.append({
                    'id': len(questions) + 1,
                    'number': num,
                    'text': text,
                    'section': current_section
                })
    except Exception as e:
        print(f"Error loading questions: {e}")
    return questions

# Load questions at startup
exam_questions = load_questions()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/ask', methods=['POST'])
def ask_question():
    data = request.json
    question = data.get('question', '')

    if not question:
        return jsonify({'error': 'No question provided'}), 400

    try:
        # Find question number from the text
        question_num = None
        for q in exam_questions:
            if q['text'] == question:
                question_num = int(q['number'])
                break

        # Get hard-coded answer
        explanation = ANSWERS.get(question_num)

        if explanation is None:
            return jsonify({
                'error': 'not_ready',
                'message': f'Odpowiedź na pytanie nr {question_num} jeszcze nie jest dostępna. Dostępne pytania: 1, 2, 3, 34. Więcej odpowiedzi będzie dodawanych.'
            }), 404

        # Save to history
        qa_entry = {
            'question': question,
            'answer': explanation,
            'timestamp': datetime.now().isoformat(),
            'question_number': question_num
        }
        qa_history.append(qa_entry)

        return jsonify({
            'question': question,
            'answer': explanation,
            'timestamp': qa_entry['timestamp']
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    return jsonify(qa_history)

@app.route('/api/questions', methods=['GET'])
def get_questions():
    """Return all exam questions"""
    return jsonify(exam_questions)

def extract_key_points(answer_text):
    """Extract key points from an answer for summary view"""
    key_points = []

    # Try to extract from Podsumowanie section first
    summary_match = re.search(r'\*\*Podsumowanie\*\*\s*\n+(.*?)(?:\n\n|\Z)', answer_text, re.DOTALL)
    if summary_match:
        summary_text = summary_match.group(1).strip()
        # Split into sentences
        sentences = re.split(r'(?<=[.!?])\s+', summary_text)
        key_points.extend([s.strip() for s in sentences[:3] if s.strip()])

    # If not enough points, extract bullet points
    if len(key_points) < 3:
        bullets = re.findall(r'^[-•]\s*(.+)$', answer_text, re.MULTILINE)
        for bullet in bullets:
            clean = bullet.strip()
            if clean and len(clean) > 10 and clean not in key_points:
                key_points.append(clean)
                if len(key_points) >= 4:
                    break

    # If still not enough, extract bold terms
    if len(key_points) < 3:
        bold_terms = re.findall(r'\*\*([^*]+)\*\*', answer_text)
        for term in bold_terms:
            if term not in ['Wprowadzenie', 'Omówienie szczegółowe', 'Aspekty techniczne', 'Podsumowanie']:
                if len(term) < 100 and term not in key_points:
                    key_points.append(term)
                    if len(key_points) >= 4:
                        break

    return key_points[:4] if key_points else ['Answer available - click to view']

@app.route('/api/summaries', methods=['GET'])
def get_summaries():
    """Return summaries of all questions"""
    summaries = []
    for q in exam_questions:
        num = int(q['number'])
        answer = ANSWERS.get(num)
        key_points = extract_key_points(answer) if answer else ['No answer available']
        summaries.append({
            'number': num,
            'question': q['text'],
            'keyPoints': key_points
        })
    return jsonify(summaries)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)
