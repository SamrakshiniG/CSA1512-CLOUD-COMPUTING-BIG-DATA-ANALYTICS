from flask import Flask, jsonify

app = Flask(__name__)

# Sample data for demonstration only
RESULTS = {
    "192511172": {"name": "Samrakshini G", "course": "CSA15", "grade": "A", "status": "Pass"}
}


@app.get("/")
def home():
    return jsonify(service="University Result API", status="running")


@app.get("/api/results/<reg_no>")
def get_result(reg_no):
    record = RESULTS.get(reg_no)
    if record is None:
        return jsonify(error="Student not found"), 404
    return jsonify(register_number=reg_no, **record)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
