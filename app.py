from flask import Flask, jsonify,render_template,request
from analyzer import analyze_numbers
from external_api import fetch_hourly_temperature
from weather_analysis import analyze_time_series


app = Flask(__name__)

@app.route('/')
def index():
    a = "Frieda"
    return render_template('index.html', name=a)

@app.route('/analyze', methods=['POST', 'GET'])
def analyze():
    request_data = request.form.get('numbers', '')
    error_message = ''
    print(request_data)
    if request_data:
        try:
            numbers = [float(num) for num in request_data.replace(',', ' ').split()]
            results = analyze_numbers(numbers)
            return render_template("results.html", results=results)
        except ValueError:
            error_message = "Error: Please enter valid numbers."
            return render_template("index.html", error=error_message)
    return render_template("index.html",error="No input yet")

@app.route('/test-weather')
def test_weather():
    name = "Frieda"
    lat = 40.7128
    lon = -74.0060
    times, temperatures = fetch_hourly_temperature(lat, lon)

    # return "Weather data fetched. Check console for output."
    return render_template("weather_analysis_results.html", lat=lat, lon=lon, times=times, temperatures=temperatures, name=name)

@app.route('/analyze-weather', methods=['GET', 'POST'])
def analyze_weather():
  #latitude = request.args.get('lat', type=float)
  #longitude = request.args.get('lon', type=float) 
    name = "Frieda"
    lat = request.form.get('latitude', type=float)
    lon = request.form.get('longitude', type=float)

    times, temperatures = fetch_hourly_temperature(lat, lon)
    results = analyze_time_series(times, temperatures)
    print(results)
    return render_template("weather_analysis_results.html", lat=lat, lon=lon, times=times, temperatures=temperatures, name=name, results=results)

@app.route('/location_input')
def location_input():
    name = "Frieda"
    return render_template("weather_input.html", name=name) 

if __name__ == "__main__":
    app.run(debug=True)