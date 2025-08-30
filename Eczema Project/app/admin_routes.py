import os
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from .models import User, BlogPost, Project
from .utils import allowed_file, save_upload
from . import db

admin_bp = Blueprint("admin", __name__, template_folder="templates")

@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            flash("Logged in.", "success")
            return redirect(url_for("admin.dashboard"))
        flash("Invalid credentials.", "error")
    return render_template("admin_login.html")

@admin_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out.", "success")
    return redirect(url_for("admin.login"))

@admin_bp.route("/")
@login_required
def dashboard():
    posts = BlogPost.query.order_by(BlogPost.created_at.desc()).limit(5).all()
    projects = Project.query.order_by(Project.created_at.desc()).limit(5).all()
    return render_template("admin_dashboard.html", posts=posts, projects=projects)

@admin_bp.route("/new-post", methods=["GET", "POST"])
@login_required
def new_post():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        cover = request.files.get("cover")
        cover_path = None
        if cover and cover.filename and allowed_file(cover.filename):
            cover_path = save_upload(cover)  # saved under static/uploads
        if not title or not content:
            flash("Title and content are required.", "error")
            return redirect(url_for("admin.new_post"))
        post = BlogPost(title=title, content=content, cover_image=cover_path)
        db.session.add(post)
        db.session.commit()
        flash("Blog post published.", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin_new_post.html")

@admin_bp.route("/new-project", methods=["GET", "POST"])
@login_required
def new_project():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        file_ = request.files.get("file")
        if not title or not description or not file_:
            flash("All fields including the file are required.", "error")
            return redirect(url_for("admin.new_project"))
        if not allowed_file(file_.filename):
            flash("File type not allowed.", "error")
            return redirect(url_for("admin.new_project"))
        file_path = save_upload(file_)
        proj = Project(title=title, description=description, file_path=file_path)
        db.session.add(proj)
        db.session.commit()
        flash("Project uploaded.", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin_new_project.html")

@admin_bp.route("/delete-post/<int:post_id>", methods=["POST"])
@login_required
def delete_post(post_id):
    post = BlogPost.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    flash("Post deleted.", "success")
    return redirect(url_for("admin.dashboard"))

@admin_bp.route("/delete-project/<int:project_id>", methods=["POST"])
@login_required
def delete_project(project_id):
    proj = Project.query.get_or_404(project_id)
    db.session.delete(proj)
    db.session.commit()
    flash("Project deleted.", "success")
    return redirect(url_for("admin.dashboard"))
