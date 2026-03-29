from flask import Flask
import random
app = Flask(__name__)

facts = ['Интересный факт🤓',
'Не очень интересный факт💀',
'Не самый полезный, но интересный факт😎',
'Сегодня без фактов😭']



@app.route("/")
def hello_world():
    return f'''<p>{random.choice(facts)}</p>
                <a href="/secret">Посмотреть тайную страничку</a>
                <a href="/sup_secret">Посмотреть не очень тайную страничку</a>
    '''

@app.route("/secret")
def secret_page():
    return f'''<img src="https://avatars.mds.yandex.net/i?id=eacdd831a72fb29d301323f81194bb2d_l-5879090-images-thumbs&n=13">
    '''
@app.route("/sup_secret")
def super_secret_page():
    return f'''<img src="https://media1.tenor.com/m/c7krn_7SYWcAAAAC/%D0%BA%D0%BE%D0%BC%D0%B0%D1%80-%D1%81%D0%B1%D1%8D%D1%83.gif">
    '''

app.run(debug=True)