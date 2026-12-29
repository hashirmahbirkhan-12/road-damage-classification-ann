# RoadGuard AI – Multi-Class Road Surface Damage Classification

## Project Overview

RoadGuard AI is a deep learning-based road damage classification system developed using Artificial Neural Networks (ANN) and Convolutional Neural Networks (CNN).

The system identifies three types of road surface damage from uploaded images through an interactive Flask web application.

## Damage Categories

- Crack
- Pothole
- Surface Erosion

## Dataset

The Multiclass Road Surface Damage Classification dataset contains 1,530 images.

| Category | Images |
|---|---:|
| Crack | 478 |
| Pothole | 401 |
| Surface Erosion | 651 |
| Total | 1,530 |

### Dataset Distribution

| Dataset | Images |
|---|---:|
| Training | 1,071 |
| Validation | 229 |
| Testing | 230 |

## Artificial Neural Network (ANN)

The ANN model uses fully connected dense layers to classify road surface images.

- Input image size: 64 × 64 × 3
- Dense layers: 512, 256 and 128 neurons
- Batch Normalization
- Dropout regularization
- Adam optimizer
- Softmax output layer
- Test accuracy: 57.39%

## Convolutional Neural Network (CNN)

The CNN model extracts spatial features from road images to improve classification performance.

- Input image size: 64 × 64 × 3
- Data augmentation
- Convolutional layers: 32, 64 and 128 filters
- Max Pooling
- Flatten layer
- Dense layer: 128 neurons
- Dropout: 0.4
- Softmax output layer
- Training epochs: 30
- Batch size: 32
- Test accuracy: 76.52%

## Model Performance Comparison

| Metric | ANN | CNN |
|---|---:|---:|
| Test Accuracy | 57.39% | 76.52% |
| Test Images | 230 | 230 |
| Output Classes | 3 | 3 |

The CNN achieved an improvement of 19.13 percentage points over the ANN on the same test dataset.

## CNN Classification Report

| Class | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| Crack | 0.77 | 0.76 | 0.77 |
| Pothole | 0.88 | 0.70 | 0.78 |
| Surface Erosion | 0.71 | 0.81 | 0.76 |

## CNN Evaluation Results

### Training and Validation Accuracy

![CNN Accuracy](results/cnn_accuracy.png)

### Training and Validation Loss

![CNN Loss](results/cnn_loss.png)

### Confusion Matrix

![CNN Confusion Matrix](results/cnn_confusion_matrix.png)

## RoadGuard AI Web Application

The trained models are integrated into a Flask-based web application.

### Features

- Interactive and responsive user interface
- ANN and CNN model selection
- Road image upload and preview
- Automatic image preprocessing
- Real-time damage classification
- Class confidence scores
- Model accuracy comparison
- Local image processing

## Technologies Used

- Python
- TensorFlow
- Keras
- NumPy
- Scikit-learn
- Matplotlib
- Flask
- Pillow
- HTML
- CSS
- Jupyter Notebook
- Git and GitHub

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/hashirmahbirkhan-12/road-damage-classification-ann.git
cd road-damage-classification-ann
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the Flask application:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

Select an AI model, upload a road surface image, and click Analyze Road Surface to view the classification results.

## Real-World Applications

- Automated road damage detection
- Smart city infrastructure monitoring
- Road maintenance planning
- Transportation safety improvement
- Infrastructure inspection assistance

## Conclusion

This project demonstrates the application of ANN and CNN models to real-world road damage classification. The experimental results show that CNN performs better than ANN on the selected dataset because of its ability to extract spatial image features.

The Flask web application provides an accessible interface for using and comparing both trained models.

## Developer

**Muhammad Hashir Mahbir**

BS Artificial Intelligence

SZABIST Islamabad

Academic Deep Learning Project
