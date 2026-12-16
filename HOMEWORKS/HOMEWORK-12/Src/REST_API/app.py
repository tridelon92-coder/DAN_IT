
import csv
from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)

# Шлях до CSV-файлу
CSV_FILE = Path(__file__).resolve().parent / "students.csv"

# Поля студента
FIELDS = ["id", "first_name", "last_name", "age"]


# Читання студентів із CSV-файлу
def read_students():
    if not CSV_FILE.exists():
        return []

    with open(CSV_FILE, "r", encoding="utf-8", newline="") as file:
        students = list(csv.DictReader(file))

    for student in students:
        student["id"] = int(student["id"])
        student["age"] = int(student["age"])

    return students


# Запис студентів у CSV-файл
def write_students(students):
    with open(CSV_FILE, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


# Пошук студента за ID
def find_student(students, student_id):
    return next(
        (student for student in students if student["id"] == student_id),
        None
    )


# Формування повідомлення про помилку
def error(message, status=400):
    return jsonify({"error": message}), status


# Перевірка отриманих JSON-даних
def validate_data(data, required_fields):
    if not isinstance(data, dict) or not data:
        return "Request body must contain JSON fields"

    unknown_fields = set(data) - set(required_fields)

    if unknown_fields:
        return f"Unknown fields: {', '.join(sorted(unknown_fields))}"

    missing_fields = set(required_fields) - set(data)

    if missing_fields:
        return f"Missing fields: {', '.join(sorted(missing_fields))}"

    for field in ("first_name", "last_name"):
        if field in data:
            if not isinstance(data[field], str) or not data[field].strip():
                return f"{field} must be a non-empty string"

    if "age" in data:
        if type(data["age"]) is not int or data["age"] <= 0:
            return "Age must be a positive integer"

    return None


# GET: отримання всіх студентів або пошук за прізвищем
@app.route("/students", methods=["GET"])
def get_students():
    students = read_students()
    last_name = request.args.get("last_name")

    if last_name is not None:
        result = [
            student for student in students
            if student["last_name"].casefold() == last_name.casefold()
        ]

        if not result:
            return error("Students not found", 404)

        return jsonify(result), 200

    return jsonify(students), 200


# GET: отримання студента за ID
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = find_student(read_students(), student_id)

    if student is None:
        return error("Student not found", 404)

    return jsonify(student), 200


# POST: створення нового студента
@app.route("/students", methods=["POST"])
def create_student():
    data = request.get_json(silent=True)

    validation_error = validate_data(
        data, ["first_name", "last_name", "age"]
    )

    if validation_error:
        return error(validation_error)

    students = read_students()

    # Автоматична генерація ID
    new_id = max(
        (student["id"] for student in students),
        default=0
    ) + 1

    student = {
        "id": new_id,
        "first_name": data["first_name"].strip(),
        "last_name": data["last_name"].strip(),
        "age": data["age"]
    }

    students.append(student)
    write_students(students)

    return jsonify(student), 201


# PUT: повне оновлення інформації про студента
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    students = read_students()
    student = find_student(students, student_id)

    if student is None:
        return error("Student not found", 404)

    data = request.get_json(silent=True)

    validation_error = validate_data(
        data, ["first_name", "last_name", "age"]
    )

    if validation_error:
        return error(validation_error)

    student["first_name"] = data["first_name"].strip()
    student["last_name"] = data["last_name"].strip()
    student["age"] = data["age"]

    write_students(students)

    return jsonify(student), 200


# PATCH: оновлення віку студента
@app.route("/students/<int:student_id>", methods=["PATCH"])
def update_age(student_id):
    students = read_students()
    student = find_student(students, student_id)

    if student is None:
        return error("Student not found", 404)

    data = request.get_json(silent=True)

    validation_error = validate_data(data, ["age"])

    if validation_error:
        return error(validation_error)

    student["age"] = data["age"]

    write_students(students)

    return jsonify(student), 200


# DELETE: видалення студента
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    students = read_students()
    student = find_student(students, student_id)

    if student is None:
        return error("Student not found", 404)

    students.remove(student)
    write_students(students)

    return jsonify({
        "message": "Student successfully deleted",
        "id": student_id
    }), 200


# Запуск Flask-сервера
if __name__ == "__main__":
    if not CSV_FILE.exists() or CSV_FILE.stat().st_size == 0:
        write_students([])

    app.run(host="127.0.0.1", port=5000, debug=False)
