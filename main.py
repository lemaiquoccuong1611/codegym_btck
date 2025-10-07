import csv
import os

students = []


def add_student(student_id, name, age, major):
    for s in students:
        if s["student_id"] == student_id:
            print("ID đã tồn tại!")
            return
    student = {"student_id": student_id, "name": name, "age": age, "major": major}
    students.append(student)
    print("Thêm sinh viên thành công!")


def show_students():
    if not students:
        print("Danh sách trống!")
        return
    print("\nDanh sách sinh viên:")
    for s in students:
        print(f"ID: {s['student_id']}, Name: {s['name']}, Age: {s['age']}, Major: {s['major']}")


def update_student(student_id, name=None, age=None, major=None):
    for s in students:
        if s["student_id"] == student_id:
            if name:
                s["name"] = name
            if age:
                s["age"] = age
            if major:
                s["major"] = major
            print("Cập nhật thành công!")
            return
    print("Không tìm thấy sinh viên!")


def delete_student(student_id):
    for s in students:
        if s["student_id"] == student_id:
            students.remove(s)
            print("Xóa thành công!")
            return
    print("Không tìm thấy sinh viên!")



def save_to_csv(filename="students.csv"):
    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["student_id", "name", "age", "major"])
        writer.writeheader()
        writer.writerows(students)
    print(f"Đã lưu danh sách vào {filename}")


def load_from_csv(filename="students.csv"):
    if not os.path.exists(filename):
        return
    with open(filename, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            students.append(row)
    print(f"Đã tải dữ liệu từ {filename}")



def search_student_by_name(name_keyword):
    found = False
    for s in students:
        if name_keyword.lower() in s["name"].lower():
            print(f"ID: {s['student_id']}, Name: {s['name']}, Age: {s['age']}, Major: {s['major']}")
            found = True
    if not found:
        print("Không tìm thấy sinh viên nào với tên này!")



def main():
    load_from_csv()

    while True:
        print("\n===== QUẢN LÝ SINH VIÊN =====")
        print("1. Thêm sinh viên")
        print("2. Hiển thị danh sách")
        print("3. Cập nhật sinh viên")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên theo tên")
        print("6. Lưu & Thoát")

        choice = input("Nhập lựa chọn: ")

        if choice == "1":
            student_id = input("Nhập ID: ")
            name = input("Nhập tên: ")
            age = input("Nhập tuổi: ")
            major = input("Nhập ngành học: ")
            add_student(student_id, name, age, major)

        elif choice == "2":
            show_students()

        elif choice == "3":
            student_id = input("Nhập ID sinh viên cần cập nhật: ")
            name = input("Tên mới (bỏ trống nếu giữ nguyên): ")
            age = input("Tuổi mới (bỏ trống nếu giữ nguyên): ")
            major = input("Ngành học mới (bỏ trống nếu giữ nguyên): ")
            update_student(student_id, name or None, age or None, major or None)

        elif choice == "4":
            student_id = input("Nhập ID sinh viên cần xóa: ")
            delete_student(student_id)


        elif choice == "5":
            keyword = input("Nhập tên cần tìm: ")
            search_student_by_name(keyword)

        elif choice == "6":
            save_to_csv()
            print("Tạm biệt!")
            break


        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()