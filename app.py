from flask import Flask, request, render_template_string
import numpy as np
from tensorflow.keras.models import load_model

app = Flask(__name__)

# Load model
model = load_model("diabetes_model.h5")

def encode(val):
    return 1 if val.lower() == "yes" else 0

FIELDS = [
    'polyuria','polydipsia','sudden_weight_loss','weakness',
    'polyphagia','genital_thrush','visual_blurring','itching',
    'irritability','delayed_healing','partial_paresis',
    'muscle_stiffness','alopecia','obesity'
]

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Diabetes Predictor</title>
    <style>
        body {
            margin: 0;
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            color: white;
        }

        .container {
            max-width: 500px;
            margin: 40px auto;
            padding: 30px;
            border-radius: 15px;
            background: rgba(255,255,255,0.08);
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 30px rgba(0,0,0,0.4);
        }

        h2 {
            text-align: center;
            margin-bottom: 20px;
        }

        input, select {
            width: 100%;
            padding: 10px;
            margin: 8px 0;
            border-radius: 8px;
            border: none;
            outline: none;
        }

        label {
            font-size: 14px;
            opacity: 0.9;
        }

        button {
            width: 100%;
            padding: 12px;
            background: #00c9a7;
            border: none;
            color: white;
            font-size: 16px;
            border-radius: 10px;
            cursor: pointer;
            margin-top: 15px;
            transition: 0.3s;
        }

        button:hover {
            background: #00a187;
        }

        .result {
            text-align: center;
            margin-top: 20px;
            font-size: 22px;
            font-weight: bold;
        }

        .footer {
            text-align: center;
            margin-top: 10px;
            font-size: 12px;
            opacity: 0.6;
        }
    </style>
</head>
<body>

<div class="container">
    <h2>🧠 AI Diabetes Predictor</h2>

    <form method="POST">

        <label>Age</label>
        <input type="number" name="age" required>

        <label>Gender</label>
        <select name="gender">
            <option>Male</option>
            <option>Female</option>
        </select>

        {% for field in fields %}
        <label>{{ field.replace('_',' ').title() }}</label>
        <select name="{{field}}">
            <option>Yes</option>
            <option>No</option>
        </select>
        {% endfor %}

        <button type="submit">Predict</button>
    </form>

    {% if prediction %}
        <div class="result">{{ prediction }}</div>
    {% endif %}

    <div class="footer">Powered by ML Model</div>
</div>

</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None

    if request.method == 'POST':
        try:
            age = int(request.form['age'])
            gender = 1 if request.form['gender'] == "Male" else 0

            features = [age, gender]

            for field in FIELDS:
                features.append(encode(request.form[field]))

            X = np.array(features).reshape(1, -1)
            X = X.reshape((X.shape[0], X.shape[1], 1))

            pred = model.predict(X)

            if pred[0][0] > 0.5:
                prediction = "⚠️ High Risk of Diabetes"
            else:
                prediction = "✅ Low Risk of Diabetes"

        except Exception as e:
            prediction = f"Error: {str(e)}"

    return render_template_string(HTML, fields=FIELDS, prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)