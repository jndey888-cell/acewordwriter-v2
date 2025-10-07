from flask import Flask, request, send_file, jsonify
from docx import Document
import os
import re
from datetime import datetime

app = Flask(__name__)

# Folder to store generated Word files
SAVE_DIR = "generated_docs"
os.makedirs(SAVE_DIR, exist_ok=True)

def safe_filename(name):
    """Convert unsafe characters into a safe file name."""
    return re.sub(r'[^a-zA-Z0-9\-]', '-', name.strip().lower())

@app.route("/")
def home():
    return jsonify({"message": "AceWordWriter v2 is running 🚀"})

@app.route("/create_word", methods=["POST"])
def create_word():
    """Create a Word document with custom title and content."""
    data = request.json
    content = data.get("content", "")
    title = data.get("title", "untitled-document")

    # Make a safe file name
    safe_name = safe_filename(title)

    # Add timestamp to avoid overwriting old docs
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    filename = f"{safe_name}-{timestamp}.docx"
    file_path = os.path.join(SAVE_DIR, filename)

    # Create Word document
    doc = Document()
    doc.add_heading(title, 0)
    doc.add_paragraph(content)
    doc.save(file_path)

    # Create dynamic download link
    download_url = f"https://acewordwriter-v2.onrender.com/download_word_{safe_name}-{timestamp}"
    
    return jsonify({
        "message": "✅ Word file created successfully!",
        "download_url": download_url
    })

@app.route("/download_word_<name>", methods=["GET"])
def download_word(name):
    """Download a specific Word document."""
    file_path = os.path.join(SAVE_DIR, f"{name}.docx")
    if not os.path.exists(file_path):
        return jsonify({"error": "❌ File not found"}), 404
    return send_file(file_path, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

