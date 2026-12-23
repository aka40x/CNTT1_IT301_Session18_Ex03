"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def in_suat(show):
    """In một dòng suất chiếu; 0 ghế thì in Hết vé."""
    ma, phim, gio, ghe = show
    tinh_trang = "Hết vé" if ghe == 0 else "%d ghế trống" % ghe
    print("%s | %s | %s | %s" % (ma, gio, phim, tinh_trang))


def xem_suat(shows):
    """Chức năng 1: menu phụ chọn cách xếp, rồi in lịch (lịch gốc không đổi)."""
    print("1. Theo giờ chiếu")
    print("2. Theo ghế trống")
    choice = input("Xếp theo (1-2): ").strip()
    if choice == "1":
        mode = "gio"
    elif choice == "2":
        mode = "ghe"
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
        return
    rows, so_luot = sort_shows(shows, mode)
    for show in rows:
        in_suat(show)
    print("(xếp xong sau %d lượt)" % so_luot)


def them_suat(shows):
    """Chức năng 2: đọc đủ bốn thông tin rồi mới kiểm tra, để các phím gõ vào không bị lệch khi có lỗi."""
    code = input("Mã suất: ")
    film = input("Tên phim: ")
    time_text = input("Giờ chiếu (HH:MM): ")
    seats_text = input("Số ghế trống: ")
    print("Đã thêm suất " + add_show(shows, code, film, time_text, seats_text))


def dat_ve(shows):
    """Chức năng 3: đặt vé cho một suất."""
    code = input("Mã suất: ")
    qty_text = input("Số vé: ")
    print("Đặt vé thành công. Còn %d ghế" % book(shows, code, qty_text))


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:                                # hết dữ liệu nhập: thoát gọn
            choice = "4"
        try:
            if choice == "1":
                xem_suat(shows)
            elif choice == "2":
                them_suat(shows)
            elif choice == "3":
                dat_ve(shows)
            elif choice == "4":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:                     # lỗi dữ liệu: báo rồi quay lại menu, không dừng chương trình
            print("Lỗi: " + str(error))
        except EOFError:                                # cạn dữ liệu nhập giữa chừng: quay lại để thoát ở vòng sau
            print()


if __name__ == "__main__":
    main()
