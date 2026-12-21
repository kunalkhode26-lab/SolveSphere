
from flask import Flask, render_template, request
from database import init_db
app = Flask(__name__)
init_db()

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/problems")
def explore_problems():
    return render_template("problems.html")  

@app.route("/report", methods=["GET", "POST"])
def report_problem():

    if request.method == "POST":
        return "Your problem report was received successfully!"

    return render_template("report.html")

if __name__ == "__main__":
    app.run(debug=True, port=5001)
