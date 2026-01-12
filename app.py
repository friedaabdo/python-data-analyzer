from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/')
def index():
    a = "Frieda"
    return render_template('index.html', name=a)

@app.route('/analyze', methods=['POST', 'GET'])
def analyze():
    request_data = request.form.get('numbers', '')
    print(request_data)
    if request_data:
        try:
            numbers = [float(num) for num in request_data.replace(',', ' ').split()]
            total = sum(numbers)
            count = len(numbers)
            average = total / count if count > 0 else 0
            minimum = min(numbers) if numbers else 'None'
            maximum = max(numbers) if numbers else 'None'

            request_data = {
                'total': total,
                'count': count,
                'average': average,
                'min': minimum,
                'max': maximum
            }
        except ValueError:
            request_data = "Error: Please enter valid numbers."
    return render_template("results.html", results=request_data)

if __name__ == "__main__":
    app.run(debug=True)