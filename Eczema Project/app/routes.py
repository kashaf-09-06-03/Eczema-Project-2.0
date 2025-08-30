from flask import Blueprint, render_template, request, redirect, url_for, flash
from .models import BlogPost, Project
from . import db
from .utils import load_team_data

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    # Home: About us, mission, resources, Instagram, Google Forms
    latest_posts = BlogPost.query.order_by(BlogPost.created_at.desc()).limit(3).all()
    latest_projects = Project.query.order_by(Project.created_at.desc()).limit(3).all()
    return render_template("index.html", latest_posts=latest_posts, latest_projects=latest_projects)

@main_bp.route("/eczema-info")
def eczema_info():
    return render_template("eczema_info.html")

@main_bp.route("/team")
def team():
    team_data = load_team_data()
    return render_template("team.html", team=team_data)

@main_bp.route("/blogs")
def blogs():
    posts = BlogPost.query.order_by(BlogPost.created_at.desc()).all()
    return render_template("blogs.html", posts=posts)

@main_bp.route("/blogs/<int:post_id>")
def blog_detail(post_id):
    post = BlogPost.query.get_or_404(post_id)
    return render_template("blog_detail.html", post=post)

@main_bp.route("/projects")
def projects():
    items = Project.query.order_by(Project.created_at.desc()).all()
    return render_template("projects.html", projects=items)

@main_bp.route("/submit-idea", methods=["GET", "POST"])
def submit_idea():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if not name or not email or not message:
            flash("Please fill in all fields.", "error")
            return redirect(url_for("main.submit_idea"))
        # Store and email
        from . import db, mail
        from .models import Submission
        from flask_mail import Message
        sub = Submission(name=name, email=email, message=message)
        db.session.add(sub)
        db.session.commit()
        try:
            msg = Message(
                subject="New Project Idea Submission",
                recipients=[mail.app.config.get("MAIL_DEFAULT_SENDER")],
                body=f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}",
            )
            mail.send(msg)
            flash("Thanks! Your idea has been sent.", "success")
        except Exception:
            flash("Received your idea. Email failed to send; it was saved in our system.", "warning")
        return redirect(url_for("main.submit_idea"))
    return render_template("submit_idea.html")

@main_bp.route("/search")
def search():
    q = request.args.get("q", "").strip()
    posts = []
    projects = []
    if q:
        like = f"%{q}%"
        posts = BlogPost.query.filter(
            (BlogPost.title.ilike(like)) | (BlogPost.content.ilike(like))
        ).order_by(BlogPost.created_at.desc()).all()
        projects = Project.query.filter(
            (Project.title.ilike(like)) | (Project.description.ilike(like))
        ).order_by(Project.created_at.desc()).all()
    return render_template("search_results.html", q=q, posts=posts, projects=projects)
