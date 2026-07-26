from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/proration", methods=["POST"])
def calculate_proration():

    # Read JSON request body
    data = request.get_json()

    # Extract values
    old_price = data["old_price"]
    new_price = data["new_price"]
    days_remaining = data["days_remaining"]
    days_in_actual_month = data["days_in_actual_month"]
    spec = data["spec"]

    # Calculate price difference
    price_difference = new_price - old_price

    # Apply the correct specification
    if spec == "v1":

        charge = price_difference * (
            days_remaining / 30
        )

    elif spec == "v2":

        charge = price_difference * (
            days_remaining / days_in_actual_month
        )

    else:

        return jsonify({
            "error": "Invalid spec"
        }), 400

    # Return JSON response
    return jsonify({
        "charge": charge
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8000
    )