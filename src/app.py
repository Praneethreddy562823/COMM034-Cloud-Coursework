
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "COMM034 Cloud Coursework - Environment Ready!"


if __name__ == "__main__":
    app.run(debug=True)
