# Brain Tumor MRI Classifier

A deep learning web application that analyses a brain MRI image and classifies it as **Tumor** or **No Tumor**, with a confidence score.

## Overview

Interpreting MRI scans requires time and expertise. This project explores how deep learning can assist with that task by learning visual patterns from brain MRI images.

The model uses **transfer learning** with MobileNetV2, pre-trained on ImageNet, followed by custom classification layers. It is served through a Streamlit interface, so it can be used without writing any code.

## Features

- Upload MRI images in JPG, JPEG or PNG format
- Tumor / no tumor prediction with a confidence score
- Probability display for both classes
- Clean, dark themed interface

## How It Works

1. **Upload:** The user selects an MRI image.
2. **Preprocessing:** The image is converted to RGB, resized to 224 × 224 and scaled to 0–1.
3. **Prediction:** The CNN calculates a probability for each class.
4. **Result:** The application displays the predicted class and confidence.

## Model Performance

The model achieved **90.2% validation accuracy** on a 20% data split. This split was also used for early stopping, so performance on unseen scans may differ.

## Tech Stack

Python, TensorFlow / Keras, Streamlit, OpenCV, NumPy, Pillow, scikit-learn

## Installation

Git LFS is required for the model file.

```bash
git lfs pull
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure

| Path | Description |
|---|---|
| `app.py` | Main application |
| `ui/` | Styling and screen components |
| `backend/` | Prediction, training and saved model |
| `notebooks/` | Experiments with EfficientNetB3 |
| `docs/` | Report and presentation |

## Future Improvements

- Evaluation on a larger, independent set of scans
- Classification of tumor types
- Visual explanation of predictions using Grad-CAM

## Disclaimer

This project is intended for educational and demonstration purposes only. It is not a medical device and must not be used for diagnosis.
