# Import
from flask import Flask, render_template,request, redirect


app = Flask(__name__)
# Página de contenidos en ejecución
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'button_python' in request.form:
            return redirect("https://github.com/guilleaurum/Python_Html.git")

        if 'button_discord' in request.form:
            return redirect("https://github.com/guilleaurum/Python.git")

        if 'button_html' in request.form:
            return redirect("https://github.com/guilleaurum/Python_meme.git")

        if 'button_db' in request.form:
            return redirect("https://github.com/guilleaurum/Python_diary.git")

    return render_template("index.html")

# Habilidades dinámicas
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_html = request.form.get('button_html')
    button_db = request.form.get('button_db')
    return render_template('index.html', button_python=button_python, button_discord=button_discord, button_html=button_html, button_db=button_db)

if __name__ == "__main__":
    app.run(debug=True)