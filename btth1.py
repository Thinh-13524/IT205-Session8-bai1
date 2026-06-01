# Phân tích & thiết kế giải pháp
# Input/Output
# Input
# Người dùng nhập từ bàn phím (input()):
# username -> tên tài khoản TikTok (string)
# title -> tiêu đề video (string)
# description -> mô tả video (string)
# hashtags -> danh sách hashtag cách nhau bởi dấu , (string)
# lựa chọn menu từ 1 -> 5
# Output
# Chương trình hiển thị:
# username sau chuẩn hoá
# title viết hoa chữ cái đầu
# mô tả sau xử lý
# độ dài mô tả
# số lượng từ
# danh sách hashtag
# số hashtag
# mô tả chữ thường/chữ hoa
# kết quả kiểm tra hashtag
# kết quả tìm kiếm & thay thế từ khóa
# thông báo lỗi nếu nhập sai
# Giải pháp
# Sử dụng các hàm xử lý chuỗi Python:
# strip() -> xoá khoảng trắng đầu/cuối
# title() -> viết hoa chữ cái đầu
# lower() -> chuyển chữ thường
# upper() -> chuyển chữ hoa
# split() -> tách chuỗi
# replace() -> thay thế từ
# count() -> đếm số lần xuất hiện
# startswith() -> kiểm tra bắt đầu bằng #
# Thuật toán
# Hiển thị menu
# Lặp vô hạn:
# nhập lựa chọn
# nếu chọn 1:
# nhập username, title, description, hashtags
# chuẩn hóa dữ liệu
# hiển thị thống kê
# nếu chọn 2:
# nhập username
# thêm @ trước username
# chuyển về chữ thường
# hiển thị kết quả
# nếu chọn 3:
# nhập hashtag
# kiểm tra:
# - không rỗng
# - bắt đầu bằng #
# - không có khoảng trắng
# - dài >= 2
# hợp lệ -> thêm vào danh sách
# nếu chọn 4:
# nhập từ khóa cần tìm
# nhập từ thay thế
# kiểm tra có tồn tại trong mô tả
# nếu có:
# thay thế
# đếm số lần xuất hiện
# nếu không:
# báo không tìm thấy
# nếu chọn 5:
# thoát chương trình
# ngược lại:
# báo lựa chọn không hợp lệ
# Code Python
# hashtags_list = []
# description = ""
# Khởi tạo biến để tránh lỗi khi chưa nhập dữ liệu

account_name = ""
title = ""
description = ""
list_hashtag = ""

while True:
    print("\n=== Hệ thống quản lý nội dung TikTok ===")
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp lệ của hashtag")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát")
    choice = input("Nhập lựa chọn của bạn: ").strip()
    match choice:
        case "1":
            account_name=input("Nhập tên tài khoản: ").strip()
            if account_name =="":
                print("Tên tài khoản không được rỗng")
                continue
            title=input("Nhập tiêu đề video: ").strip()
            description=input("Nhập mô tả video: ").strip()
            if description=="":
                print("Mô tả video không được rỗng")
                continue
            list_hashtag= input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
            hashtag_list = [tag.strip() for tag in list_hashtag.split(",") if tag.strip() != ""]
            print("\n===== BÁO CÁO THỐNG KÊ =====")
            print(f"Tên tài khoản: {account_name}")
            print(f"Tiêu đề: {title.title()}")
            print(f"Mô tả: {description}")
            print(f"Độ dài mô tả: {len(description)}")
            print(f"Số lượng từ trong mô tả: {len(description.split())}")
            print(f"Danh sách hashtag: {', '.join(hashtag_list)}")
            print(f"Số lượng hashtag: {len(hashtag_list)}")
            print(f"Mô tả chữ thường: {description.lower()}")
            print(f"Mô tả chữ hoa: {description.upper()}")

        case "2":
            if account_name=="":
                print("Vui lòng nhập dữ liệu ở chức năng 1 trước")
            else:
                print(f"Tên tài khoản ban đầu: {account_name}")
                print(f"Tên tài khoản chuẩn hóa: @{account_name.lower()}")

        case "3":
            if list_hashtag=="":
                print("Vui lòng nhập dữ liệu ở chức năng 1 trước")
                continue
            new_hashtag =input("Nhập hashtag mới: ").strip()

            if new_hashtag =="":
                print("Hashtag không được rỗng")
            elif not new_hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng #")
            elif " " in new_hashtag:
                print("Hashtag không được chứa khoảng trắng")
            elif len(new_hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")
            elif not new_hashtag[1:].replace("_", "").isalnum():
                print("Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới")
            else:
                print("Hashtag hợp lệ")
                list_hashtag = list_hashtag + ", " + new_hashtag
                print(f"Danh sách hashtag mới: {list_hashtag}")

        case "4":
            if description=="":
                print("Vui lòng nhập dữ liệu ở chức năng 1 trước")
                continue
            find_word= input("Nhập từ khóa cần tìm: ").strip()
            replace_word= input("Nhập từ khóa thay thế: ").strip()
            count_word= description.lower().count(find_word.lower())
            if count_word>0:
                description = description.replace(find_word, replace_word)
                print(f"Mô tả sau khi thay thế: {description}")
                print(f"Số lần xuất hiện: {count_word}")
            else:
                print("Không tìm thấy từ khóa trong mô tả")

        case "5":
            print("Thoát chương trình")
            break
        
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 5")