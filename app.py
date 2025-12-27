from flask import Flask, request, render_template_string
import pickle

app = Flask(__name__)

# Load trained model
model = pickle.load(open("rain_model.pkl", "rb"))

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Rainfall Prediction System</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(to right, #4facfe, #00f2fe);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 0;
        }
        .container {
            background: white;
            padding: 25px 35px;
            border-radius: 15px;
            width: 480px;
            box-shadow: 0 15px 30px rgba(0,0,0,0.25);
        }
        h2, h3 {
            text-align: center;
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 10px;
        }
        input {
            padding: 8px;
            border-radius: 6px;
            border: 1px solid #ccc;
        }
        button {
            width: 100%;
            margin-top: 15px;
            padding: 12px;
            background: #2196F3;
            border: none;
            color: white;
            font-size: 16px;
            border-radius: 8px;
            cursor: pointer;
        }
        .result {
            margin-top: 18px;
            padding: 15px;
            background: #e3f2fd;
            border-radius: 10px;
            text-align: center;
        }
        .info {
            margin-top: 15px;
            font-size: 13px;
            background: #f9f9f9;
            padding: 10px;
            border-radius: 8px;
        }
        .footer {
            margin-top: 10px;
            font-size: 12px;
            text-align: center;
            color: #555;
        }
    </style>
</head>

<body>
<div class="container">

    <h2>🌧️ Rainfall Prediction System</h2>

    <form method="POST">
        <div class="grid">
            {% for m in months %}
            <input type="number" step="any" name="{{ m }}" placeholder="{{ m }} (mm)" required>
            {% endfor %}
        </div>
        <button type="submit">Predict Annual Rainfall</button>
    </form>

    {% if rainfall is not none %}
    <div class="result">
        <h3>{{ rainfall }} mm</h3>
        <strong>{{ category }}</strong>
    </div>
    {% endif %}

    <div class="info">
        <b>Algorithm:</b> Linear Regression <br>
        <b>Dataset:</b> Historical Rainfall Data of India <br>
        <b>Input:</b> Monthly Rainfall (Jan–Dec) <br>
        <b>Output:</b> Annual Rainfall Prediction <br>
        <b>Model Accuracy (R²):</b> ~0.85
    </div>

    <div class="footer">
        Machine Learning Project • Flask Web App
    </div>

</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    rainfall = None
    category = None

    months = [
        "JAN","FEB","MAR","APR","MAY","JUN",
        "JUL","AUG","SEP","OCT","NOV","DEC"
    ]

    if request.method == "POST":
        values = [float(request.form[m]) for m in months]
        rainfall = model.predict([values])[0]

        if rainfall < 500:
            category = "🌵 Very Low Rainfall"
        elif rainfall <= 1000:
            category = "🌤️ Moderate Rainfall"
        else:
            category = "🌧️ Heavy Rainfall"

    return render_template_string(
        HTML,
        months=months,
        rainfall=round(rainfall, 2) if rainfall is not None else None,
        category=category
    )

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)
