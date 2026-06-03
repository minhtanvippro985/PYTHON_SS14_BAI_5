student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]
def redeem_rewards(records):
    input_id = input("Nhập mã học viên đổi quà: ")
    idx = find_student(records, input_id)
    

    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:
        try:
            points_to_spend = int(input("Nhập số điểm cần tiêu: "))
            if points_to_spend <= 0:
                print("Số điểm phải là số nguyên dương. Vui lòng nhập lại!")
                continue
            if points_to_spend > records[idx]["current_points"]:
                print("Số dư điểm không đủ để thực hiện giao dịch!")
                continue
            break
        except ValueError:
            print("Định dạng không hợp lệ! Vui lòng nhập số nguyên dương.")

    records[idx]["current_points"] -= points_to_spend
    records[idx]["spent_points"] += points_to_spend
    print(f"Giao dịch thành công! '{records[idx]['name']}' đã tiêu {points_to_spend} điểm. "
          f"Số dư còn lại: {records[idx]['current_points']} điểm.")

def find_student(records, student_id):
    clean_id = student_id.strip().upper()
    for index, student in enumerate(records):
        if student["student_id"] == clean_id:
            return index
    return -1

def display_statements(records):
    if not records:
        print("\nHệ thống chưa có dữ liệu học viên.")
        return

    print("\n--- SAO KÊ ĐIỂM SỐ ---")
    for index, student in enumerate(records, start=1):
        points = student["current_points"]
        if points < 500:
            status = "Cần tích lũy thêm"
        elif points <= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"
            
        print(f"{index}. Mã: {student['student_id']} | Tên: {student['name']:<16} | "
              f"Hiện có: {student['current_points']:<5} | Đã tiêu: {student['spent_points']:<5} | "
              f"Hoàn trả: {student['refunded_points']:<4} | Hệ số: x{student['multiplier']:.1f} | "
              f"Trạng thái: {status}")
        
    print("----------------------")


def activate_multiplier(records):
 
    input_id = input("Nhập mã học viên nhận hệ số: ")
    idx = find_student(records, input_id)
    
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:
        try:
            new_multiplier = float(input("Nhập hệ số nhân mới (1.0 - 3.0): "))
            if new_multiplier < 1.0 or new_multiplier > 3.0:
                print("Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0")
                continue
            break
        except ValueError:
            print("Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0")

    records[idx]["multiplier"] = new_multiplier
    print(f"Đã kích hoạt hệ số x{new_multiplier:.1f} cho học viên '{records[idx]['name']}'.")


def appeal_score(records):
    """Chức năng 3: Phúc khảo bài thi (Hoàn điểm)"""
    print("\n--- PHÚC KHẢO BÀI THI (HOÀN ĐIỂM) ---")
    input_id = input("Nhập mã học viên cần phúc khảo: ")
    idx = find_student(records, input_id)
    
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:
        try:
            points_to_refund = int(input("Nhập số điểm hoàn lại: "))
            if points_to_refund <= 0:
                print("Số điểm hoàn phải là số nguyên dương. Vui lòng nhập lại!")
                continue
            if points_to_refund > records[idx]["spent_points"]:
                print("Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
                continue
            break
        except ValueError:
            print("Định dạng không hợp lệ! Vui lòng nhập số nguyên dương.")

    records[idx]["spent_points"] -= points_to_refund
    records[idx]["current_points"] += points_to_refund
    records[idx]["refunded_points"] += points_to_refund
    print(f"Hoàn điểm thành công! '{records[idx]['name']}' được cộng lại {points_to_refund} điểm.")

def grade_assignment(records):
    print("\n--- CHẤM BÀI TẬP & TÍCH ĐIỂM ---")
    input_id = input("Nhập mã học viên vừa nộp bài: ")
    idx = find_student(records, input_id)
    
    if idx == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    while True:
        try:
            raw_score = int(input("Nhập số điểm gốc đạt được: "))
            if raw_score <= 0:
                print("Số điểm gốc phải là số nguyên dương. Vui lòng nhập lại!")
                continue
            break
        except ValueError:
            print("Định dạng không hợp lệ! Vui lòng nhập số nguyên dương.")

    actual_score = int(raw_score * records[idx]["multiplier"])
    records[idx]["current_points"] += actual_score
    
    print(f"hiện tại của '{records[idx]['name']}' là x{records[idx]['multiplier']:.1f}. Điểm thực nhận: {actual_score}.")
    print("Đã cộng số điểm thực nhận vào tài khoản thành công!")



while True:
    choice = input("""
===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====
1. Hiển thị sao kê điểm số
2. Đổi điểm lấy phần thưởng
3. Phúc khảo bài thi (Hoàn điểm)
4. Kích hoạt (Hệ số nhân điểm)
5. Chấm bài (thêm điểm)
6. Thoát chương trình
=====================================================
:   
""")
    
    match choice:
            case "1":
                display_statements(student_records)
            case "2":
                redeem_rewards(student_records)
            case "3":
                appeal_score(student_records)
            case "4":
                activate_multiplier(student_records)
            case "5":
                grade_assignment(student_records)
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống Ngân Hàng Điểm Số!")
                break
            case _:
                print("Vui lòng chọn lại từ 1 đến 6!")

