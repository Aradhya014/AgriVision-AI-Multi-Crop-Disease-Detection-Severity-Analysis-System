def get_solution(disease, severity):

    solutions = {

        # ---------------- TOMATO ---------------- #

        "Tomato_healthy": {
            "Mild": "Crop is healthy. Maintain proper irrigation and fertilization.",
            "Moderate": "Crop is healthy. Continue regular monitoring.",
            "Severe": "Crop is healthy. No action required."
        },

        "Tomato_Early_blight": {
            "Mild": "Remove infected leaves and improve air circulation.",
            "Moderate": "Apply copper-based fungicide weekly.",
            "Severe": "Use recommended fungicide and practice crop rotation."
        },

        "Tomato_Late_blight": {
            "Mild": "Avoid overhead watering and remove infected leaves.",
            "Moderate": "Apply chlorothalonil-based fungicide.",
            "Severe": "Remove infected plants to prevent spread."
        },

        "Tomato_Leaf_Mold": {
            "Mild": "Reduce humidity and remove affected leaves.",
            "Moderate": "Apply sulfur spray.",
            "Severe": "Use systemic fungicide and improve ventilation."
        },

        "Tomato_Septoria_leaf_spot": {
            "Mild": "Prune infected leaves and apply mulch.",
            "Moderate": "Apply fungicide regularly.",
            "Severe": "Remove infected plants and disinfect tools."
        },

        "Tomato_Bacterial_spot": {
            "Mild": "Remove infected leaves and avoid leaf wetness.",
            "Moderate": "Apply copper-based bactericide.",
            "Severe": "Remove severely infected plants."
        },

        "Tomato_Target_Spot": {
            "Mild": "Improve airflow and reduce humidity.",
            "Moderate": "Apply fungicide spray.",
            "Severe": "Remove affected plants and rotate crops."
        },

        "Tomato_Spider_mites_Two_spotted_spider_mite": {
            "Mild": "Spray water on leaves to reduce mites.",
            "Moderate": "Use neem oil or insecticidal soap.",
            "Severe": "Apply recommended miticide."
        },

        "Tomato_Tomato_mosaic_virus": {
            "Mild": "Remove infected leaves immediately.",
            "Moderate": "Disinfect tools and avoid plant handling.",
            "Severe": "Remove infected plants completely."
        },

        "Tomato_Tomato_YellowLeaf_Curl_Virus": {
            "Mild": "Control whiteflies and remove infected leaves.",
            "Moderate": "Use insecticide to control vector insects.",
            "Severe": "Remove infected plants and use resistant varieties."
        },

        # ---------------- POTATO ---------------- #

        "Potato_healthy": {
            "Mild": "Crop is healthy. Maintain soil nutrients.",
            "Moderate": "Crop is healthy. Continue monitoring.",
            "Severe": "Crop is healthy."
        },

        "Potato_Early_blight": {
            "Mild": "Remove infected leaves.",
            "Moderate": "Apply fungicide weekly.",
            "Severe": "Use crop rotation and fungicide treatment."
        },

        "Potato_Late_blight": {
            "Mild": "Improve drainage and airflow.",
            "Moderate": "Apply protective fungicide.",
            "Severe": "Destroy infected plants immediately."
        },

        # ---------------- PEPPER ---------------- #

        "Pepper_bell_healthy": {
            "Mild": "Crop is healthy. Maintain proper watering.",
            "Moderate": "Crop is healthy.",
            "Severe": "Crop is healthy."
        },

        "Pepper_bell_Bacterial_spot": {
            "Mild": "Remove infected leaves.",
            "Moderate": "Apply copper-based spray.",
            "Severe": "Remove severely infected plants."
        }
    }

    return solutions.get(disease, {}).get(
        severity,
        "Consult an agricultural expert for proper diagnosis."
    )
