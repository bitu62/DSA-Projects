
from flask import Flask, render_template, send_from_directory, request
import dsa_fundamentals

app = Flask(__name__, template_folder="../frontend")


@app.route("/")
@app.route("/index.html")
def home():
    return render_template("index.html")


@app.route("/topics.html")
def topics():
    return render_template("topics.html")


@app.route("/analyzer.html", methods=["GET", "POST"])
def analyzer():

    if request.method == "POST":

        count = int(request.form["count"])

        numbers = request.form.getlist("numbers")
        numbers = [int(n) for n in numbers if n != ""]

        if len(numbers) < count:
            return render_template(
                "analyzer.html",
                count=count,
                numbers=numbers,
                next_number=len(numbers) + 1,
                analyzed=False
            )

        total_num, total_len, larze_num, smallest_num = (
            dsa_fundamentals.number_analyzer(numbers)
        )

        return render_template(
            "analyzer.html",
            count=count,
            numbers=numbers,
            analyzed=True,
            total_num=total_num,
            total_len=total_len,
            larze_num=larze_num,
            smallest_num=smallest_num
        )

    return render_template(
        "analyzer.html",
        count=None,
        numbers=[],
        next_number=1,
        analyzed=False
    )


@app.route("/style.css")
def css():
    return send_from_directory("../frontend", "style.css")


if __name__ == "__main__":
    app.run(debug=True)
