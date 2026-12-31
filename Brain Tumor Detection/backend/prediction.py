import numpy as np
import keras
import cv2


@keras.saving.register_keras_serializable(package="BrainTumor")
def identity_activation(value):
    return value


def mri_classification(img, weights_file):
    cnn_model = keras.models.load_model(weights_file)

    img_rgb = img.convert("RGB")
    img_array = np.array(img_rgb)
    img_resized = cv2.resize(img_array, (224, 224), interpolation=cv2.INTER_AREA)
    img_resized = img_resized.astype(np.float32) / 255.0
    prediction = cnn_model.predict(np.expand_dims(img_resized, axis=0), verbose=0)

    if prediction.shape[-1] == 1:
        tumor_score = float(prediction[0, 0])
        probabilities = np.array([1.0 - tumor_score, tumor_score])
    elif prediction.shape[-1] == 2:
        probabilities = prediction[0]
    else:
        raise ValueError(f"Expected 1 or 2 output classes, got {prediction.shape[-1]}")

    label = int(np.argmax(probabilities))
    return label, float(probabilities[label]), probabilities