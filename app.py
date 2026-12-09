from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello! My DevOps Assignment is running successfully with git and github."


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
