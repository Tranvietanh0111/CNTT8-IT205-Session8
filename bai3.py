# Input:
# Lựa chọn chức năng từ menu
# Thông tin đơn hàng: Tên người gửi, số điện thoại người gửi, địa chỉ lấy hàng, tên người nhận, số điện thoại người nhận, địa chỉ giao hàng, ghi chú giao hàng 
# Mã đơn hàng
# Từ khóa cần tìm và từ khóa thay thế

# Output:
# Báo cáo đơn hàng với các trường thông tin được chuẩn hóa chữ hoa/chữ thường, độ dài và số lượng từ trong ghi chú
# Mã đơn hàng sau khi chuẩn hóa theo định dạng thương hiệu 
# Chuỗi số điện thoại người gửi và người nhận đã được ẩn các ký tự ở giữa bằng dấu *
# Ghi chú giao hàng mới sau khi tìm kiếm, thay thế kèm số lần thực hiện thành công

# Luồng chương trình:
# Khởi tạo các biến hệ thống lưu trữ thông tin đơn hàng ở trạng thái rỗng.
# Thiết lập vòng lặp vô hạn while True hiển thị menu 5 chức năng của Grab Express.
# Nhận đầu vào lựa chọn menu từ người dùng. Xử lý bẫy nhập chữ, ký tự đặc biệt, số thập phân hoặc số nằm ngoài khoảng 1-5.
# Sử dụng cấu trúc rẽ nhánh if-elif-else để điều hướng chương trình. Tại mỗi chức năng, lồng thêm các điều kiện kiểm tra dữ liệu đầu vào



sender_name = ""
sender_phone = ""
pickup_address = ""
receiver_name = ""
receiver_phone = ""
delivery_address = ""
delivery_note = ""
order_code = ""

while True:
    print("\n" + "="*40)
    print("HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS")
    print("="*40)
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng")
    print("5. Thoát chương trình")
    print("="*40)
    
    choice_input = input("Vui lòng chọn chức năng (1-5): ").strip()

    if not choice_input.isdigit():
        print("Lỗi: Lựa chọn không hợp lệ (phải là số nguyên từ 1 đến 5). Vui lòng nhập lại!")
        continue

    choice = int(choice_input)

    if choice < 1 or choice > 5:
        print("Lỗi: Lựa chọn phải nằm trong khoảng từ 1 đến 5. Vui lòng nhập lại!")
        continue

    if choice == 1:
        in_sender_name = input("Nhập tên người gửi: ")
        if not in_sender_name.strip():
            print("Tên người gửi không được bỏ trống")
            continue

        in_sender_phone = input("Nhập số điện thoại người gửi: ")
        if not in_sender_phone.strip():
            print("Số điện thoại người gửi không được bỏ trống")
            continue

        in_pickup_address = input("Nhập địa chỉ lấy hàng: ")
        if not in_pickup_address.strip():
            print("Địa chỉ lấy hàng không được bỏ trống")
            continue

        in_receiver_name = input("Nhập tên người nhận: ")
        if not in_receiver_name.strip():
            print("Tên người nhận không được bỏ trống")
            continue

        in_receiver_phone = input("Nhập số điện thoại người nhận: ")
        if not in_receiver_phone.strip():
            print("Số điện thoại người nhận không được bỏ trống")
            continue

        in_delivery_address = input("Nhập địa chỉ giao hàng: ")
        if not in_delivery_address.strip():
            print("Địa chỉ giao hàng không được bỏ trống")
            continue

        in_delivery_note = input("Nhập ghi chú giao hàng: ")
        if not in_delivery_note.strip():
            print("Ghi chú giao hàng không được bỏ trống")
            continue

        sender_name = in_sender_name.strip()
        sender_phone = in_sender_phone.strip()
        pickup_address = " ".join(in_pickup_address.strip().split())
        receiver_name = in_receiver_name.strip()
        receiver_phone = in_receiver_phone.strip()
        delivery_address = " ".join(in_delivery_address.strip().split())
        delivery_note = in_delivery_note.strip()

        print("\n--- BÁO CÁO THỐNG KÊ ĐƠN HÀNG ---")
        print(f"- Tên người gửi: {sender_name.title()}")
        print(f"- Tên người nhận: {receiver_name.title()}")
        print(f"- Địa chỉ lấy hàng: {pickup_address}")
        print(f"- Địa chỉ giao hàng: {delivery_address}")
        print(f"- Ghi chú giao hàng: {delivery_note}")
        print(f"- Độ dài ghi chú giao hàng: {len(delivery_note)}")
        print(f"- Số lượng từ trong ghi chú giao hàng: {len(delivery_note.split())}")
        print(f"- Ghi chú giao hàng dạng chữ thường: {delivery_note.lower()}")
        print(f"- Ghi chú giao hàng dạng chữ hoa: {delivery_note.upper()}")

    elif choice == 2:
        in_order_code = input("Nhập mã đơn hàng: ")
        if not in_order_code.strip():
            print("Mã đơn hàng không được bỏ trống")
            continue

        order_code = in_order_code.strip()
        clean_parts = order_code.upper().split()
        normalized_code = "-".join(clean_parts)

        if not normalized_code.startswith("GRAB-"):
            normalized_code = "GRAB-" + normalized_code

        print("\n--- CHUẨN HÓA MÃ ĐƠN HÀNG ---")
        print(f"Mã đơn hàng ban đầu: \"{in_order_code}\"")
        print(f"Mã đơn hàng sau khi được chuẩn hóa: \"{normalized_code}\"")

    elif choice == 3:
        if not sender_phone or not receiver_phone:
            print("Lỗi: Chưa có dữ liệu số điện thoại. Vui lòng chạy chức năng 1 trước!")
            continue

        if not sender_phone.isdigit() or not receiver_phone.isdigit():
            print("Số điện thoại không hợp lệ")
            continue

        if len(sender_phone) != 10 or len(receiver_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            continue

        hidden_sender = sender_phone[:3] + "*****" + sender_phone[-2:]
        hidden_receiver = receiver_phone[:3] + "*****" + receiver_phone[-2:]

        print("\n--- ẨN SỐ ĐIỆN THOẠI KHÁCH HÀNG ---")
        print(f"SĐT người gửi: {hidden_sender}")
        print(f"SĐT người nhận: {hidden_receiver}")

    elif choice == 4:
        if not delivery_note:
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue

        search_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")

        if search_keyword in delivery_note:
            occurrence_count = delivery_note.count(search_keyword)
            delivery_note = delivery_note.replace(search_keyword, replace_keyword)
            
            print("\n--- KẾT QUẢ TÌM KIẾM & THAY THẾ ---")
            print(f"Số lần xuất hiện của từ khóa: {occurrence_count}")
            print(f"Ghi chú đơn hàng sau khi thay thế:\n{delivery_note}")
        else:
            print("Thông báo: Không tìm thấy từ khóa cần tìm trong ghi chú giao hàng.")

    elif choice == 5:
        print("Thoát chương trình")
        break