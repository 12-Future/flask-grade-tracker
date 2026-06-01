from flask import Flask, jsonify, request

app = Flask(__name__)

students = {
    "alice": {"grade": 88, "subject": "Math"},
    "bob":   {"grade": 75, "subject": "Physics"},
}

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

@app.route("/students/<name>", methods=["GET"])
def get_student(name):
    student = students.get(name)
    if not student:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student)

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()
    students[data["name"]] = {"grade": data["grade"], "subject": data["subject"]}
    return jsonify({"message": "Student added"}), 201

@app.route("/students/<name>", methods=["DELETE"])
def delete_student(name):
    if name in students:
        del students[name]
        return jsonify({"message": f"{name} deleted"})
    return jsonify({"error": "Not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)