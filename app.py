from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def website():
    return """
    <h1>This is a rent vs buy calculator</h1>
    <form action="/calculate" method="post">
        House value: <input name="value" type="number" step="0.01"><br>
        Monthly rent: <input name="rent" type="number" step="0.01"><br>
        Years to stay: <input name="time" type="number" step="0.1"><br>
        <input type="submit" value="Calculate">
    </form>
    """

@app.route("/calculate", methods=["POST"])
def calculate():
    value = float(request.form["value"])
    rent = float(request.form["rent"])
    time = float(request.form["time"])
    if value > rent * time * 12:
        return f"""
        <h1>Renting is cheaper than buying</h1>
        <p>Total rent: {rent*time*12}<br>
        Buying cost: {value})</p>"""
    else:
        return f"""
        <h1>Buying is cheaper than renting</h1>
        <p>Buying cost: {value}<br>
        Total rent: {rent*time*12}<p>"""
    
if __name__ == "__main__":
    app.run(debug=True)