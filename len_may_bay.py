"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat = text.strip().upper()

    # Kiểm tra độ dài và chữ cái cuối của mã ghế.
    if len(seat) < 2 or not seat[:-1].isdigit() or seat[-1] not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    row = int(seat[:-1])
    letter = seat[-1]

    # Kiểm tra hàng ghế từ 1 đến 40.
    if row < 1 or row > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    group = name.strip().lower()

    # Duyệt danh sách nhóm để tìm vị trí tương ứng.
    for index, item in enumerate(GROUPS):
        if group == item.lower():
            return index

    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = ticket.strip().upper()

    # Kiểm tra mã vé phải có dạng VJ và 4 chữ số.
    if len(ticket) != 6 or not ticket.startswith("VJ") or not ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    # Chuẩn hóa và kiểm tra nhóm.
    rank = group_rank(group)
    group_name = GROUPS[rank]

    # Chuẩn hóa và kiểm tra ghế.
    row, letter = parse_seat(seat)
    seat_name = str(row) + letter

    # Kiểm tra mã vé đã tồn tại chưa.
    for passenger in passengers:
        if passenger[0] == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")

    # Kiểm tra ghế đã có người ngồi chưa.
    for passenger in passengers:
        if passenger[2].upper() == seat_name:
            raise ValueError(f"Ghế {seat_name} đã có người")

    # Thêm hành khách mới vào danh sách.
    passengers.append([ticket, group_name, seat_name])

    return ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Tạo bản sao danh sách, không làm thay đổi danh sách gốc.
    result = [passenger[:] for passenger in passengers]

    # Insertion sort theo ba tiêu chí:
    # Nhóm tăng dần, hàng ghế giảm dần, chữ ghế tăng dần.
    for i in range(1, len(result)):
        current = result[i]

        current_rank = group_rank(current[1])
        current_row, current_letter = parse_seat(current[2])

        j = i - 1

        while j >= 0:
            previous = result[j]

            previous_rank = group_rank(previous[1])
            previous_row, previous_letter = parse_seat(previous[2])

            # Khóa so sánh: nhóm tăng, hàng giảm, chữ ghế tăng.
            current_key = (current_rank, -current_row, current_letter)
            previous_key = (previous_rank, -previous_row, previous_letter)

            if previous_key > current_key:
                result[j + 1] = result[j]
                j -= 1
            else:
                break

        result[j + 1] = current

    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    # Chuyển số khách cần mời sang số nguyên.
    try:
        k = int(k_text.strip())
    except (ValueError, AttributeError):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")

    total = len(passengers)

    # Kiểm tra số khách cần mời.
    if k < 1 or k > total:
        raise ValueError(f"Số khách phải từ 1 đến {total}")

    # Lấy danh sách theo đúng thứ tự lên máy bay.
    ordered = boarding_order(passengers)

    # Chọn k khách đầu tiên.
    selected = ordered[:k]

    # Lấy mã vé của các khách được mời.
    tickets = [passenger[0] for passenger in selected]

    # Xóa những khách đã được mời khỏi danh sách chờ.
    for passenger in selected:
        passengers.remove(passenger)

    return tickets