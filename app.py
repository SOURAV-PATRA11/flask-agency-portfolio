import os
from flask import Flask, render_template, request, redirect, url_for, flash, abort
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from config import Config
from extensions import db, login_manager

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.instance_path, exist_ok=True)
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "admin_login"
    login_manager.login_message_category = "info"

    from models import Project, Inquiry, Admin

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(Admin, int(user_id))

    @app.context_processor
    def inject_brand():
        return {"brand_name": app.config["BRAND_NAME"]}

    @app.route("/")
    def home():
        projects = Project.query.filter_by(is_featured=True).order_by(Project.created_at.desc()).limit(3).all()
        return render_template("index.html", projects=projects)

    @app.route("/services")
    def services():
        return render_template("services.html")

    @app.route("/about")
    def about():
        return render_template("about.html")

    @app.route("/portfolio")
    def portfolio():
        projects = Project.query.order_by(Project.created_at.desc()).all()
        return render_template("portfolio.html", projects=projects)

    @app.route("/contact", methods=["GET", "POST"])
    def contact():
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip()
            service = request.form.get("service", "").strip()
            budget = request.form.get("budget", "").strip()
            message = request.form.get("message", "").strip()
            if not all([name, email, message]):
                flash("Please complete your name, email and project details.", "error")
                return render_template("contact.html")
            inquiry = Inquiry(name=name, email=email, service=service, budget=budget, message=message)
            db.session.add(inquiry)
            db.session.commit()
            flash("Thanks! Your project inquiry has been received.", "success")
            return redirect(url_for("contact"))
        return render_template("contact.html")

    @app.route("/admin/login", methods=["GET", "POST"])
    def admin_login():
        if current_user.is_authenticated:
            return redirect(url_for("admin_dashboard"))
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "")
            user = Admin.query.filter_by(username=username).first()
            if user and check_password_hash(user.password_hash, password):
                login_user(user)
                return redirect(url_for("admin_dashboard"))
            flash("Invalid username or password.", "error")
        return render_template("admin/login.html")

    @app.route("/admin/logout")
    @login_required
    def admin_logout():
        logout_user()
        return redirect(url_for("home"))

    @app.route("/admin")
    @login_required
    def admin_dashboard():
        inquiries = Inquiry.query.order_by(Inquiry.created_at.desc()).all()
        projects = Project.query.order_by(Project.created_at.desc()).all()
        return render_template("admin/dashboard.html", inquiries=inquiries, projects=projects)

    @app.route("/admin/projects/new", methods=["GET", "POST"])
    @login_required
    def project_new():
        if request.method == "POST":
            project = Project(
                title=request.form.get("title", "").strip(),
                category=request.form.get("category", "").strip(),
                summary=request.form.get("summary", "").strip(),
                technologies=request.form.get("technologies", "").strip(),
                project_url=request.form.get("project_url", "").strip(),
                is_featured=bool(request.form.get("is_featured"))
            )
            db.session.add(project)
            db.session.commit()
            flash("Project added.", "success")
            return redirect(url_for("admin_dashboard"))
        return render_template("admin/project_form.html", project=None)

    @app.route("/admin/projects/<int:project_id>/edit", methods=["GET", "POST"])
    @login_required
    def project_edit(project_id):
        project = db.get_or_404(Project, project_id)
        if request.method == "POST":
            project.title = request.form.get("title", "").strip()
            project.category = request.form.get("category", "").strip()
            project.summary = request.form.get("summary", "").strip()
            project.technologies = request.form.get("technologies", "").strip()
            project.project_url = request.form.get("project_url", "").strip()
            project.is_featured = bool(request.form.get("is_featured"))
            db.session.commit()
            flash("Project updated.", "success")
            return redirect(url_for("admin_dashboard"))
        return render_template("admin/project_form.html", project=project)

    @app.route("/admin/projects/<int:project_id>/delete", methods=["POST"])
    @login_required
    def project_delete(project_id):
        project = db.get_or_404(Project, project_id)
        db.session.delete(project)
        db.session.commit()
        flash("Project deleted.", "success")
        return redirect(url_for("admin_dashboard"))

    with app.app_context():
        db.create_all()
        if not Admin.query.filter_by(username=app.config["ADMIN_USERNAME"]).first():
            admin = Admin(
                username=app.config["ADMIN_USERNAME"],
                password_hash=generate_password_hash(app.config["ADMIN_PASSWORD"])
            )
            db.session.add(admin)
            db.session.commit()

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
