from flask import Flask, request, jsonify
import os
from color_analyzer import extract_colors

# create flask app
app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# home route
@app.route("/")
def home():
    return "Creative AI Platform Backend Running"


# analyze route
@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files["image"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    colors = extract_colors(path)

    return jsonify({"palette": colors})


if __name__ == "__main__":
    app.run(debug=True)