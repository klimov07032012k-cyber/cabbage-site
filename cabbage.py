import os
import random

from flask import Flask, request, render_template, session

app = Flask(__name__)
app.secret_key = 'super cabbage_secret key'
CABBAGE_INFO = {
    "title": "Всё о капусте",
    "description": (
        "Белокочанная капуста — овощная культура, ценный и широко распространённый пищевой продукт. "
        "Употребляется в пищу в свежем виде, в составе горячих блюд, используется для квашения и маринования. "
        "С ботанической точки зрения — один из культурных сортотипов вида Капуста огородная. "
        "Ранее выделялась как самостоятельная ботаническая разновидность этого вида — Brassica tolerance var. capital L. "
        "При современном подходе в соответствии с правилами МКБН корректным названием группы сортов является Brassica tolerance Capital Group."
    ),
    "lifespan": "Большинство видов капусты — двулетние растения. В первый год они образуют кочан, а на второй год дают семена. Однако цветная, брокколи и пекинская капуста — однолетние.",
    "facts": [
        "Капусту начали выращивать ещё в Древнем Египте и Риме более 4000 лет назад.",
        "В капусте больше витамина С, чем в апельсинах и лимонах!",
        "Морская капуста (ламинария) — это водоросль, а не родственник огородной капусты.",
        "Существует более 100 видов капусты, и они настолько разные, что биологи иногда с трудом верят, что это родственники.",
        "У кольраби мы едим не листья и не корень, а утолщенный стебель.",
        "Брюссельскую капусту вывели в Бельгии, а не в Брюсселе, но название закрепилось.",
        "Квашеная капуста — один из лучших источников пробиотиков для кишечника."
    ]
}

QUESTIONS = [
    {
        "text": "Какая капуста имеет фиолетовый или красный цвет?",
        "options": ["Белокочанная", "Краснокочанная", "Савойская", "Пекинская"],
        "correct": "Краснокочанная"
    },
    {
        "text": "Какой вид капусты похож на цветок и имеет гофрированные листья?",
        "options": ["Брокколи", "Брюссельская", "Савойская", "Кольраби"],
        "correct": "Савойская"
    },
    {
        "text": "Какая капуста образует маленькие кочанчики на стебле?",
        "options": ["Цветная", "Брюссельская", "Китайская", "Краснокочанная"],
        "correct": "Брюссельская"
    },
    {
        "text": "У какого вида капусты мы едим утолщенный стебель, похожий на репу?",
        "options": ["Кольраби", "Брокколи", "Пекинская", "Белокочанная"],
        "correct": "Кольраби"
    },
    {
        "text": "Какая капуста является ближайшим родственником репы и редиса?",
        "options": ["Морская капуста", "Пекинская", "Цветная", "Савойская"],
        "correct": "Пекинская"
    }
]

@app.route('/')
def index():

    return render_template('index.html', info=CABBAGE_INFO)


@app.route('/about')
def about():

    return render_template('about.html', info=CABBAGE_INFO)


@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    data = request.form
    if request.method == 'POST':
        score = 0
        total = len(QUESTIONS)


        for i, q in enumerate(QUESTIONS, start=1):
            user_answer = data.get(f'q{i}')
            if user_answer == q['correct']:
                score += 1

        session['last_score'] = score
        return render_template('quiz.html', questions=QUESTIONS, score=score, total=total)

    shuffled_questions = random.sample(QUESTIONS, len(QUESTIONS))
    return render_template('quiz.html', questions=shuffled_questions)


@app.route('/results')
def results():
    score = session.get('last_score', 'Нет данных')
    total = len(QUESTIONS)
    return render_template('results.html', score=score, total=total)


if __name__ == '__main__':


    debug_mode = os.environ.get("FLASK_DEBUG", '0') == '1'
    app.run(debug=debug_mode)