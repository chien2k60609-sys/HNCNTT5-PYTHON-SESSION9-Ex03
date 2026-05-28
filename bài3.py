branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False] 

while True:
    print("""
            ===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
            1. Hiển thị báo cáo doanh thu tổng hợp
            2. Thống kê chi nhánh Cao nhất / Thấp nhất
            3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
            4. Thoát chương trình
            ================================================
""")
    
    choice = input(" Nhập lựa chọn của bạn (1-4): ").strip()

    match choice:
        case 1:
            print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            for index in range(len(branch_names)):
                status = "Đạt" if target_achieved[index] else "KHÔNG ĐẠT"
                revenue_formatted = f"{daily_revenues[index]:,} VNĐ"
                print(f"{index + 1}. {branch_names[index]} | Doanh thu: {revenue_formatted} | Chỉ tiêu: {status}")
        case 2:
            print("\n--- THỐNG KÊ CHI NHÁNH CAO NHẤT / THẤP NHẤT ---")
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)
            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)
            print(f" Cao nhất: {branch_names[max_index]} ({max_revenue:,} VNĐ)")
            print(f" Thấp nhất: {branch_names[min_index]} ({min_revenue:,} VNĐ)")
        case 3:
            print("\n--- DANH SÁCH CƠ SỞ CHƯA ĐẠT CHỈ TIÊU ---")
            count_fail = 0
            for index in range(len(branch_names)):
                if not target_achieved[index]:
                    count_fail += 1
                    print(f" {branch_names[index]} | Doanh thu: {daily_revenues[index]:,} VNĐ")
            if count_fail == 0:
                print("Tất cả các chi nhánh đều đạt chỉ tiêu!")
        case 4:
            print("\nĐang thoát chương trình... Tạm biệt!")
            break
        case _:
            print("\nLựa chọn không hợp lệ! Vui lòng nhập lại số từ 1 đến 4.")