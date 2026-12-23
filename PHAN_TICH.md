# Phân tích và thiết kế: lịch suất chiếu Galaxy

- Họ tên: Trịnh Huy Hoàng
- Lớp: CNTT1

## 1. Input / Output

Mỗi suất là list `[mã, tên phim, giờ "HH:MM", số ghế trống]`. Mã suất không phân biệt hoa thường (đổi sang in hoa). Lỗi dữ liệu là `ValueError` ở hàm nghiệp vụ; `main.py` bắt và in `Lỗi: <thông báo>`.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu (`sort_shows`) | Lựa chọn menu phụ `str`: `1` theo giờ, `2` theo ghế trống | Mỗi suất một dòng `S2 \| 09:15 \| Lật Mặt 8 \| 120 ghế trống`, suất 0 ghế in `Hết vé`, cuối danh sách in `(xếp xong sau 3 lượt)` | Menu phụ sai (ví dụ `3`): `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` (không có "Lỗi:"). Bẫy 1: S1 và S5 cùng 42 ghế thì S1 trước (cùng khóa theo mã). Bẫy 2: lịch đã xếp chạy 1 lượt, lệch một cặp kề nhau chạy 2 lượt. Bẫy 5: xem hai cách liên tiếp, lịch gốc vẫn theo thứ tự nhập. |
| 2. Thêm suất (`add_show`, `check_time`) | `code: str`, `film: str`, `time_text: str`, `seats_text: str` | `Đã thêm suất S6` | Bẫy 3: giờ `07:59`, `24:00`, `9:15`, `09:60`, `09-15`, chữ báo `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`. Mã trống hoặc trùng: `Lỗi: Mã suất trống hoặc đã có: S1`. Tên trống: `Lỗi: Tên phim không được để trống`. Ghế ngoài 0 đến 200, thập phân hoặc chữ: `Lỗi: Số ghế phải là số nguyên từ 0 đến 200`. Lỗi thì lịch không đổi. |
| 3. Đặt vé (`book`, `find_show`) | `code: str`, `qty_text: str` | `Đặt vé thành công. Còn 0 ghế` | Bẫy 4: suất hết vé hoặc đặt quá số ghế: `Lỗi: Suất S3 chỉ còn 0 ghế`; đặt 0 hoặc 11 vé hay không phải số: `Lỗi: Số vé phải từ 1 đến 10`; mã không có: `Lỗi: Không có suất S9`. Mọi lỗi đều không đổi số ghế. |
| 4. Thoát | (không) | `Tạm biệt!` | Chọn ngoài 1 đến 4: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Thứ tự kiểm tra khi nhiều dữ liệu cùng sai (đề không quy định, mình chọn theo thứ tự nhập):
- `add_show`: mã (trống hoặc đã có), rồi tên phim, rồi giờ, rồi ghế.
- `book`: mã suất tồn tại, rồi số vé hợp lệ, rồi đủ ghế.

## 2. Luồng chương trình (cả menu phụ)

```text
shows = make_shows(); lặp mãi:
    in menu chính; đọc lựa chọn (hết dữ liệu nhập thì coi như 4)
    thử:
        1 -> in menu phụ; đọc lựa chọn phụ
             "1" -> mode = "gio";  "2" -> mode = "ghe"
             khác -> in "Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2." rồi quay lại menu chính
             rows, so_luot = sort_shows(shows, mode)     # bản chép, shows giữ nguyên
             in từng suất trong rows; in "(xếp xong sau so_luot lượt)"
        2 -> đọc mã, tên phim, giờ, ghế (đọc đủ cả bốn rồi mới kiểm tra)
             in "Đã thêm suất " + add_show(shows, mã, tên, giờ, ghế)
        3 -> đọc mã suất, số vé
             in "Đặt vé thành công. Còn k ghế" với k = book(shows, mã, số vé)
        4 -> in "Tạm biệt!"; thoát vòng lặp
        khác -> in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
    nếu ValueError -> in "Lỗi: <thông báo>" rồi quay lại menu (không dừng chương trình)
```

Chức năng 2 và 3 đọc đủ mọi thông tin trước khi kiểm tra, để các phím gõ vào không bị lệch dòng khi dữ liệu sai.

## 3. Hàm so sánh cho hai cách xếp

`dung_truoc(a, b, mode)` trả `True` nếu suất `a` phải đứng trước suất `b`:

| mode | Điều kiện a đứng trước b |
|---|---|
| `"gio"` (giờ tăng dần) | `a.giờ < b.giờ`; nếu cùng giờ thì `a.mã < b.mã` |
| `"ghe"` (ghế trống giảm dần) | `a.ghế > b.ghế`; nếu cùng số ghế thì `a.mã < b.mã` |

Giờ `HH:MM` luôn đủ 5 ký tự (08:00 đến 23:59) nên so sánh chuỗi cũng là so sánh giờ. Mã suất là duy nhất nên hai suất không bao giờ "bằng nhau hoàn toàn", thứ tự là toàn phần. Bubble sort chỉ đổi chỗ khi suất bên sau **phải đứng trước** suất bên trước (so sánh chặt), nên không đổi chỗ vô ích.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

Giải thuật `sort_shows(shows, mode)`:
- B1. Chép lịch: `rows` là bản chép của `shows` (lịch gốc không bị sửa). `so_luot = 0`.
- B2. Với `luot = 0, 1, ..., n - 1`: tăng `so_luot`, đặt cờ `da_doi = False`.
- B3. Duyệt `j = 0` đến `n - 2 - luot`: nếu `dung_truoc(rows[j + 1], rows[j])` thì đổi chỗ hai suất và đặt `da_doi = True`. (Sau mỗi lượt, phần tử cuối của đoạn chưa xếp đã đúng chỗ nên đoạn duyệt ngắn dần.)
- B4. Nếu `da_doi` là `False` (cả lượt không đổi chỗ) thì dừng ngay: đã xếp xong. Ngược lại sang lượt kế.
- B5. Trả về `(rows, so_luot)`. Lịch rỗng không chạy lượt nào, trả `([], 0)`.

Lưu đồ:

```text
[Bắt đầu]
   |
   v
rows = bản chép của shows; so_luot = 0; luot = 0
   |
   v
+-> luot < n ?  --không--> [Trả về (rows, so_luot)]
|      |có
|      v
|   so_luot += 1; da_doi = False; j = 0
|      |
|      v
|   +-> j <= n - 2 - luot ?  --không--+
|   |      |có                        |
|   |      v                          |
|   |   rows[j+1] phải đứng trước rows[j]?
|   |      |có                |không  |
|   |      v                  |       |
|   |   đổi chỗ; da_doi = True|       |
|   |      |                  |       |
|   |      +--------+---------+       |
|   |               v                 |
|   +-------------- j += 1            |
|                                     v
|                          da_doi == False ? --có--> [Trả về (rows, so_luot)]
|                                     |không
|                                     v
+------------------------------- luot += 1
```

Chạy tay xếp theo giờ trên 5 suất mẫu. Ban đầu (thứ tự nhập): `S1 19:30, S2 09:15, S3 14:00, S4 10:45, S5 21:50`.

| Lượt | Các lần đổi chỗ trong lượt | List sau lượt (theo mã) | Cờ `da_doi` |
|---|---|---|---|
| 1 (duyệt 4 cặp) | S1 và S2 (19:30 > 09:15), S1 và S3 (19:30 > 14:00), S1 và S4 (19:30 > 10:45); cặp S1, S5 giữ nguyên | S2, S3, S4, S1, S5 | True |
| 2 (duyệt 3 cặp) | S3 và S4 (14:00 > 10:45) | S2, S4, S3, S1, S5 | True |
| 3 (duyệt 2 cặp) | không đổi chỗ nào | S2, S4, S3, S1, S5 | False, dừng |

Kết quả 09:15 (S2), 10:45 (S4), 14:00 (S3), 19:30 (S1), 21:50 (S5), xếp xong sau **3 lượt**, đúng với màn hình mẫu. Xếp theo ghế trống làm tương tự: lượt 1 đổi (S1, S2) và (S4, S5), lượt 2 đổi (S3, S5), lượt 3 không đổi, ra S2, S1, S5, S3, S4 sau 3 lượt.

**Vì sao lượt cuối không đổi chỗ mà vẫn phải chạy:** sau lượt 2 list đã đúng thứ tự, nhưng chương trình chưa biết điều đó. Chỉ có một lượt duyệt qua các cặp mà không thấy cặp nào sai thứ tự mới chứng minh được list đã xếp. Lượt 3 chính là lượt kiểm chứng đó: cờ vẫn `False` sau khi duyệt hết nên dừng. Vì vậy lịch đã xếp sẵn vẫn tốn đúng 1 lượt (n - 1 phép so sánh), lệch một cặp kề nhau tốn 2 lượt, và không bao giờ cần quá n lượt.

Độ phức tạp: xấu nhất và trung bình O(n²) so sánh (lịch xếp ngược), tốt nhất O(n) (lịch đã xếp, 1 lượt); bộ nhớ phụ O(n) cho bản chép, nên lịch gốc không bị đổi.
