from flask import Flask, request,render_template
from uuid import UUID

app = Flask(__name__)

"""
@app.route("/")
def home():
    return 
<html>
<head>
<title>
King AR
</title>
</head>
<body>
<h1>King AR</h1>
</body>
</html>

"""

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
