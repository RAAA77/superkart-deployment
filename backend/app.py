
from flask import Flask, request, jsonify
import pandas as pd
import joblib

# Initialize Flask application
app = Flask(__name__)

# Load serialized model
model = joblib.load("superkart_model.joblib")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "SuperKart Sales Forecast API is running"
    })


# Single prediction endpoint
@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()

        input_df = pd.DataFrame([data])

        prediction = model.predict(input_df)[0]

        return jsonify({
            "prediction": float(prediction)
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400


# Batch prediction endpoint
@app.route("/predictbatch", methods=["POST"])
def predict_batch():

    try:
        file = request.files["file"]

        input_df = pd.read_csv(file)

        predictions = model.predict(input_df)

        input_df["Predicted_Sales"] = predictions

        return jsonify(
            input_df.to_dict(orient="records")
        )

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )
