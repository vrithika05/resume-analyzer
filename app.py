from flask import Flask, render_template, request
from utils import analyze_resume

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    score = None
    missing_skills = []

    if request.method == 'POST':
        resume = request.form['resume']
        jd = request.form['jd']
        score, missing_skills = analyze_resume(resume, jd)

    return render_template('index.html', score=score, missing_skills=missing_skills)

if __name__ == '__main__':
    app.run(debug=True)