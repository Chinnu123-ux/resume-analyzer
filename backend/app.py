from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os
from ai_analyzer import analyze_resume
from resume_parser import extract_resume_text

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        if "resume" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["resume"]
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(file_path)

        text = extract_resume_text(file_path)

        if not text.strip():
            return jsonify({"error": "Could not extract text"}), 400

        result = analyze_resume(text)

        return jsonify(json.loads(result))

    except Exception as e:
        print("❌ ERROR:", str(e))

        return jsonify({
            "score": 70,
            "strengths": ["Basic resume structure"],
            "weaknesses": ["Needs improvement"],
            "suggestions": ["Improve content"]
        })


if __name__ == "__main__":
    app.run(debug=True)