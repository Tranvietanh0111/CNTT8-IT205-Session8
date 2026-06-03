# Input:
# Lựa chọn chức năng từ menu 
# Thông tin sản phẩm: Tên shop, tên sản phẩm, mô tả sản phẩm, danh mục sản phẩm 
# Danh sách từ khóa tìm kiếm 
# Mã giảm giá 
# Từ khóa cần tìm và từ khóa thay thế 

# Output:
# Báo cáo thống kê sản phẩm được chuẩn hóa và các thông số 
# Tên shop sau khi định dạng chuẩn SEO thương mại điện tử 
# Kết quả kiểm tra tính hợp lệ của mã giảm giá kèm lý do cụ thể.
# Mô tả sản phẩm mới sau khi tìm kiếm, thay thế và số lần thực hiện thành công

# Luồng chương trình:
# Khởi tạo các biến hệ thống toàn cục để lưu trữ trạng thái thông tin sản phẩm
# Thiết lập vòng lặp vô hạn while True hiển thị danh sách 5 chức năng của menu
# Nhận đầu vào chức năng, bẫy các trường hợp nhập chữ, ký tự đặc biệt, số thập phân hoặc số ngoài vùng giá trị 1-5
# Điều hướng chương trình bằng cấu trúc if-elif-else. Lồng các điều kiện chặn 

username_shop = ""
product_name = ""
product_description = ""
category = ""
keywords_list = []

while True:
    print("\n" + "="*40)
    print("HỆ THỐNG KIỂM DUYỆT SẢN PHẨM SHOPEE")
    print("="*40)
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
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
        input_shop = input("Nhập tên shop: ")
        if not input_shop.strip():
            print("Tên shop không được bỏ trống")
            continue

        input_product = input("Nhập tên sản phẩm: ")
        
        input_desc = input("Nhập mô tả sản phẩm: ")
        if not input_desc.strip():
            print("Mô tả sản phẩm không được rỗng")
            continue

        input_category = input("Nhập danh mục sản phẩm: ")
        input_keywords = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")

        username_shop = input_shop.strip()
        product_name = input_product.strip()
        product_description = input_desc.strip()
        category = input_category.strip()
        
        if input_keywords.strip():
            keywords_list = [k.strip() for k in input_keywords.split(",") if k.strip()]
        else:
            keywords_list = []

        print("\n--- BÁO CÁO THỐNG KÊ SẢN PHẨM ---")
        print(f"- Tên shop sau khi loại bỏ khoảng trắng đầu và cuối: {username_shop}")
        print(f"- Tên sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {product_name.title()}")
        print(f"- Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối: {product_description}")
        print(f"- Độ dài mô tả sản phẩm: {len(product_description)}")
        print(f"- Danh mục sản phẩm sau khi chuẩn hóa khoảng trắng, chuyển hoá thành chữ thường: {category.lower()}")
        print(f"- Danh sách từ khóa sau khi chuẩn hóa khoảng trắng: {keywords_list}")
        print(f"- Số lượng từ khóa tìm kiếm: {len(keywords_list)}")
        print(f"- Mô tả sản phẩm được chuyển toàn bộ sang chữ thường: {product_description.lower()}")
        print(f"- Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa: {product_description.upper()}")

    elif choice == 2:
        if not username_shop:
            print("Lỗi: Chưa có dữ liệu sản phẩm. Vui lòng chạy chức năng 1 trước!")
            continue
            
        clean_words = username_shop.lower().split()
        normalized_shop = "-".join(clean_words)
        
        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop
            
        print("\n--- CHUẨN HÓA TÊN SHOP ---")
        print(f"Tên shop ban đầu: \"{username_shop}\"")
        print(f"Tên shop sau khi được chuẩn hóa: \"{normalized_shop}\"")

    elif choice == 3:
        promo_code = input("Nhập mã giảm giá cần kiểm tra: ")

        if not promo_code:
            print("Mã giảm giá không được rỗng")
        elif " " in promo_code:
            print("Mã giảm giá không được chứa khoảng trắng")
        elif len(promo_code) < 6 or len(promo_code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
        elif not promo_code.isupper():
            print("Mã giảm giá phải được viết hoa toàn bộ")
        elif not promo_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
        elif not promo_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
        else:
            print("Mã giảm giá hợp lệ")

    elif choice == 4:
        if not product_description:
            print("Lỗi: Chưa có mô tả sản phẩm. Vui lòng chạy chức năng 1 trước!")
            continue

        search_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")

        if search_keyword in product_description:
            occurrence_count = product_description.count(search_keyword)
            product_description = product_description.replace(search_keyword, replace_keyword)
            
            print("\n--- KẾT QUẢ TÌM KIẾM & THAY THẾ ---")
            print(f"Số lần xuất hiện của từ khóa: {occurrence_count}")
            print(f"Mô tả sau khi thay thế:\n{product_description}")
        else:
            print("Thông báo: Không tìm thấy từ khóa cần tìm trong mô tả sản phẩm.")

    elif choice == 5:
        print("Thoát chương trình")
        break