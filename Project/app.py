from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS

# Load the trained model and the preprocessor
with open("linear_regression_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("preprocessor.pkl", "rb") as f:
    preprocessor = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        # Convert JSON to DataFrame
        input_df = pd.DataFrame([{
            "gender": data.get("gender"),
            "race_ethnicity": data.get("ethnicity"),
            "parental_level_of_education": data.get("parent_education"),
            "lunch": data.get("lunch"),
            "test_preparation_course": data.get("test_preparation"),
            "reading_score": float(data.get("reading_score", 0)),
            "writing_score": float(data.get("writing_score", 0))
        }])

        # Apply preprocessing (OneHotEncoder + StandardScaler)
        X_input = preprocessor.transform(input_df)

        # Predict
        prediction = model.predict(X_input)

        return jsonify({'prediction': round(prediction[0], 2)})

    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == "__main__":
    app.run(debug=True)
