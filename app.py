from flask import Flask, render_template, request
from scanner import scan_target

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    results = []

    if request.method == "POST":
        ip = request.form["ip"]
        results = scan_target(ip)

    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)