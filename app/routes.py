from flask import Blueprint, render_template, request, redirect, url_for
from .models import Post
from .extensions import db

main = Blueprint("main", __name__)


# ======================
# HOME
# ======================
@main.route("/")
def home():
    posts = Post.query.order_by(Post.date_created.desc()).all()
    return render_template("index.html", posts=posts)


# ======================
# ABOUT
# ======================
@main.route("/about")
def about():
    return render_template("about.html")


# ======================
# CREATE POST
# ======================
@main.route("/create", methods=["GET", "POST"])
def create_post():

    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")

        new_post = Post(title=title, content=content)

        db.session.add(new_post)
        db.session.commit()

        return redirect(url_for("main.home"))

    return render_template("create_post.html")


# ======================
# POST DETAIL  ⭐ FIX
# ======================
@main.route("/post/<int:post_id>")
def post_detail(post_id):

    post = Post.query.get_or_404(post_id)

    return render_template("post_detail.html", post=post)