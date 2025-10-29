from flask import Flask, render_template, request, jsonify
import pickle
from sklearn.preprocessing import StandardScaler

application = Flask(__name__)
app = application  # For compatibility with certain deployment platforms

# Load the regression model and scaler
model = pickle.load(open("model/Ridge_linear_regression_model.pkl", "rb"))
scaler = pickle.load(open("model/scaler.pkl", "rb"))

@app.route("/", methods=["POST", "GET"])
def predict():
    if request.method == "POST":
        # Check if the request contains JSON data
        if request.is_json:
            data = request.get_json()
            Temperature = float(data["Temperature"])
            RH = float(data["RH"])
            Ws = float(data["Ws"])
            Rain = float(data["Rain"])
            FFMC = float(data["FFMC"])
            DMC = float(data["DMC"])
            ISI = float(data["ISI"])
            Region = data["Region"]
            Classes = data["Classes"]
        else:
            # Fallback to form data for backwards compatibility
            Temperature = float(request.form["Temperature"])
            RH = float(request.form["RH"])
            Ws = float(request.form["Ws"])
            Rain = float(request.form["Rain"])
            FFMC = float(request.form["FFMC"])
            DMC = float(request.form["DMC"])
            ISI = float(request.form["ISI"])
            Region = request.form["Region"]
            Classes = request.form["Classes"]

        scaled_data = scaler.transform(
            [[Temperature, RH, Ws, Rain, FFMC, DMC, ISI, Classes, Region]]
        )
        prediction = model.predict(scaled_data)
        output = round(prediction[0], 2)

        # Return JSON response if request was JSON
        if request.is_json:
            return jsonify({
                "prediction": output,
                "fwi": output,
                "message": f"Predicted Area Affected by Forest Fire: {output} hectares"
            })
        else:
            # Return HTML template for form submissions
            return render_template("home.html", prediction_text=f"Predicted Area Affected by Forest Fire: {output} hectares")
    else:
        return render_template("home.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)