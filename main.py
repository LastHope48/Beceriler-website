# Import
from flask import Flask, render_template,request, redirect,abort



app = Flask(__name__)

# İçerik sayfasını çalıştırma
@app.route('/')
def index():
    return render_template('index.html')


# Dinamik beceriler
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    button_discord=request.form.get("button_discord")
    button_html=request.form.get("button_html")
    buttond_db=request.form.get("button_db")
    email=request.form.get("email")
    text=request.form.get("text")









    with open("form.txt","a",encoding="utf-8") as f:
        f.write(email+" "+text+"\n")
    return render_template('index.html', button_python=button_python,button_discord=button_discord,button_html=button_html,button_db=buttond_db,text=text)

@app.errorhandler(404)
def nut_fund(e):
    return render_template("404.html")
if __name__ == "__main__":
    app.run(debug=True)
