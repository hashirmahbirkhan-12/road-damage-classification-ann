# RoadGuard AI — Flask Front End for ANN Road Damage Classification

This is a Flask web application designed for the GitHub project:
https://github.com/hashirmahbirkhan-12/road-damage-classification-ann

It uses the existing ANN's three classes: **Crack**, **Pothole**, and **Surface Erosion**.

## Important: the trained model file is not included here

The GitHub repository contains the Jupyter Notebook and result files, but the application needs the trained model file at:

`results/road_damage_ann.keras`

The notebook saves the model with this filename near its final cells. Run the notebook successfully and make sure the saved model is in this Flask project's `results` folder. Do not rename the model to another architecture or substitute an unrelated model.

## Windows setup

1. Install Python compatible with TensorFlow 2.21 (Python 3.11–3.13 is recommended; use the same Python version that worked for your notebook).
2. Extract this ZIP to a simple location, for example `C:\Users\YourName\Desktop\Road_Damage_Classification_Flask`.
3. Copy your trained model from your original notebook project into this folder as:
   `results\road_damage_ann.keras`
4. Open Command Prompt in this project folder.
5. Create and activate a virtual environment:

   ```bat
   py -m venv .venv
   .venv\Scripts\activate
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. Start the web app:

   ```bat
   python app.py
   ```

7. Open this address in Chrome: `http://127.0.0.1:5000`

## If you only have the GitHub repository

1. Open the repository and download the notebook:
   `road_damage_ann_jupyter.ipynb`
2. Download the dataset from the Mendeley link shown in the repository README.
3. Follow the notebook's instructions and run its cells from top to bottom. Training can take time on a CPU.
4. The notebook should save `results/road_damage_ann.keras`. Copy that file into this project's `results` folder.
5. Run the Flask steps above.

Repository: https://github.com/hashirmahbirkhan-12/road-damage-classification-ann  
Dataset: https://data.mendeley.com/datasets/697w4jkr2x

## How predictions work

- The image is opened as RGB.
- It is resized to 64 × 64 pixels.
- Pixel values are divided by 255 to scale them into 0–1.
- The 64 × 64 × 3 array is flattened into 12,288 values, matching the fully connected ANN input.
- The model output scores are displayed for Crack, Pothole and Surface Erosion.

The class order must match the notebook's `class_names`. The original dataset uses folder names in alphabetical order, which is expected to be `Crack`, `Pothole`, `Surface Erosion`. If your notebook prints a different class order, update `CLASS_NAMES` in `app.py` to match it exactly.

## Reported model performance

The project report describes 57.39% test accuracy on 230 unseen images. This is not a guarantee of accuracy on new photos. Output scores are model scores and should not be described as calibrated probabilities.

## Troubleshooting

- **Model file missing:** place `road_damage_ann.keras` inside the `results` folder.
- **TensorFlow import or loading error:** check that the installed Python and TensorFlow versions match the environment used to save the model.
- **Unexpected number of model outputs:** verify that the model is the original three-class ANN.
- **Wrong class labels:** verify the notebook's printed `class_names` and update `CLASS_NAMES`.
- **Upload not accepted:** use JPG/JPEG/PNG/WEBP/BMP and keep the file under 8 MB.

This is a local academic demonstration. It is not a road-safety inspection system.
