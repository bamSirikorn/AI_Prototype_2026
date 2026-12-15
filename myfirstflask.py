from flask import Flask, render_template, redirect, url_for, abort
from profiles import PROFILES

app = Flask(__name__)


def render_cv(key):
    profile = PROFILES.get(key)
    if profile is None:
        abort(404)
    others = [p for k, p in PROFILES.items() if k != key]
    return render_template("cv.html", p=profile, others=others)


@app.route("/")
def home():
    return render_template("home.html", profiles=PROFILES.values())


@app.route("/SirikornCV")
def sirikorn_cv():
    return render_cv("sirikorn")


@app.route("/woraphonCV")
def woraphon_cv():
    return render_cv("woraphon")


# พิมพ์ตัวพิมพ์เล็กก็เข้าได้ เช่น /sirikorncv
@app.route("/sirikorncv")
def sirikorn_lower():
    return redirect(url_for("sirikorn_cv"))


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
