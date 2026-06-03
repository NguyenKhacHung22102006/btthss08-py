account_name = ""
video_title = ""
video_description = ""
hashtag_list = []

while True:
    print("\n" + "="*40)
    print("HỆ THỐNG QUẢN LÝ VIDEO TIKTOK")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả video")
    print("5. Thoát chương trình")
    print("="*40)
    
    choice_input = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if not choice_input.isdigit():
        print(">>> LỖI: Lựa chọn không hợp lệ. Vui lòng nhập một số nguyên!")
        continue
        
    choice = int(choice_input)
    
    if choice < 1 or choice > 5:
        print(">>> LỖI: Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5!")
        continue
        
    if choice == 1:
        while True:
            account_name = input("Nhập tên tài khoản người đăng: ")
            if not account_name.strip():
                print(">>> LỖI: Tên tài khoản không được rỗng!") # Bẫy 1
            else:
                break
                
        video_title = input("Nhập tiêu đề video: ")
        
        while True:
            video_description = input("Nhập mô tả video: ")
            if not video_description.strip():
                print(">>> LỖI: Mô tả video không được rỗng!") # Bẫy 2
            else:
                break
                
        raw_hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
        hashtag_list = [h.strip() for h in raw_hashtags.split(",") if h.strip()]
        
        print("\n--- BÁO CÁO THỐNG KÊ ---")
        print(f"1. Tên tài khoản: {account_name.strip()}")
        print(f"2. Tiêu đề: {video_title.strip().title()}")
        print(f"3. Mô tả (chuẩn): {video_description.strip()}")
        print(f"4. Độ dài mô tả: {len(video_description.strip())} ký tự")
        print(f"5. Số lượng từ trong mô tả: {len(video_description.strip().split())} từ")
        print(f"6. Danh sách hashtag: {hashtag_list}")
        print(f"7. Số lượng hashtag: {len(hashtag_list)}")
        print(f"8. Mô tả (chữ thường): {video_description.strip().lower()}")
        print(f"9. Mô tả (chữ hoa): {video_description.strip().upper()}")
        print("-" * 25)

    elif choice == 2:
        if not account_name:
            print(">>> Thông báo: Bạn chưa nhập thông tin. Vui lòng chọn chức năng 1 trước!")
        else:
            normalized_account = f"@{account_name.strip().lower()}"
            print("\n--- CHUẨN HÓA TÀI KHOẢN ---")
            print(f"Tên tài khoản ban đầu: '{account_name}'")
            print(f"Tên tài khoản sau chuẩn hoá: {normalized_account}")

    elif choice == 3:
        new_hashtag = input("Nhập hashtag cần kiểm tra: ").strip()
        
        is_valid = True
        error_msg = ""
        
        if not new_hashtag:
            is_valid = False
            error_msg = "Hashtag không được rỗng."
        elif not new_hashtag.startswith("#"):
            is_valid = False
            error_msg = "Hashtag phải bắt đầu bằng ký tự '#' (VD: #xuhuong)."
        elif " " in new_hashtag:
            is_valid = False
            error_msg = "Hashtag không được chứa khoảng trắng."
        elif len(new_hashtag) < 2:
            is_valid = False
            error_msg = "Hashtag phải có ít nhất 2 ký tự (bao gồm cả '#')."
        else:
           
            body = new_hashtag[1:]
            if not body.replace("_", "").isalnum():
                is_valid = False
                error_msg = "Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới."
                
        if is_valid:
            print(">>> Hashtag hợp lệ!")
            hashtag_list.append(new_hashtag)
            print(f"Danh sách hashtag hiện tại: {hashtag_list}")
        else:
            print(f">>> Hashtag không hợp lệ. Lý do: {error_msg}")

    elif choice == 4:
        if not video_description:
            print(">>> Thông báo: Bạn chưa có mô tả video. Vui lòng chọn chức năng 1 trước!")
        else:
            search_keyword = input("Nhập từ khóa cần tìm: ")
            replace_keyword = input("Nhập từ khóa thay thế: ")
            
            if search_keyword in video_description:
                count_occurrences = video_description.count(search_keyword)
                # Cập nhật mô tả mới
                video_description = video_description.replace(search_keyword, replace_keyword)
                
                print("\n--- KẾT QUẢ TÌM KIẾM VÀ THAY THẾ ---")
                print(f"Số lần từ khóa '{search_keyword}' xuất hiện: {count_occurrences}")
                print(f"Mô tả sau khi thay thế: {video_description}")
            else:
                print(f">>> Thông báo: Không tìm thấy từ khóa '{search_keyword}' trong mô tả.")

    elif choice == 5:
        print("Thoát chương trình. Hẹn gặp lại!")
        break