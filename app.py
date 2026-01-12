from flask import Flask,render_template,request
from analyzer import analyze_numbers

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

if __name__ == "__main__":
    app.run(debug=True)