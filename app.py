# from flask import Flask, render_template, request
# import os
# from predict import predict_disease

# app = Flask(__name__)
# UPLOAD_FOLDER = "static/uploads"
# app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# @app.route("/", methods=["GET", "POST"])
# def index():
#     result = None

#     if request.method == "POST":
#         file = request.files["image"]
#         path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
#         file.save(path)

#         crop, disease, conf, sev, area, sol = predict_disease(path)

#         result = {
#         "crop": crop,
#         "disease": disease,
#         "confidence": round(conf * 100, 2),
#         "severity": sev,
#         "affected_area": round(area, 2),
#         "solution": sol
#     }

#     return render_template("index.html", result=result)

# if __name__ == "__main__":
#     app.run(debug=True)
from flask import Flask, render_template, request
import os
from predict import predict_disease

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def index():

    result = None

    if request.method == "POST":

        file = request.files["image"]

        path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(path)

        
        crop, disease, conf, sev, area, sol, top_preds = predict_disease(path)

        # result = {
        #     "crop": crop,
        #     "disease": disease,
        #     "confidence": round(conf * 100, 2),
        #     "severity": sev,
        #     "affected_area": round(area, 2),
        #     "solution": sol
        # }
        result = {
            "crop": crop,
            "disease": disease,
            "confidence": round(conf * 100, 2),
            "severity": sev,
            "affected_area": round(area, 2),
            "solution": sol,
            # "image_path": path.replace("\\", "/"),
            "image_path": "/" + path.replace("\\", "/"),
            "top_predictions": top_preds
            # "image_path": path
            
        }

    return render_template(
        "index.html",
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)