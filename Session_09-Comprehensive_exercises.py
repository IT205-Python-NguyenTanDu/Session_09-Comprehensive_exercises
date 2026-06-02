# Dữ liệu ban đầu của hệ thống — 3 danh sách song song liên kết theo index
branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]

daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]

target_achieved = [True, True, False, True, False]

while True:
    # Hiển thị menu chính
    width = 55
    print("+" + "=" * width + "+")
    print(f"|{'HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS':^{width}}|")
    print("|" + "=" * width + "|")

    menu = [
        "1. Hiển thị báo cáo doanh thu tổng hợp",
        "2. Thống kê chi nhánh Cao nhất / Thấp nhất",
        "3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)",
        "4. Thoát chương trình"
    ]

    for item in menu:
        print(f"| {item:<{width - 2}} |")

    print("+" + "=" * width + "+")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    match choice:

        # Chức năng 1: Hiển thị báo cáo doanh thu tổng hợp
        case "1":
            print()
            print("--- BÁO CÁO DOANH THU TỔNG HỢP ---")

            # Tiêu đề bảng
            print(f"{'Tên Cơ Sở':<25}| {'Doanh Thu':<12}| {'Trạng Thái'}")
            print("-" * 51)

            # Duyệt 3 danh sách song song theo index
            for i in range(len(branch_names)):
                name   = branch_names[i]
                rev    = daily_revenues[i]
                status = "Đạt" if target_achieved[i] else "Không Đạt"
                print(f"{name:<25}| {rev:<12}| {status}")

            print("-" * 51)

            # Tính và in tổng doanh thu
            total = sum(daily_revenues)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total} VNĐ")
            print()

        # Chức năng 2: Thống kê chi nhánh cao nhất / thấp nhất
        case "2":
            print()
            print("--- THỐNG KÊ CƠ SỞ NỔI BẬT ---")

            # Tìm giá trị max/min và truy vết tên chi nhánh theo index
            max_rev   = max(daily_revenues)
            min_rev   = min(daily_revenues)
            max_index = daily_revenues.index(max_rev)
            min_index = daily_revenues.index(min_rev)

            print(f"- Cơ sở có doanh thu CAO NHẤT: {branch_names[max_index]} ({max_rev} VNĐ)")
            print(f"- Cơ sở có doanh thu THẤP NHẤT: {branch_names[min_index]} ({min_rev} VNĐ)")
            print()

        # Chức năng 3: Lọc cơ sở không đạt chỉ tiêu
        case "3":
            print()
            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ ---")

            # Khởi tạo danh sách rỗng, dùng append() để thêm chi nhánh không đạt
            failed_branches = []

            for i in range(len(target_achieved)):
                if not target_achieved[i]:
                    failed_branches.append(branch_names[i])

            print(failed_branches)
            print()

        # Chức năng 4: Thoát chương trình
        case "4":
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break

        # Mặc định: lựa chọn không hợp lệ
        case _:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")
            print()