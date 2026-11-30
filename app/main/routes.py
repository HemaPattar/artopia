from flask import Blueprint, render_template

from app.auth.routes import login_required

bp = Blueprint("main", __name__)


@bp.route("/")
def splash():
    return render_template("main/splash.html")


@bp.route("/home")
@login_required
def home():
    return render_template("main/home.html")