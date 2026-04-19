from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/reverse", methods=["GET", "POST"])
def reverse():
    if request.method == "POST":
        text = request.form["text"]

        result = text[::-1]

        return render_template("result18.html", result=result)

    return render_template("index18.html")

if __name__ == "__main__":
    app.run(debug=True)
