from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def convert_temperature(value, unit):
    unit = unit.lower()

    if unit == "celsius":
        c = value
        f = (value * 9/5) + 32
        k = value + 273.15
    elif unit == "fahrenheit":
        c = (value - 32) * 5/9
        f = value
        k = c + 273.15
    elif unit == "kelvin":
        k = value
        c = value - 273.15
        f = (c * 9/5) + 32
    else:
        return None

    return {
        "celsius": round(c, 2),
        "fahrenheit": round(f, 2),
        "kelvin": round(k, 2)
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/convert", methods=["POST"])
def convert():
    data = request.json
    value = float(data["value"])
    unit = data["unit"]
    
    result = convert_temperature(value, unit)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
