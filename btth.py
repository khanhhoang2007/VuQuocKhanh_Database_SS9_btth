# Danh sách tên chi nhánh
branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]

# Danh sách doanh thu
daily_revenues = [
    15500000,
    28000000,
    9200000,
    45000000,
    11000000
]

# Danh sách trạng thái đạt chỉ tiêu
target_achieved = [
    True,
    True,
    False,
    True,
    False
]

# Vòng lặp chương trình
while True:

    # Hiển thị menu
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")

    # Nhập lựa chọn
    choice = input("Nhập lựa chọn của bạn (1-4): ")

    # ===== CHỨC NĂNG 1 =====
    if choice == "1":

        print("\n===== BÁO CÁO DOANH THU =====")

        # Tiêu đề bảng
        print(f"{'STT':<5}{'Tên Chi Nhánh':<35}{'Doanh Thu':<20}{'Trạng Thái'}")

        # Duyệt danh sách
        for index in range(len(branch_names)):

            # Chuyển True/False sang tiếng Việt
            if target_achieved[index] == True:
                status = "Đạt"
            else:
                status = "Không Đạt"

            # In dữ liệu
            print(
                f"{index + 1:<5}"
                f"{branch_names[index]:<35}"
                f"{daily_revenues[index]:<20,}"
                f"{status}"
            )

        # Tổng doanh thu
        total_revenue = sum(daily_revenues)

        print("------------------------------------------------")
        print(f"Tổng doanh thu: {total_revenue:,} VNĐ")

    # ===== CHỨC NĂNG 2 =====
    elif choice == "2":

        # Tìm doanh thu lớn nhất và nhỏ nhất
        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)

        # Tìm vị trí
        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)

        # In kết quả
        print("\n===== THỐNG KÊ DOANH THU =====")

        print(
            f"Chi nhánh doanh thu cao nhất: "
            f"{branch_names[max_index]} "
            f"({max_revenue:,} VNĐ)"
        )

        print(
            f"Chi nhánh doanh thu thấp nhất: "
            f"{branch_names[min_index]} "
            f"({min_revenue:,} VNĐ)"
        )

    # ===== CHỨC NĂNG 3 =====
    elif choice == "3":

        # Danh sách cơ sở không đạt
        failed_branches = []

        # Duyệt dữ liệu
        for index in range(len(target_achieved)):

            # Nếu không đạt chỉ tiêu
            if target_achieved[index] == False:

                # Thêm tên chi nhánh vào danh sách
                failed_branches.append(branch_names[index])

        # In kết quả
        print("\n===== DANH SÁCH CƠ SỞ KÉM =====")
        print(failed_branches)

    # ===== CHỨC NĂNG 4 =====
    elif choice == "4":

        print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break

    # ===== NHẬP SAI MENU =====
    else:

        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")