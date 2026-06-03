student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def calculate_average(student):
    return (
        student["math"]
        + student["physics"]
        + student["chemistry"]
    ) / 3


def get_rank(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, start=1):
        avg = calculate_average(student)
        rank = get_rank(avg)

        print(
            f"{index}. [{student['student_id']}] "
            f"{student['name']} | "
            f"Toán: {student['math']} | "
            f"Lý: {student['physics']} | "
            f"Hóa: {student['chemistry']} | "
            f"ĐTB: {avg:.2f} - {rank}"
        )

def input_score():
    while True:
        try:
            score = float(input("Nhập điểm mới: "))
            if 0 <= score <= 10:
                return score
            print(
                "Điểm số không hợp lệ. "
                "Vui lòng nhập từ 0 đến 10!"
            )
        except ValueError:
            print("Vui lòng nhập số.")


def update_student_score(records):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    for student in records:
        if student["student_id"] == student_id:
            subject = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
            score = input_score()

            match subject:
                case "1":
                    student["math"] = score
                    subject_name = "Toán"
                case "2":
                    student["physics"] = score
                    subject_name = "Lý"
                case "3":
                    student["chemistry"] = score
                    subject_name = "Hóa"
                case _:
                    print("Môn học không hợp lệ!")
                    return

            print(
                f">> Đã cập nhật điểm {subject_name} "
                f"của sinh viên '{student['name']}' "
                f"thành {score}."
            )
            return

    print(
        f"Không tìm thấy sinh viên mang mã "
        f"{student_id} trong hệ thống!"
    )


def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    passed = 0
    failed = 0
    for student in records:
        avg = calculate_average(student)

        if avg >= 5:
            passed += 1
        else:
            failed += 1

    total = len(records)

    passed_percent = passed / total * 100
    failed_percent = failed / total * 100

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(
        f"Số lượng qua môn (ĐTB >= 5.0): "
        f"{passed} sinh viên "
        f"({passed_percent:.2f}%)"
    )
    print(
        f"Số lượng trượt (ĐTB < 5.0): "
        f"{failed} sinh viên "
        f"({failed_percent:.2f}%)"
    )
    print("----------------------")


def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    top_student = records[0]
    top_avg = calculate_average(top_student)
    for student in records[1:]:
        avg = calculate_average(student)

        if avg > top_avg:
            top_avg = avg
            top_student = student

    print("\n--- VINH DANH THỦ KHOA ---")
    print(
        f"Sinh viên: {top_student['name']} "
        f"(Mã: {top_student['student_id']})"
    )
    print(f"Điểm Trung Bình: {top_avg}")
    print(
        "Chúc mừng sinh viên đã đạt thành tích "
        "xuất sắc nhất khóa!"
    )


while True:
    print("""
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê (Đỗ/Trượt)
4. Tìm sinh viên Thủ khoa
5. Thoát chương trình
======================================================
""")

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case "1":
            display_grades(student_records)

        case "2":
            update_student_score(student_records)

        case "3":
            generate_report(student_records)

        case "4":
            find_valedictorian(student_records)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")