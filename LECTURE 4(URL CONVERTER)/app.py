from flask import Flask
from uuid import UUID

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello Flask"


@app.route("/user/<int:id>")#integer converter used here
def user(id):
    return f"User ID : {id}"


@app.route("/price/<float:price>")  # float converter used here
def price(price):
    return f"Price : {price}"

@app.route("/name/<string:name>")#string converter used here
def name(name):
    return f"name : {name}"

@app.route("/files/<path:file_path>")#path converter used here
def files(file_path):
    return file_path

@app.route("/student/<uuid:user_id>")
def student(user_id):
    return str(user_id)


if __name__ == "__main__":
    app.run(debug=True)
