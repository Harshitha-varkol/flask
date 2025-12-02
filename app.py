
from flask import *
app=Flask(__name__)

# @app.route("/user/<name>")
# def info(name):
#     return render_template("index.html",name=name)

# @app.route("/")
# def display():
#     return "this is programming language"
@app.route("/")
def display():
    return render_template("index.html")

@app.route("/get",methods=["GET"])
def get():
    name=request.args.get("name")
    password=request.args.get("password")
    if name=="harshitha" and password=="harshi":
        return f"welcome {name}"
    else:
        return f"invalid {name}"


if __name__=="__main__":
    app.run(debug=True)





