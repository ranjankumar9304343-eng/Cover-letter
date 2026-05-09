from flask import Flask, request, send_file, jsonify
from flask import render_template
from flask_cors import CORS
import zipfile
import os

from resume_generator import create_resume
from cover_letter_generator import create_cover_letter

app = Flask(__name__, static_folder="static", template_folder="templates")
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    try:
        data = request.json

        if not data:
            return jsonify({"error": "No data received"}), 400

        os.makedirs("generated", exist_ok=True)

        resume_path = "generated/Resume.pdf"
        cover_path = "generated/Cover_Letter.pdf"

        create_resume(data, resume_path)
        create_cover_letter(data, cover_path)

        zip_filename = f"generated/{data['name']}_output.zip"

        with zipfile.ZipFile(zip_filename, 'w') as zipf:
            zipf.write(resume_path)
            zipf.write(cover_path)

        return send_file(zip_filename, as_attachment=True)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)