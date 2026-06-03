# Input
# Lựa chọn menu
# Tên tài khoản, tiêu đề, mô tả video
# Danh sách hashtag
# Từ khóa cần tìm và từ khóa thay thế
# Output
# Báo cáo thống kê
# Thông báo lỗi tương ứng với từng bẫy dữ liệu
# Mô tả mới sau khi tìm/thay thế kèm số lần xuất hiện.
# strip(): Loại bỏ khoảng trắng thừa ở hai đầu chuỗi.
# title(): Viết hoa chữ cái đầu của mỗi từ cho tiêu đề.
# lower() / upper(): Chuyển đổi định dạng chữ thường / chữ hoa.
# split(): Tách chuỗi mô tả thành danh sách các từ để đếm từ, tách hashtag bằng dấu ,.
# len(): Đếm số lượng ký tự hoặc số lượng phần tử.
# startswith(): Kiểm tra ký tự bắt đầu (dấu @ cho tài khoản hoặc # cho hashtag).
# count() và replace(): Tìm số lần xuất hiện và thay thế từ khóa.
# Thư viện re (Regular Expression): Kiểm tra tính hợp lệ của ký tự hashtag.

# Khởi tạo các biến toàn cục ở trạng thái rỗng.
# Triển khai vòng lặp while True để hiển thị menu và nhận lựa chọn.
# Kiểm tra bẫy menu không phải số nguyên hoặc ngoài khoảng 1-5.
# Xử lý từng nhánh logic if/elif tương ứng với 5 chức năng, lồng điều kiện kiểm tra bẫy tài khoản/mô tả rỗng hoặc bẫy chưa có dữ liệu đầu vào.

username = ""
video_title = ""
description = ""
hashtags_list = []

while True:
    print("\n" + "="*40)
    print("HỆ THỐNG KIỂM DUYỆT NỘI DUNG TIKTOK")
    print("="*40)
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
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
        input_username = input("Nhập tên tài khoản: ")
        if not input_username.strip():
            print("Tên tài khoản không được rỗng")
            continue

        input_title = input("Nhập tiêu đề video: ")
        
        input_description = input("Nhập mô tả video: ")
        if not input_description.strip():
            print("Mô tả video không được rỗng")
            continue

        input_hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

        username = input_username.strip()
        video_title = input_title.strip()
        description = input_description.strip()
        
        if input_hashtags.strip():
            hashtags_list = [h.strip() for h in input_hashtags.split(",") if h.strip()]
        else:
            hashtags_list = []

        print("\n--- BÁO CÁO THỐNG KÊ VIDEO ---")
        print(f"- Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối: {username}")
        print(f"- Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {video_title.title()}")
        print(f"- Mô tả sau khi loại bỏ khoảng trắng đầu và cuối: {description}")
        print(f"- Độ dài mô tả video: {len(description)}")
        print(f"- Số lượng từ trong mô tả video: {len(description.split())}")
        print(f"- Danh sách hashtag sau khi chuẩn hóa khoảng trắng: {hashtags_list}")
        print(f"- Số lượng hashtag: {len(hashtags_list)}")
        print(f"- Mô tả video được chuyển toàn bộ sang chữ thường: {description.lower()}")
        print(f"- Mô tả video được chuyển toàn bộ sang chữ hoa: {description.upper()}")

    elif choice == 2:
        if not username:
            print("Lỗi: Chưa có dữ liệu video. Vui lòng chạy chức năng 1 trước!")
            continue
        
        normalized_username = username.lower()
        if not normalized_username.startswith("@"):
            normalized_username = "@" + normalized_username
            
        print("\n--- CHUẨN HÓA TÊN TÀI KHOẢN ---")
        print(f"Tên tài khoản ban đầu: \"{username}\"")
        print(f"Tên tài khoản sau khi được chuẩn hoá: \"{normalized_username}\"")

    elif choice == 3:
        new_hashtag = input("Nhập một hashtag cần kiểm tra: ").strip()

        if not new_hashtag:
            print("Lỗi: Hashtag không được rỗng")
        elif not new_hashtag.startswith("#"):
            print("Lỗi: Hashtag phải bắt đầu bằng ký tự #")
        elif " " in new_hashtag:
            print("Lỗi: Hashtag không được chứa khoảng trắng")
        elif len(new_hashtag) < 2:
            print("Lỗi: Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
        elif not re.match(r"^#[A-Za-z0-9_]+$", new_hashtag):
            print("Lỗi: Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
        else:
            print("Hashtag hợp lệ")
            hashtags_list.append(new_hashtag)
            print(f"Danh sách hashtag hiện tại: {hashtags_list}")

    elif choice == 4:
        if not description:
            print("Lỗi: Chưa có mô tả video. Vui lòng chạy chức năng 1 trước!")
            continue

        search_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")

        if search_keyword in description:
            occurrence_count = description.count(search_keyword)
            description = description.replace(search_keyword, replace_keyword)
            
            print("\n--- KẾT QUẢ TÌM KIẾM & THAY THẾ ---")
            print(f"Mô tả sau khi thay thế: {description}")
            print(f"Số lần từ khóa cần tìm xuất hiện trong mô tả: {occurrence_count}")
        else:
            print("Thông báo: Không tìm thấy từ khóa cần tìm trong mô tả.")

    elif choice == 5:
        print("Thoát chương trình")
        break