from flask import Flask

app= Flask(__name__)

@app.route("/")
def hello_world():
    return"<p><marquee><h1>Hello World</h1></marquee></p>"