import logging

from flask import Flask, make_response, render_template, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 4096


def check_strength(sample):
    """Award one point for each rule the fictional sample meets."""
    checks = [
        ("12 or more characters", len(sample) >= 12),
        ("An uppercase letter", any(character.isupper() for character in sample)),
        ("A lowercase letter", any(character.islower() for character in sample)),
        ("A number", any(character.isdecimal() for character in sample)),
        (
            "A symbol",
            any(not character.isalnum() and not character.isspace() for character in sample),
        ),
    ]
    score = sum(passed for label, passed in checks)
    if score == 5:
        rating = "Strong"
    elif score >= 3:
        rating = "Fair"
    else:
        rating = "Weak"
    return checks, score, rating


@app.get("/")
def home():
    return render_template("index.html")


@app.route("/check", methods=["GET", "POST"])
def checker():
    result = None
    error = None
    if request.method == "POST":
        # POST keeps the sample out of the URL. Only the scores go to the template.
        sample = request.form.get("sample", "")
        if not sample.strip() or len(sample) > 128:
            error = "Enter a fictional sample with 1 to 128 characters."
        else:
            result = check_strength(sample)

    response = make_response(render_template("password_checker.html", result=result, error=error))
    response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/guide")
def guide():
    return render_template("password_tips.html")


if __name__ == "__main__":
    # Skip Flask's development request log for this privacy-focused exercise.
    logging.getLogger("werkzeug").setLevel(logging.WARNING)
    app.run(port=5001)
