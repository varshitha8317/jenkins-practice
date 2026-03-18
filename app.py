from flask import Flask, jsonify, render_template
import json

app = Flask(__name__)

# Load data
def load_students():
    with open('data/students.json') as f:
        return json.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/students")
def get_students():
    return jsonify(load_students())

@app.route("/api/students/<int:id>")
def get_student(id):
    students = load_students()
    for s in students:
        if s["id"] == id:
            return jsonify(s)
    return {"error": "Student not found"}, 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)