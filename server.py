from get_positions import Dance
from flask import Flask, redirect, url_for, request, render_template
app = Flask(__name__)

@app.route("/")
def getInput():
    return render_template('index.html')

@app.route('/getPositions', methods = ['POST'])
def getPositions():
    result = request.form
    d = Dance()
    positions = d.Positions(int(result.get("dancers")), int(result.get("pos")))
    return render_template("pos.html", positions = positions)



if __name__ == '__main__':
    app.run('127.0.0.1', '8080', True)