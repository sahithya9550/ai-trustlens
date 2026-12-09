import os

from flask import Flask, render_template, request

from app import analyze_text

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024

SAMPLE = (
    "Researchers developed a completely safe battery that charges instantly. "
    "Experts confirmed that it will always hold its full charge after years of use."
)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("demo.html", sample=SAMPLE, answer=SAMPLE)

    answer = request.form.get("answer", "").strip()
    if not 1 <= len(answer) <= 10000:
        return render_template(
            "demo.html", sample=SAMPLE, answer=answer[:10000],
            error="Enter between 1 and 10,000 characters.",
        ), 400

    return render_template(
        "demo.html", sample=SAMPLE, answer=answer, result=analyze_text(answer),
    )


@app.route("/compare", methods=["GET", "POST"])
def compare():
    original = request.form.get("original", SAMPLE).strip()
    revision = request.form.get(
        "revision", "The example describes a battery prototype. Its performance still needs an independent test."
    ).strip()
    values = {"original": original[:10000], "revision": revision[:10000]}
    if request.method == "GET":
        return render_template("compare.html", **values)
    if any(not 1 <= len(answer) <= 10000 for answer in (original, revision)):
        return render_template(
            "compare.html", **values, error="Enter 1 to 10,000 characters in each answer."
        ), 400
    before, after = analyze_text(original), analyze_text(revision)
    return render_template(
        "compare.html", **values, before=before, after=after,
        delta=after["trust_score"] - before["trust_score"],
    )


@app.after_request
def prevent_caching(response):
    response.headers["Cache-Control"] = "no-store"
    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "10000")))
