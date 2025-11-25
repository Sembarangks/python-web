from flask import Flask, render_template, request
from questions import questions
from temperaments_questions import temperaments_questions

app = Flask(__name__)

#MBTI
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/test")
def test():
    return render_template("test.html")

@app.route("/script")
def script():
    return render_template("script.js")

@app.route("/survey")
def survey():
    return render_template("survey.html", questions=questions)

@app.route("/result", methods=["POST"])
def result():
    scores = {"E":0, "I":0, "S":0, "N":0, "T":0, "F":0, "J":0, "P":0}

    for i, q in enumerate(questions):
        trait = q[0]
        answer = int(request.form.get(f"q{i}", 0))
        scores[trait] += answer

    mbti = ""
    mbti += "E" if scores["E"] >= scores["I"] else "I"
    mbti += "S" if scores["S"] >= scores["N"] else "N"
    mbti += "T" if scores["T"] >= scores["F"] else "F"
    mbti += "J" if scores["J"] >= scores["P"] else "P"


    return render_template("result.html", mbti=mbti, scores=scores)

# 4 Tempraments
@app.route("/temperament")
def temperament_test():
    return render_template("temperament.html", temperaments_questions=temperaments_questions)

@app.route("/temperament_result", methods=["POST"])
def temperament_result():
    scores = {"S": 0, "C": 0, "P": 0, "M": 0}

    for i, (trait, _) in enumerate(temperaments_questions):
        answer = int(request.form.get(f"q{i}", 0))
        scores[trait] += answer

    # tentukan tipe tertinggi
    result = max(scores, key=scores.get)

    names = {
        "S": "Sanguine",
        "C": "Choleric",
        "P": "Phlegmatic",
        "M": "Melancholic",
    }

    return render_template("temperament_result.html", result=names[result], scores=scores)

if __name__ == "__main__":
    app.run(debug=True)
