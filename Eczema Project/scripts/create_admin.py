import os
from getpass import getpass
from dotenv import load_dotenv

load_dotenv()

from app import create_app, db
from app.models import User

app = create_app()

with app.app_context():
    username = os.environ.get("ADMIN_USERNAME") or input("Admin username: ").strip()
    if User.query.filter_by(username=username).first():
        print("User already exists.")
        raise SystemExit(0)
    password = getpass("Admin password: ")
    confirm = getpass("Confirm password: ")
    if password != confirm:
        print("Passwords do not match.")
        raise SystemExit(1)
    u = User(username=username)
    u.set_password(password)
    db.session.add(u)
    db.session.commit()
    print(f"Admin '{username}' created.")
