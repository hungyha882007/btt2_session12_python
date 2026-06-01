saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]
while True:
    print("""===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình""")
    choice = input("Nhập lựa chọn: ")
    match choice:
        case "1":
            print("Danh sách sổ tiết kiệm: ")
            if not saving_accounts:
                print("Danh sách rỗng")
                continue
            for i,item in enumerate(saving_accounts):
                    print(f"{i+1}.Mã số:{item["account_id"]}| Khách hàng:{item["customer_name"]}| Số tiền gửi: {item["balance"]}| Kỳ hạn:{item["term_months"]}| Lãi suất:{item["interest_rate"]}/năm | Trạng thái: {item["status"]}")
        case "2":
            account_id_input = input("- Nhập mã sổ tiết kiệm: ").strip().upper()
            if not account_id_input:
                print("Mã sổ tiết kiệm không được đễ trống!")
                continue
            is_duplicate = False
            for s in saving_accounts:
                if s["account_id"] == account_id_input:
                    is_duplicate = True
                    break
            if is_duplicate:
                print("Mã sổ tiết kiệm đã tồn tại!")
            account_name = input("- Nhập tên khách hàng: ")
            if not account_name:
                print("Tên khách hàng không được để trống")
                continue
            account_price = input("- Nhập số tiền gửi: ")
            if not account_price.isdigit() or int(account_price) <=0:
                print("Số tiền gửi phải là số nguyên dương!")
                continue
            account_term_months = input("- Nhập kỳ hạn gửi theo tháng: ")
            if not account_term_months.isdigit() or int(account_term_months) <=0:
                print("Kỳ hạn gửi phải là số nguyên dương!")
                continue
            account_interest_rate = input("- Nhập lãi suất năm: ")
            if not account_interest_rate.replace(".","").isdigit() or float(account_interest_rate) <=0:
                print("Lãi suất năm phải là số thực lớn hơn 0.")
                continue
            account_status = "active"
            saving_accounts.append({"account_id":account_id_input, "customer_name":account_name, "balance":int(account_price), "term_months":int(account_term_months), "interest_rate":float(account_interest_rate), "status":account_status})
        case "3":
            account_id_input = input("- Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            if not account_id_input:
                print("Mã sản phẩm ko được trống!")
                continue
            is_duplicate = None
            for s in saving_accounts:
                if s["account_id"] == account_id_input:
                    is_duplicate = s
                    break
            if is_duplicate is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
            if is_duplicate.get("status") != "active":
                print("Sổ tiết kiệm đã tất toán!")
                continue
            account_name = input("- Nhập tên khách hàng: ")
            if not account_name:
                print("Tên khách hàng không được để trống!")
                continue
            account_price = input("- Nhập số tiền gửi: ")
            if not account_price.isdigit() or int(account_price) <=0:
                print("Số tiền sửa phải là số nguyên dương!")
                continue
            account_term_months = input("- Nhập kỳ hạn gửi theo tháng: ")
            if not account_term_months.isdigit() or int(account_term_months) <=0:
                print("Kỳ hạn gửi phải là số nguy6en dương!")
                continue
            account_interest_rate = input("- Nhập lại suất năm: ")
            if not account_interest_rate.replace(".","").isdigit() or float(account_interest_rate) <=0:
                print("Lãi suất năm phải là lớn hơn 0")
                continue
            is_duplicate["account_id"] = account_id_input
            is_duplicate["customer_name"] = account_name
            is_duplicate["balance"] = int(account_price)
            is_duplicate["term_months"] = int(account_term_months)
            is_duplicate["interest_rate"] = float(account_interest_rate)
            print("Cập nhật thành công")
        case "4":
            account_id_change = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            if not account_id_change:
                print("Mã sổ tiết kiệm ko đc trống")
                continue
            is_duplicate = None
            for s in saving_accounts:
                if s["account_id"] == account_id_change:
                    is_duplicate = s
                    break

            if is_duplicate is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
            if is_duplicate.get("status") != "active":
                print("Sổ tiết kiệm đã tất toán!")
                continue
            is_duplicate["status"] = "closed"
            print("Tất toán thành công!")
        case "5":
            product_id_calculate = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            if not product_id_calculate:
                print("Mã sổ tiết kiệm không được trống!")
                continue
            is_duplicate = None
            for s in saving_accounts:
                if s["account_id"] == product_id_calculate:
                    is_duplicate = s
                    break
            if is_duplicate is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
            if is_duplicate.get("status") != "active":
                print("Sổ tiết kiệm đã tất toán!")
                continue
            balance = is_duplicate.get("balance")
            term_months = is_duplicate.get("term_months")
            interest_rate = is_duplicate.get("interest_rate")
            total_price_future = balance * (interest_rate / 100) * (term_months / 12)
            total_price_gain = balance + total_price_future
            print(f"Số tiền dự kiến:{total_price_future}")
            print(f"Tổng tiền nhận được:{total_price_gain}") 
        case "6":
            product_id_calculate = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            if not product_id_calculate:
                print("Mã sổ tiết kiệm không được trống!")
                continue
            is_duplicate = None
            for s in saving_accounts:
                if s["account_id"] == product_id_calculate:
                    is_duplicate = s
                    break
            if is_duplicate is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
            if is_duplicate.get("status") != "active":
                print("Sổ tiết kiệm đã tất toán!")
                continue
            month_check = input("Nhập số tháng cần kiểm tra: ")
            if not month_check.isdigit() or int(month_check)<=0:
                print("Số tháng phải là nguyên dương")
                continue
            month_calculate = int(month_check)
            balance = is_duplicate.get("balance")
            term_months = is_duplicate.get("term_months")
            interest_rate = is_duplicate.get("interest_rate")
            apply_rate = 0.5 if month_calculate < term_months else interest_rate
            total_price_future = balance * (apply_rate / 100) * (month_calculate / 12)
            total_price_gain = balance + total_price_future
            print(f"Số tiền dự kiến:{total_price_future}")
            print(f"Tổng tiền nhận được:{total_price_gain}") 
        case "7":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn ko hợp lệ!")