from flask import Flask, render_template

app = Flask(__name__)

@app.route('/show')
def show():
    return render_template("shodatamember.html")
