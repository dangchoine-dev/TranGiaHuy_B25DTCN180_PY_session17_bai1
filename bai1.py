blood_inventory = []

while True:
    choice = input("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
========================================
Chọn chức năng (1-5): """)

    match choice:

        case "1":
            if len(blood_inventory) == 0:
                print("Kho máu hiện chưa có túi máu nào.")
            else:
                total_volume = 0

                print("""
--- DANH SÁCH KHO MÁU ---
Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn
--------------------------------------------------------------""")

                for bag in blood_inventory:
                    data = bag.split("-")

                    blood_id = data[0]
                    donor_name = data[1]

                    if data[3].isdigit():
                        blood_group = data[2]
                        volume = int(data[3])
                        expiry_date = data[4]
                    else:
                        blood_group = data[2] + "-"
                        volume = int(data[4])
                        expiry_date = data[5]

                    total_volume += volume

                    print(
                        f"{blood_id:<6} | {donor_name:<16} | {blood_group:<8} | {volume} ml   | {expiry_date}"
                    )

                print("--------------------------------------------------------------")
                print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

        case "2":
            print("--- NHẬP TÚI MÁU MỚI ---")

            blood_id = input("Nhập mã túi máu mới: ").strip().upper()

            if blood_id == "":
                print("Lỗi: Mã túi máu không được để trống!")
                continue

            found = False
            for bag in blood_inventory:
                if bag.startswith(blood_id + "-"):
                    found = True
                    break

            if found:
                print(f"Lỗi: Mã túi máu {blood_id} đã tồn tại!")
                continue

            donor_name = input("Nhập tên người hiến: ").strip().title()

            if donor_name == "":
                print("Lỗi: Tên người hiến không được để trống!")
                continue

            blood_group = input("Nhập nhóm máu: ").strip().upper()

            volume = input("Nhập thể tích (ml): ").strip()

            if not volume.isdigit() or int(volume) <= 0:
                print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
                continue

            expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

            new_bag = "-".join([
                blood_id,
                donor_name,
                blood_group,
                volume,
                expiry_date
            ])

            blood_inventory.append(new_bag)

            print(f"Thành công: Đã nhập túi máu {blood_id} vào kho!")

        case "3":
            print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

            blood_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

            index = -1

            for i, bag in enumerate(blood_inventory):
                if bag.startswith(blood_id + "-"):
                    index = i
                    break

            if index == -1:
                print(f"Không tìm thấy túi máu {blood_id}!")
                continue

            new_expiry = input("Nhập ngày hết hạn mới: ").strip()

            data = blood_inventory[index].split("-")
            data[-1] = new_expiry

            blood_inventory[index] = "-".join(data)

            print(f"Đã cập nhật ngày hết hạn cho túi máu {blood_id}!")

        case "4":
            print("--- XUẤT / HỦY TÚI MÁU ---")

            blood_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

            index = -1

            for i, bag in enumerate(blood_inventory):
                if bag.startswith(blood_id + "-"):
                    index = i
                    break

            if index == -1:
                print(f"Không tìm thấy túi máu {blood_id}!")
                continue

            blood_inventory.pop(index)

            print(f"Đã xuất túi máu {blood_id} khỏi kho!")

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")