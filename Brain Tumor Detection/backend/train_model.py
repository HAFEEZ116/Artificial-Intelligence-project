import json
from pathlib import Path

import numpy as np
from sklearn.model_selection import train_test_split
from tensorflow import keras
from tensorflow.keras import layers


DATA_DIR = Path(
    r"C:\Users\DELL\.cache\kagglehub\datasets\navoneel"
    r"\brain-mri-images-for-brain-tumor-detection\versions\1"
)
OUTPUT_MODEL = Path(__file__).resolve().parent / "mri_classifier.h5"
OUTPUT_METRICS = Path(__file__).resolve().parent / "model_metrics.json"
IMAGE_SIZE = (224, 224)


def load_images():
    samples = []
    labels = []
    class_folders = {"no": 0, "yes": 1}

    for folder_name, label in class_folders.items():
        folder = DATA_DIR / folder_name
        for image_path in folder.glob("*"):
            if image_path.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
                continue
            samples.append(str(image_path))
            labels.append(label)

    return np.array(samples), np.array(labels)


def make_dataset(paths, labels, training=False):
    augmentation = keras.Sequential(
        [
            layers.RandomFlip("horizontal"),
            layers.RandomRotation(0.08),
            layers.RandomZoom(0.10),
        ]
    )

    def load_image(path, label):
        image_bytes = tf.io.read_file(path)
        image = tf.image.decode_image(image_bytes, channels=3, expand_animations=False)
        image = tf.image.resize(image, IMAGE_SIZE)
        image = tf.cast(image, tf.float32) / 255.0
        if training:
            image = augmentation(image)
        return image, tf.one_hot(label, depth=2)

    dataset = tf.data.Dataset.from_tensor_slices((paths, labels))
    if training:
        dataset = dataset.shuffle(len(paths), reshuffle_each_iteration=True)
    dataset = dataset.map(load_image, num_parallel_calls=tf.data.AUTOTUNE)
    dataset = dataset.batch(16).prefetch(tf.data.AUTOTUNE)
    return dataset


if __name__ == "__main__":
    import tensorflow as tf

    paths, labels = load_images()
    if len(paths) < 100:
        raise RuntimeError(f"Dataset is incomplete; found only {len(paths)} images")

    train_paths, test_paths, train_labels, test_labels = train_test_split(
        paths, labels, test_size=0.20, random_state=42, stratify=labels
    )
    train_dataset = make_dataset(train_paths, train_labels, training=True)
    test_dataset = make_dataset(test_paths, test_labels)

    base_model = keras.applications.MobileNetV2(
        include_top=False,
        weights="imagenet",
        input_shape=(224, 224, 3),
    )
    base_model.trainable = False
    model = keras.Sequential(
        [
            keras.Input(shape=(224, 224, 3)),
            base_model,
            layers.GlobalAveragePooling2D(),
            layers.Dense(64, activation="relu"),
            layers.Dropout(0.40),
            layers.Dense(2, activation="softmax"),
        ]
    )
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=1e-4),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    history = model.fit(
        train_dataset,
        validation_data=test_dataset,
        epochs=12,
        verbose=1,
        callbacks=[
            keras.callbacks.EarlyStopping(
                monitor="val_accuracy", patience=5, restore_best_weights=True
            )
        ],
    )
    loss, accuracy = model.evaluate(test_dataset, verbose=0)
    model.save(OUTPUT_MODEL)
    OUTPUT_METRICS.write_text(
        json.dumps({"validation_accuracy": float(accuracy)}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"VALIDATION_ACCURACY={accuracy:.4f}")
    print(f"MODEL_SAVED={OUTPUT_MODEL}")
