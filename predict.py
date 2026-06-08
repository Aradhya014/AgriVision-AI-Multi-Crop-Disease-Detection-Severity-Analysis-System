import tensorflow as tf
import numpy as np
import cv2
import os
from severity_detection import calculate_severity
from solutions import get_solution
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

# model = tf.keras.models.load_model("crop_disease_model.h5")
# model = tf.keras.models.load_model(
#     "model/crop_disease_model.h5"
# )

# model = tf.keras.models.load_model(
#     "model/crop_disease_model.h5",
#     compile=False
# )

# model = tf.keras.models.load_model(
#     "model/crop_disease_model.keras",
#     compile=False
# )

from model_builder import build_model

model = build_model()

model.load_weights(
    "model/crop_weights.weights.h5"
)
# class_names = sorted(os.listdir("dataset/train"))
class_names = [
    'Pepper__bell___Bacterial_spot',
    'Pepper__bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Tomato_Bacterial_spot',
    'Tomato_Early_blight',
    'Tomato_Late_blight',
    'Tomato_Leaf_Mold',
    'Tomato_Septoria_leaf_spot',
    'Tomato_healthy'
]


# def predict_disease(image_path):
#     img = cv2.imread(image_path)
#     img = cv2.resize(img, (224,224))
#     img = img / 255.0
#     img = np.expand_dims(img, axis=0)

#     pred = model.predict(img)
#     idx = np.argmax(pred)
#     confidence = np.max(pred)

#     full_class = class_names[idx]
#     #crop, disease = full_class.split("___")
#     # parts = full_class.split("_", 1)
#     # crop = parts[0]
#     # disease = parts[1] if len(parts) > 1 else "Unknown"
    
#     if "_" in full_class:
#         crop = full_class.split("_")[0]
#         disease = full_class.replace(crop + "_", "")
#     else:
#         crop = full_class
#         disease = "Unknown"


#     severity, area = calculate_severity(image_path)
#     solution = get_solution(full_class, severity)

#     return crop, disease, confidence, severity, area, solution

# def predict_disease(image_path):
#     img = cv2.imread(image_path)
#     img = cv2.resize(img, (224,224))
#     img = img / 255.0
#     img = np.expand_dims(img, axis=0)

#     pred = model.predict(img)

#     print("Raw prediction array:", pred)

#     idx = np.argmax(pred)
#     confidence = np.max(pred)

#     print("Predicted index:", idx)
#     print("Confidence:", confidence)

#     full_class = class_names[idx]
    
    
def predict_disease(image_path):

    img = cv2.imread(image_path)

    img = cv2.resize(img, (224,224))

    # img = img / 255.0
    
    img = preprocess_input(img.astype(np.float32))

    img = np.expand_dims(img, axis=0)

    pred = model.predict(img, verbose=0)
    top_indices = np.argsort(pred[0])[-3:][::-1]

    top_predictions = []

    for idx in top_indices:
        top_predictions.append({
            "disease": class_names[idx],
            "confidence": round(float(pred[0][idx]) * 100, 2)
        })

    idx = np.argmax(pred)

    confidence = float(np.max(pred))

    full_class = class_names[idx]

    print("Predicted Class:", full_class)
    print("Confidence:", confidence)

    # Extract crop and disease

    if "___" in full_class:
        crop, disease = full_class.split("___", 1)

    elif "_" in full_class:
        crop = full_class.split("_")[0]
        disease = full_class.replace(crop + "_", "")

    else:
        crop = full_class
        disease = "Unknown"

    severity, area = calculate_severity(image_path)

    solution = get_solution(full_class, severity)

    # return (
    #     crop,
    #     disease,
    #     confidence,
    #     severity,
    #     area,
    #     solution
    # )
    return (
    crop,
    disease,
    confidence,
    severity,
    area,
    solution,
    top_predictions
)

# import os

# for folder in sorted(os.listdir("dataset/train")):
#     path = os.path.join("dataset/train", folder)
#     print(folder, len(os.listdir(path)))


