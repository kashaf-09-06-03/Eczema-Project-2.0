import json
import os
from flask import current_app
from werkzeug.utils import secure_filename

def allowed_file(filename):
    from flask import current_app
    allowed = current_app.config["ALLOWED_EXTENSIONS"]
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed

def save_upload(file_storage):
    filename = secure_filename(file_storage.filename)
    upload_dir = current_app.config["UPLOAD_FOLDER"]
    os.makedirs(upload_dir, exist_ok=True)
    path = os.path.join(upload_dir, filename)
    file_storage.save(path)
    # return the path relative to 'app/static' for url_for('static', filename=...)
    rel = f"uploads/{filename}"
    return rel

def load_team_data():
    data_path = os.path.join(current_app.root_path, "..", "data", "team.json")
    with open(os.path.normpath(data_path), "r", encoding="utf-8") as f:
        return json.load(f)
