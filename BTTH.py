branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice == "1":
        print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
        print(f"{'Tên Cơ Sở':<25} | {'Doanh Thu':<14} | Trạng Thái")
        print("-" * 55)

        for i in range(len(branch_names)):
            status = "Đạt" if target_achieved[i] else "Không Đạt"
            print(f"{branch_names[i]:<25} | {daily_revenues[i]:<14} | {status}")

        print("-" * 55)
        total_revenue = sum(daily_revenues)
        print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total_revenue} VND")
    elif choice == "2":
        print("\n--- THỐNG KÊ CƠ SỞ NỔI BẬT ---")

        max_revenue = max(daily_revenues)
        max_idx = daily_revenues.index(max_revenue)

        min_revenue = min(daily_revenues)
        min_idx = daily_revenues.index(min_revenue)

        print(f"- Cơ sở có doanh thu CAO NHẤT: {branch_names[max_idx]} ({max_revenue} VND)")
        print(f"- Cơ sở có doanh thu THẤP NHẤT: {branch_names[min_idx]} ({min_revenue} VND)")
    elif choice == "3":
        print("\n--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
        failed_branches = []

        for i in range(len(target_achieved)):
            if target_achieved[i] == False:
                failed_branches.append(branch_names[i])

        print(failed_branches)
    elif choice == '4':
        print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break
    else:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")
