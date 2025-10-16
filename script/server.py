from flask import Flask, request, send_from_directory, jsonify
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
SHARED_FOLDER = "./shared"
os.makedirs(SHARED_FOLDER, exist_ok=True)

@app.route("/files", methods=["GET"])
def list_files():
    items = []
    for name in os.listdir(SHARED_FOLDER):
        path = os.path.join(SHARED_FOLDER, name)
        if os.path.isfile(path):
            items.append({"name": name, "size": os.path.getsize(path)})
    return jsonify(items)

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400
    f = request.files["file"]
    if f.filename == "":
        return jsonify({"error": "No selected file"}), 400
    filename = secure_filename(f.filename)
    save_path = os.path.join(SHARED_FOLDER, filename)
    f.save(save_path)
    return jsonify({"status": "ok", "uploaded": filename})

@app.route("/download/<path:filename>", methods=["GET"])
def download_file(filename):
    # Do NOT secure twice here; send_from_directory will handle traversal checks
    return send_from_directory(SHARED_FOLDER, filename, as_attachment=True)

if __name__ == "__main__":
    # Make accessible on LAN. Change port if you want.
    app.run(host="0.0.0.0", port=5000)
