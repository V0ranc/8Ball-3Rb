from flask import Flask,render_template, request
import random

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", spr="test")

@app.route("/Ball", methods = ["POST"])
def Ball():
    odgovori = ["Mogoče", "Nikoli", "Vprasaj me kasneje", "Verjetno", "Bog nebi vedel", "Po vsej verjetnosti"]
    tmp = dict(request.form)
    vnos = tmp.get("vnos")
    if "ljubezen" in vnos.lower():
        odgovor = "Nimaš šans"
    elif "vikend" in vnos.lower():
        odgovor = "TikTok all day"
    elif "denar" in vnos.lower():
        odgovor = "Pejt oropat banko"
    else :
        odgovor = random.choice(odgovori)
    return render_template("index.html", odgovor=odgovor)


if __name__ == '__main__':
    app.run(debug=True)
