
from flask import Flask, render_template, request, send_from_directory
import tensorflow as tf
import numpy as np
from PIL import Image
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

MODELS = {
    "ANN": tf.keras.models.load_model("results/road_damage_ann.keras"),
    "CNN": tf.keras.models.load_model("results/road_damage_cnn.keras")
}

CLASS_NAMES = ["Crack", "Pothole", "Surface Erosion"]

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024


@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        try:
            if "road_image" not in request.files:
                raise ValueError("Please select an image.")

            file = request.files["road_image"]

            if file.filename == "":
                raise ValueError("Please select an image.")

            selected_model = request.form.get("model", "CNN")

            if selected_model not in MODELS:
                raise ValueError("Invalid model selected.")

            filename = secure_filename(file.filename)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)

            image = Image.open(filepath).convert("RGB")
            image = image.resize((64, 64))

            image_array = np.array(image, dtype=np.float32)

            if selected_model == "ANN":
                image_array = image_array / 255.0

            image_array = np.expand_dims(image_array, axis=0)

            model = MODELS[selected_model]
            predictions = model.predict(image_array, verbose=0)[0]

            predicted_index = int(np.argmax(predictions))
            predicted_class = CLASS_NAMES[predicted_index]

            probabilities = [
                {
                    "name": CLASS_NAMES[i],
                    "percent": round(float(predictions[i]) * 100, 2)
                }
                for i in range(len(CLASS_NAMES))
            ]

            return render_template(
                "index.html",
                prediction=predicted_class,
                probabilities=probabilities,
                uploaded_image=filename,
                error=None,
                status_message=f"{selected_model} analysis completed successfully.",
                selected_model=selected_model
            )

        except Exception as e:
            return render_template(
                "index.html",
                prediction=None,
                probabilities=[],
                uploaded_image=None,
                error=str(e),
                status_message="Please try again.",
                selected_model=request.form.get("model", "CNN")
            )

    return render_template(
        "index.html",
        prediction=None,
        probabilities=[],
        uploaded_image=None,
        error=None,
        status_message="",
        selected_model="CNN"
    )


if __name__ == "__main__":
    app.run(debug=False)
