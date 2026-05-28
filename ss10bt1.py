# Phân tích:
# Input:
# - Người dùng nhập lựa chọn menu
# - Nhập mã sản phẩm, tên sản phẩm, số lượng, đơn giá
#
# Output:
# - Hiển thị giỏ hàng
# - Thêm / cập nhật / xóa sản phẩm
# - Thông báo lỗi nếu dữ liệu không hợp lệ
#
# Ý tưởng:
# - Dùng list để lưu giỏ hàng
# - Nếu thêm trùng mã thì cộng số lượng
# - Nếu sửa/xóa mà không tìm thấy mã thì báo lỗi
# - Kiểm tra dữ liệu trước khi xử lý
#
# Thuật toán:
# B1: Hiển thị menu
# B2: Nhập lựa chọn
# B3:
#   - Nếu 1 -> xem giỏ hàng
#   - Nếu 2 -> thêm sản phẩm
#   - Nếu 3 -> cập nhật số lượng
#   - Nếu 4 -> xóa sản phẩm
#   - Nếu 5 -> thoát
#   - Khác -> báo lỗi
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:

    print("\n===== MENU =====")
    print("1. Xem giỏ hàng")
    print("2. Thêm sản phẩm")
    print("3. Cập nhật số lượng")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:

        case "1":

            total_quantity = 0
            total_money = 0
            stt = 1

            print("\n----- CHI TIẾT GIỎ HÀNG -----")
            print("STT | Mã SP | Tên sản phẩm | SL | Đơn giá | Thành tiền")

            for item in cart_items:

                thanh_tien = item[2] * item[3]
                print(
                    stt, "|",
                    item[0], "|",
                    item[1], "|",
                    item[2], "|",
                    item[3], "|",
                    thanh_tien
                )

                total_quantity = total_quantity + item[2]
                total_money = total_money + thanh_tien
                stt = stt + 1

            print("Tổng số lượng:", total_quantity)
            print("Tổng tiền:", total_money)
        case "2":
            product_id = input("Nhập mã sản phẩm: ")
            product_name = input("Nhập tên sản phẩm: ")
            quantity_input = input("Nhập số lượng: ")
            price_input = input("Nhập đơn giá: ")
            if quantity_input.isdigit() and price_input.isdigit():
                quantity = int(quantity_input)
                price = int(price_input)
                if quantity <= 0 or price < 0:
                    print("Dữ liệu không hợp lệ.")
                else:
                    found = False
                    for item in cart_items:
                        if item[0] == product_id:
                            item[2] = item[2] + quantity
                            found = True
                            print("Đã cộng thêm số lượng.")
                            break
                    if found == False:
                        cart_items.append([
                            product_id,
                            product_name,
                            quantity,
                            price
                        ])
                        print("Đã thêm sản phẩm mới.")
            else:
                print("Số lượng hoặc đơn giá không hợp lệ.")
        case "3":
            product_id = input("Nhập mã sản phẩm: ")
            quantity_input = input("Nhập số lượng mới: ")
            if quantity_input.isdigit():
                new_quantity = int(quantity_input)
                if new_quantity <= 0:
                    print("Số lượng không hợp lệ.")
                else:
                    found = False
                    for item in cart_items:
                        if item[0] == product_id:
                            item[2] = new_quantity
                            found = True
                            print("Cập nhật thành công.")
                            break
                    if found == False:
                        print("Mã sản phẩm không tồn tại trong giỏ hàng.")
            else:
                print("Số lượng phải là số.")
        case "4":
            product_id = input("Nhập mã sản phẩm cần xóa: ")
            found = False
            for item in cart_items:
                if item[0] == product_id:
                    cart_items.remove(item)
                    found = True
                    print("Xóa thành công.")
                    break
            if found == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case "5":

            print("Thoát chương trình.")
            break

        case _:

            print("Lựa chọn không hợp lệ.")