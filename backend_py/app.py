from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

API_KEY = "d621c957581cb6d30eca3e51d5a59671"  # yahan apni OpenWeather key
API_URL = "https://api.openweathermap.org/data/2.5"

app = Flask(__name__)
CORS(app)  # frontend se calls allow

@app.route("/api/weather")
def weather():
    city = request.args.get("city", "Delhi")
    url = f"{API_URL}/weather"
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    r = requests.get(url, params=params)
    return jsonify(r.json()), r.status_code

@app.route("/api/forecast")
def forecast():
    lat = request.args.get("lat")
    lon = request.args.get("lon")
    if not lat or not lon:
        return jsonify({"message": "lat & lon required"}), 400
    url = f"{API_URL}/forecast"
    params = {"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric"}
    r = requests.get(url, params=params)
    return jsonify(r.json()), r.status_code

if __name__ == "__main__":
    app.run(port=5000, debug=True)
