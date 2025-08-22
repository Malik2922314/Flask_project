from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Form se marks lena
        marks1 = int(request.form["marks1"])
        marks2 = int(request.form["marks2"])
        marks3 = int(request.form["marks3"])
        marks4 = int(request.form["marks4"])
        marks5 = int(request.form["marks5"])

        # Total aur percentage calculate
        total = marks1 + marks2 + marks3 + marks4 + marks5
        percentage = (total / 500) * 100

        # Grade decide karna
        if percentage >= 80:
            grade = "A+"
        elif percentage >= 70:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 50:
            grade = "C"
        else:
            grade = "Fail"

        return render_template("result.html", 
                               total=total, 
                               percentage=round(percentage, 2), 
                               grade=grade)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
