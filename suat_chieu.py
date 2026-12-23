"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    loi = ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    gio = text.strip()
    # Đúng 5 ký tự, dấu hai chấm ở giữa, còn lại là chữ số ASCII (loại "9:15", "09-15", "ab:cd", "")
    if len(gio) != 5 or gio[2] != ":":
        raise loi
    gio_so, phut_so = gio[:2], gio[3:]
    if not (gio_so.isascii() and gio_so.isdigit() and phut_so.isascii() and phut_so.isdigit()):
        raise loi
    if not (8 <= int(gio_so) <= 23 and 0 <= int(phut_so) <= 59):    # 08:00 đến 23:59
        raise loi
    return gio


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip().upper()
    for show in shows:
        if show[0] == code:
            return show
    raise ValueError("Không có suất " + code)


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = code.strip().upper()
    for show in shows:                                   # mã trống hoặc đã có (không phân biệt hoa thường)
        if show[0] == code:
            raise ValueError("Mã suất trống hoặc đã có: " + code)
    if code == "":
        raise ValueError("Mã suất trống hoặc đã có: " + code)
    film = film.strip()
    if film == "":
        raise ValueError("Tên phim không được để trống")
    time_text = check_time(time_text)
    seats_text = seats_text.strip()
    if not (seats_text.isascii() and seats_text.isdigit()) or int(seats_text) > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    # Kiểm tra xong hết mới thêm: lỗi ở bất kỳ bước nào thì lịch không đổi.
    shows.append([code, film, time_text, int(seats_text)])
    return code


def dung_truoc(a, b, mode):
    """True nếu suất a phải đứng trước suất b. Mã suất là duy nhất nên không bao giờ hai suất "bằng nhau"."""
    if mode == "gio":
        if a[2] != b[2]:
            return a[2] < b[2]          # giờ tăng dần ("HH:MM" cùng độ dài nên so chuỗi cũng là so giờ)
    else:
        if a[3] != b[3]:
            return a[3] > b[3]          # ghế trống giảm dần
    return a[0] < b[0]                  # cùng khóa: mã nhỏ hơn đứng trước


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError("mode phải là 'gio' hoặc 'ghe'")
    rows = [show[:] for show in shows]  # bản chép: không đụng tới lịch gốc theo thứ tự nhập
    n = len(rows)
    so_luot = 0
    for luot in range(n):               # tối đa n lượt; thực tế thường dừng sớm nhờ cờ
        so_luot += 1
        da_doi = False                  # cờ: lượt này có đổi chỗ không
        for j in range(n - 1 - luot):   # sau mỗi lượt, phần tử cuối của đoạn chưa xếp đã đúng chỗ
            if dung_truoc(rows[j + 1], rows[j], mode):      # cặp kề nhau sai thứ tự (bên sau phải đứng trước)
                rows[j], rows[j + 1] = rows[j + 1], rows[j]
                da_doi = True
        if not da_doi:                  # lượt không đổi chỗ nào: đã xếp xong, dừng sớm
            break
    return rows, so_luot


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)                       # không có suất thì ValueError ngay
    qty_text = qty_text.strip()
    if not (qty_text.isascii() and qty_text.isdigit()) or not 1 <= int(qty_text) <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(qty_text)
    if qty > show[3]:                                   # đặt quá số ghế: từ chối, chưa trừ ghế nào
        raise ValueError("Suất %s chỉ còn %d ghế" % (show[0], show[3]))
    show[3] -= qty
    return show[3]
