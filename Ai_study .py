from flask import Flask, render_template, request
import random

app = Flask(__name__)

def generate_plan(subjects):
    sorted_subjects = sorted(
        subjects,
        key=lambda x: int(x['difficulty']),
        reverse=True
    )

    plan = []

    for sub in sorted_subjects:
        for _ in range(int(sub['hours'])):
            plan.append(sub['name'])

    random.shuffle(plan)
    return plan


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    names = request.form.getlist('name')
    hours = request.form.getlist('hours')
    difficulty = request.form.getlist('difficulty')

    subjects = []
    for i in range(len(names)):
        subjects.append({
            'name': names[i],
            'hours': hours[i],
            'difficulty': difficulty[i]
        })

    plan = generate_plan(subjects)
    return render_template('result.html', plan=plan)


if __name__ == "__main__":
    app.run(debug=True)
