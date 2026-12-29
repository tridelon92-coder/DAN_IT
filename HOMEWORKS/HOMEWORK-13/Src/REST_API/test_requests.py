
import requests
import json
from pathlib import Path

BASE_URL = "http://127.0.0.1:5000/students"
RESULTS_FILE = Path(__file__).resolve().parent / "results.txt"


# Виконання HTTP-запиту та запис результату
def send_request(method, url, description, data=None, expected=200):
    response = requests.request(
        method,
        url,
        json=data,
        timeout=10
    )

    result = response.json()

    output = (
        f"\n{'=' * 60}\n"
        f"{description}\n"
        f"Method: {method}\n"
        f"URL: {url}\n"
        f"Request body: {data}\n"
        f"Status code: {response.status_code}\n"
        f"Response:\n"
        f"{json.dumps(result, indent=4, ensure_ascii=False)}\n"
        f"Test: {'PASS' if response.status_code == expected else 'FAIL'}\n"
    )

    # Виведення результату в консоль
    print(output)

    # Запис результату у файл
    with open(RESULTS_FILE, "a", encoding="utf-8") as file:
        file.write(output)

    assert response.status_code == expected, (
        f"Expected {expected}, got {response.status_code}"
    )

    return result


def main():
    # Очищення попередніх результатів тестування
    RESULTS_FILE.write_text("", encoding="utf-8")

    # 1. Отримати всіх студентів
    send_request("GET", BASE_URL, "1. Get all students")

    # 2. Створити трьох студентів
    student1 = send_request(
        "POST", BASE_URL, "2.1 Create first student",
        {"first_name": "Ivan", "last_name": "Koval", "age": 20},
        expected=201
    )

    student2 = send_request(
        "POST", BASE_URL, "2.2 Create second student",
        {"first_name": "Olena", "last_name": "Koval", "age": 21},
        expected=201
    )

    student3 = send_request(
        "POST", BASE_URL, "2.3 Create third student",
        {"first_name": "Petro", "last_name": "Shevchenko", "age": 22},
        expected=201
    )

    id1 = student1["id"]
    id2 = student2["id"]
    id3 = student3["id"]

    # 3. Отримати всіх студентів
    send_request("GET", BASE_URL, "3. Get all students")

    # 4. Оновити вік другого студента
    send_request(
        "PATCH", f"{BASE_URL}/{id2}",
        "4. Update second student age",
        {"age": 25}
    )

    # 5. Отримати другого студента
    send_request(
        "GET", f"{BASE_URL}/{id2}",
        "5. Get second student"
    )

    # 6. Повністю оновити третього студента
    send_request(
        "PUT", f"{BASE_URL}/{id3}",
        "6. Update third student",
        {"first_name": "Andrii", "last_name": "Bondar", "age": 24}
    )

    # 7. Отримати третього студента
    send_request(
        "GET", f"{BASE_URL}/{id3}",
        "7. Get third student"
    )

    # 8. Отримати всіх студентів
    send_request("GET", BASE_URL, "8. Get all students")

    # 9. Видалити першого студента
    send_request(
        "DELETE", f"{BASE_URL}/{id1}",
        "9. Delete first student"
    )

    # 10. Отримати всіх студентів
    send_request("GET", BASE_URL, "10. Get all students")

    # Додаткові перевірки
    send_request(
        "GET", f"{BASE_URL}?last_name=Koval",
        "11. Search by last name"
    )

    send_request(
        "GET", f"{BASE_URL}/{id1}",
        "12. Get deleted student",
        expected=404
    )

    send_request(
        "GET", f"{BASE_URL}?last_name=UnknownSurname",
        "13. Search unknown last name",
        expected=404
    )

    send_request(
        "POST", BASE_URL,
        "14. POST with empty body",
        {}, expected=400
    )

    send_request(
        "POST", BASE_URL,
        "15. POST with missing fields",
        {"first_name": "Test"}, expected=400
    )

    send_request(
        "POST", BASE_URL,
        "16. POST with unknown field",
        {
            "first_name": "Test",
            "last_name": "Test",
            "age": 20,
            "email": "test@example.com"
        },
        expected=400
    )

    send_request(
        "PUT", f"{BASE_URL}/{id2}",
        "17. PUT with missing fields",
        {"age": 30}, expected=400
    )

    send_request(
        "PUT", f"{BASE_URL}/{id2}",
        "18. PUT with empty body",
        {}, expected=400
    )

    send_request(
        "PUT", f"{BASE_URL}/{id2}",
        "19. PUT with unknown field",
        {"email": "test@example.com"}, expected=400
    )

    send_request(
        "PATCH", f"{BASE_URL}/{id2}",
        "20. PATCH with unknown field",
        {"first_name": "Test"}, expected=400
    )

    send_request(
        "PATCH", f"{BASE_URL}/{id2}",
        "21. PATCH with empty body",
        {}, expected=400
    )

    send_request(
        "PUT", f"{BASE_URL}/{id1}",
        "22. PUT with unknown ID",
        {"first_name": "Test", "last_name": "Test", "age": 20},
        expected=404
    )

    send_request(
        "PATCH", f"{BASE_URL}/{id1}",
        "23. PATCH with unknown ID",
        {"age": 30}, expected=404
    )

    send_request(
        "DELETE", f"{BASE_URL}/{id1}",
        "24. DELETE with unknown ID",
        expected=404
    )

    message = "\nALL TESTS PASSED SUCCESSFULLY!\n"

    print(message)

    with open(RESULTS_FILE, "a", encoding="utf-8") as file:
        file.write(message)


if __name__ == "__main__":
    main()
