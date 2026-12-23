"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        # Chức năng 1: Xem thứ tự lên máy bay.
        if choice == "1":
            ordered = boarding_order(passengers)

            if len(ordered) == 0:
                print("Không còn khách chờ")
            else:
                for index, passenger in enumerate(ordered, start=1):
                    ticket, group, seat = passenger
                    print(f"{index}. {ticket} | {group} | ghế {seat}")

        # Chức năng 2: Check-in hành khách.
        elif choice == "2":
            ticket = input("Mã vé: ")
            group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            seat = input("Ghế: ")

            try:
                result = check_in(passengers, ticket, group, seat)
                print(f"Đã check-in {result}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Mời khách lên máy bay.
        elif choice == "3":
            k_text = input("Số khách cần mời: ")

            try:
                tickets = board(passengers, k_text)
                print("Mời lên máy bay: " + ", ".join(tickets))
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 4: Thoát chương trình.
        elif choice == "4":
            print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
            break

        # Trường hợp nhập lựa chọn không hợp lệ.
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()