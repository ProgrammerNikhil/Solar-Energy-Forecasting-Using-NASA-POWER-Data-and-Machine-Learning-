from flask import Flask, request, render_template
import numpy as np
import pickle

app = Flask(__name__)

# Load ML model
model = pickle.load(open("model_try.pkl", "rb"))  

@app.route("/")
def home():
    return render_template("index.html", result=None)

@app.route("/predict", methods=["POST"])
def predict():
    
    YEAR = int(request.form["YEAR"])
    Month = int(request.form["Month"])
    Day = int(request.form["Day"])
    Hour = int(request.form["Hour"])

    Temprature = float(request.form["Temprature"])
    Humidity = float(request.form["Humidity"])
    Wind_speed = float(request.form["Wind_speed"])

    CLRSKY_Surface = float(request.form["CLRSKY_Surface"])
    ALLSKY_Surface = float(request.form["ALLSKY_Surface"])
    Surface_pressure = float(request.form["Surface_pressure"])
    PRECTOTCORR = float(request.form["PRECTOTCORR"])

    Panel_Efficiency = float(request.form["Panel_Efficiency"])
    Panel_Wattage = float(request.form["Panel_Wattage"])
    Panel_Area_m2 = float(request.form["Panel_Area_m2"])
    Temp_Coeff = float(request.form["Temp_Coeff"])

    Performance_Ratio = float(request.form["Performance_Ratio"])
    Inverter_Efficiency = float(request.form["Inverter_Efficiency"])

    Temp_factor = float(request.form["Temp_factor"])

    # Arrange input for prediction
    input_data = np.array([[YEAR, Month, Day, Hour, Temprature, Humidity,
                            Wind_speed, CLRSKY_Surface, ALLSKY_Surface,
                            Surface_pressure, PRECTOTCORR, Panel_Efficiency,
                            Panel_Wattage, Panel_Area_m2, Temp_Coeff,
                            Performance_Ratio, Inverter_Efficiency, Temp_factor]])

    # Make prediction
    prediction = model.predict(input_data)[0]
    prediction = round(prediction, 4)

    return render_template("index.html", result=prediction)

if __name__ == "__main__":
    app.run(debug=True)
