from flask import Flask, render_template, request
from utils.feature_extraction import extract_features
from PIL import Image
import os

print("App is starting...")

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    before_name = None
    after_name = None

    if request.method == "POST":
        before_file = request.files.get('before')
        after_file = request.files.get('after')

        if before_file and after_file:
            before_path = os.path.join(UPLOAD_FOLDER, before_file.filename)
            after_path = os.path.join(UPLOAD_FOLDER, after_file.filename)

            before_file.save(before_path)
            after_file.save(after_path)

            before_img = Image.open(before_path).convert("RGB")
            after_img = Image.open(after_path).convert("RGB")

            before_feat = extract_features(before_img)
            after_feat = extract_features(after_img)

            diff = (before_feat - after_feat).abs().sum().item()

            if diff > 50:
                prediction = "Change Detected"
            else:
                prediction = "No Change"

            # ✅ store filenames safely
            before_name = before_file.filename
            after_name = after_file.filename

    return render_template("index.html",
                           prediction=prediction,
                           before=before_name,
                           after=after_name)
if __name__ == "__main__":
    app.run(debug=True)