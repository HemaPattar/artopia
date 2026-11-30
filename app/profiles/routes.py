from flask import (Blueprint, abort, flash, g, redirect, render_template,
                   request, url_for)

from app.auth.routes import login_required
from app.db import get_db

bp = Blueprint("profiles", __name__)


@bp.route("/profile")
@login_required
def mine():
    return redirect(url_for("profiles.view", username=g.user["username"]))


@bp.route("/artist/<username>")
@login_required
def view(username):
    profile = get_db().execute(
        "SELECT u.id, u.username, u.created_at, p.display_name, p.bio "
        "FROM users u JOIN profiles p ON p.user_id = u.id "
        "WHERE u.username = ?",
        (username,),
    ).fetchone()
    if profile is None:
        abort(404)
    return render_template("profiles/view.html", profile=profile)


@bp.route("/profile/edit", methods=("GET", "POST"))
@login_required
def edit():
    db = get_db()

    if request.method == "POST":
        display_name = request.form["display_name"].strip()
        bio = request.form["bio"].strip()
        error = None

        if not display_name:
            error = "Display name is required."
        elif len(display_name) > 50:
            error = "Display name must be 50 characters or fewer."
        elif len(bio) > 500:
            error = "Bio must be 500 characters or fewer."

        if error is None:
            db.execute(
                "UPDATE profiles SET display_name = ?, bio = ? WHERE user_id = ?",
                (display_name, bio, g.user["id"]),
            )
            db.commit()
            flash("Profile updated.", "success")
            return redirect(url_for("profiles.view", username=g.user["username"]))

        flash(error, "error")

    profile = db.execute(
        "SELECT * FROM profiles WHERE user_id = ?", (g.user["id"],)
    ).fetchone()
    return render_template("profiles/edit.html", profile=profile)