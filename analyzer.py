#analyzer.py -- analysis logic for the cli data analyzer tool



def analyze_numbers(numbers):
    if not numbers:
        return {"total": 0, "count": 0, "average": 0, "min": "None", "max": "None"}

    total = sum(numbers)
    count = len(numbers)
    average = total / count
    minimum = min(numbers)
    maximum = max(numbers)

    return {
        "total": total,
        "count": count,
        "average": average,
        "min": minimum,
        "max": maximum
    }

def print_analysis(results):
    if results:
        print("\nAnalysis Results:")
        print(f"Total: {results['total']}")
        print(f"Count: {results['count']}")
        print(f"Average: {results['average']}")
        print(f"Minimum: {results['min']}")
        print(f"Maximum: {results['max']}")
    else:
        print("No numbers to analyze.")

def save_report(results, filename="report.txt"):
    if results:
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(filename, "w") as f:
            f.write(f"Analysis Report - {timestamp}\n")
            f.write("----------------------------\n")
            f.write(f"Total: {results['total']}\n")
            f.write(f"Count: {results['count']}\n")
            f.write(f"Average: {results['average']}\n")
            f.write(f"Minimum: {results['min']}\n")
            f.write(f"Maximum: {results['max']}\n")
        print(f"Report saved to {filename}")
    else:
        print("No analysis results to save.")