"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    for index in range(shelf.size()):
        code, name, quantity = shelf.get(index)
        print(f"{index + 1}. {code} | {name} | {quantity} hộp")
    print(
        f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, "
        f"đã chép {shelf.copies} lần"
    )


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shelf = make_shelf()

    while True:
        show_menu()
        raw_choice = input("Chọn chức năng (1-5): ")
        try:
            choice = int(raw_choice)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            show_shelf(shelf)
        elif choice == 2:
            code = input("Mã thuốc: ")
            name = input("Tên thuốc: ")
            qty_text = input("Số hộp: ")
            try:
                action, item = receive(shelf, code, name, qty_text)
                if action == "cộng":
                    print(f"Đã cộng thêm {item[0]}: còn {item[2]} hộp.")
                else:
                    print(f"Đã thêm mới {item[0]}: còn {item[2]} hộp.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == 3:
            code = input("Mã thuốc cần tra: ")
            checks_before = shelf.checks
            index = shelf.find(code)
            comparison_count = shelf.checks - checks_before
            if index is None:
                print(f"Không có thuốc này (so sánh {comparison_count} mã).")
            else:
                item = shelf.get(index)
                print(
                    f"Vị trí {index + 1}: {item[1]}, còn {item[2]} hộp "
                    f"(so sánh {comparison_count} mã)."
                )
        elif choice == 4:
            code = input("Mã thuốc: ")
            qty_text = input("Số hộp cần bán: ")
            try:
                item = sell(shelf, code, qty_text)
                print(f"Đã bán thuốc {item[0]}: còn {item[2]} hộp.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == 5:
            print("Đã đóng quầy. Chúc sức khỏe!")
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
