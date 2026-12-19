
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to SolveSphere! Every Problem Deserves a Solution."

if __name__ == "__main__":
    app.run(debug=True)
