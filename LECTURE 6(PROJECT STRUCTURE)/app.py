from flask import Flask, request
from uuid import UUID

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello Flask"


@app.route("/user/<int:id>")  # integer converter used here
def user(id):
    return f"User ID : {id}"


@app.route("/price/<float:price>")  # float converter used here
def price(price):
    return f"Price : {price}"


@app.route("/name/<string:name>")  # string converter used here
def name(name):
    return f"name : {name}"


@app.route("/files/<path:file_path>")  # path converter used here
def files(file_path):
    return file_path


@app.route("/student/<uuid:user_id>")
def student(user_id):
    return str(user_id)


@app.route("/search")
def search():
    name = request.args.get("name", "guest")  # used a request function for the work
    course = request.args.get("course", "Black magic")
    return f"Hello {name} , you are learning {course}"


if __name__ == "__main__":
    app.run(debug=True)
