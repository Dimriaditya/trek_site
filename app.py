from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/book", methods=["POST"])
def book():
    name = request.form["name"]
    trek = request.form["trek"]
    days = request.form["days"]

    return f"Thanks {name}! Your booking for {trek} ({days} days) is received."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

