# Đề xuất và phân tích giải pháp: đối soát giỏ hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `same_items_v1` | `cart_a`, `cart_b`: `list` mã món (`str`), có thể trùng mã, có thể rỗng | `bool`: `True` nếu hai giỏ có đúng các món với đúng số lần | Bẫy 1 (khác thứ tự): `True`. Bẫy 2 (cùng mã, khác số lần): `False`. Bẫy 3: hai giỏ rỗng `True`, khác độ dài `False`. Bẫy 4: không sửa hai giỏ. Bẫy 5: giỏ 3.000 món gần xếp vẫn nhanh |
| `same_items_v2` | như trên | như trên | như trên (cùng kết quả trên mọi đầu vào) |
| `compare_carts` | như trên | `str`: `"Khớp n món"` hoặc `"Lệch món: cần đồng bộ lại"` | Bẫy 1: `"Khớp n món"`. Bẫy 2: `"Lệch món: cần đồng bộ lại"`. Bẫy 3: `"Khớp 0 món"` (hai giỏ rỗng), khác độ dài: `"Lệch số món: ứng dụng x, web y"`. Bẫy 4, 5: như trên |

## 2. Giải pháp 1: xếp bản chép rồi so từng vị trí

**Ý tưởng.** Chép mỗi giỏ ra một list mới, xếp bằng insertion sort. Hai giỏ có đúng các món như nhau (kể cả số lần) thì sau khi xếp sẽ giống hệt nhau, nên chỉ cần so từng vị trí. Giỏ gần xếp theo mã thì insertion sort gần như không phải dịch chuyển, chi phí gần O(n).

**Minh họa** (giỏ ở kịch bản dòng 1): `app = [203, 101, 101, 450, 377]`, `web = [101, 377, 203, 450, 101]` (viết gọn bỏ tiền tố `SKU`).
- Xếp bản chép: `app' = [101, 101, 203, 377, 450]`, `web' = [101, 101, 203, 377, 450]`.
- So từng vị trí: 5 cặp đều bằng nhau, kết quả `True`. Giỏ gốc không đổi.

**Giải thuật từng bước.**
- B1. Nếu hai giỏ khác độ dài thì trả `False`.
- B2. Chép `cart_a` thành `sorted_a` và xếp bằng insertion sort: với `i` từ 1 đến n-1, lấy `key = sorted_a[i]`, dịch các phần tử lớn hơn `key` sang phải một ô, đặt `key` vào chỗ trống.
- B3. Làm tương tự với `cart_b` được `sorted_b`.
- B4. Với `i` từ 0 đến n-1: nếu `sorted_a[i] != sorted_b[i]` thì trả `False`.
- B5. Trả `True`.

**Lưu đồ.**

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{len a != len b?}
    B -- Có --> F([Trả False])
    B -- Không --> C[Chép a, xếp insertion sort được sa]
    C --> D[Chép b, xếp insertion sort được sb]
    D --> E[i = 0]
    E --> G{i < n?}
    G -- Không --> T([Trả True])
    G -- Có --> H{sa i != sb i?}
    H -- Có --> F
    H -- Không --> I[i = i + 1]
    I --> G
```

## 3. Giải pháp 2: đánh dấu món đã ghép

**Ý tưởng.** Giữ một mảng `used` cùng độ dài giỏ B, ban đầu toàn `False`. Với mỗi món của giỏ A, tìm trong giỏ B một ô cùng mã mà chưa đánh dấu rồi đánh dấu ô đó. Nếu có món của A không tìm được ô để ghép thì hai giỏ lệch. Hai giỏ cùng độ dài và A ghép hết vào các ô khác nhau của B thì khớp từng đôi một, nên bẫy "khác số lần" bị bắt.

**Minh họa** (cùng giỏ dòng 1): `app = [203, 101, 101, 450, 377]`, `web = [101, 377, 203, 450, 101]`.
- 203 ghép với `web[2]`; 101 ghép với `web[0]`; 101 (thứ hai) ghép với `web[4]` (vì `web[0]` đã đánh dấu); 450 ghép với `web[3]`; 377 ghép với `web[1]`.
- Cả 5 món đều ghép được, mọi ô của `used` đều `True`, kết quả `True`. Không sửa hai giỏ.

**Giải thuật từng bước.**
- B1. Nếu hai giỏ khác độ dài thì trả `False`.
- B2. Tạo `used = [False] * n`.
- B3. Với mỗi `item` trong `cart_a`: đặt `found = False`; duyệt `j` từ 0 đến n-1, nếu `used[j]` là `False` và `cart_b[j] == item` thì gán `used[j] = True`, `found = True`, dừng vòng `j`.
- B4. Nếu `found` là `False` thì trả `False`.
- B5. Hết giỏ A thì trả `True`.

**Lưu đồ.**

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{len a != len b?}
    B -- Có --> F([Trả False])
    B -- Không --> C[used = n ô False]
    C --> D{Còn món item trong a?}
    D -- Không --> T([Trả True])
    D -- Có --> E[found = False, j = 0]
    E --> G{j < n và chưa found?}
    G -- Không --> K{found?}
    G -- Có --> H{used j là False và b j == item?}
    H -- Có --> I[used j = True, found = True]
    H -- Không --> J[j = j + 1]
    I --> G
    J --> G
    K -- Có --> D
    K -- Không --> F
```

## 4. Số phép so sánh và số đo

Quy ước đếm "phép so sánh": mỗi lần so hai mã món (`items[j] > key` khi xếp, `sorted_a[i] != sorted_b[i]` khi so, `cart_b[j] == item` ở giải pháp 2). Riêng giải pháp 2 còn có "lần duyệt ô" (kể cả ô đã đánh dấu bị bỏ qua, không so mã) nên ghi thêm. Giỏ gần xếp: giỏ A xếp theo mã, giỏ B giống A nhưng hoán đổi một cặp kề nhau. Giỏ xáo trộn: cả hai giỏ xáo bằng `random.Random(16)`. Mã món dạng `SKU00000`, mọi trường hợp đều khớp (kết quả `True`), thời gian là trung bình 20 lần gọi.

| Loại giỏ | n | Giải pháp 1: so sánh | Giải pháp 2: so sánh (duyệt ô) | Giải pháp 1: ms | Giải pháp 2: ms |
|---|---|---|---|---|---|
| Gần xếp | 500 | 1.499 | 501 (125.250) | 0,140 | 3,013 |
| Gần xếp | 1.000 | 2.999 | 1.001 (500.500) | 0,333 | 13,887 |
| Gần xếp | 2.000 | 5.999 | 2.001 (2.001.000) | 0,702 | 42,023 |
| Xáo trộn | 500 | 129.818 | 61.589 (125.250) | 8,941 | 4,739 |
| Xáo trộn | 1.000 | 507.028 | 251.210 (500.500) | 56,061 | 14,073 |
| Xáo trộn | 2.000 | 2.044.906 | 980.629 (2.001.000) | 155,448 | 58,026 |

Phiên bản Python, máy đo: Python 3.12.3, Linux x86_64, Intel Xeon 2,1 GHz. Số đo thời gian dao động giữa các lần chạy, nên chỉ nên đọc theo bậc độ lớn; số phép so sánh thì ổn định (mã đo trong `nghien_cuu.py`).

Nhận xét: với giỏ gần xếp, giải pháp 1 chỉ tăng gấp đôi khi n gấp đôi (tuyến tính), còn giải pháp 2 tăng gấp khoảng 4 (bậc hai) vì số lần duyệt ô vẫn là n(n+1)/2 dù số phép so sánh mã chỉ khoảng n. Với giỏ xáo trộn cả hai đều bậc hai, giải pháp 1 phải xếp hai giỏ nên chậm hơn khoảng 2 đến 4 lần.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | Tốt nhất O(n) (giỏ đã xếp hoặc gần xếp), xấu nhất O(n²) (giỏ ngược thứ tự hoặc xáo trộn) | Tốt nhất và xấu nhất đều O(n²) khi hai giỏ khớp (mỗi món duyệt từ đầu giỏ B qua cả các ô đã đánh dấu) |
| Bộ nhớ phụ (Big-O) | O(n): hai bản chép | O(n): mảng `used` |
| Kết quả đo | Gần xếp n = 2.000: 0,7 ms; xáo trộn n = 2.000: 155 ms | Gần xếp n = 2.000: 42 ms; xáo trộn n = 2.000: 58 ms |
| Dễ đọc, dễ bảo trì | Hơi dài (thêm hàm phụ xếp), nhưng ý tưởng "xếp rồi so" quen thuộc và hàm xếp dùng lại được | Ngắn, trực quan, nhưng phải để ý cờ `found` và vòng lặp lồng nhau |
| Phù hợp bối cảnh | Rất phù hợp: giỏ gần xếp theo mã và hàng triệu lần đối soát nên cần gần tuyến tính | Kém: luôn bậc hai, giỏ 3.000 món nhân hàng triệu cặp sẽ làm ùn hàng chờ thanh toán |

## 6. Lựa chọn và lý do

Chọn **giải pháp 1** cho `compare_carts`. Lý do dựa trên bảng so sánh: bối cảnh nói phần lớn giỏ gần như đã xếp theo mã, mà insertion sort trên dữ liệu gần xếp chạy gần O(n); ở n = 2.000, giải pháp 1 mất khoảng 0,7 ms còn giải pháp 2 khoảng 42 ms (chậm hơn khoảng 60 lần), và khoảng cách còn nới rộng khi n tăng. Bẫy 5 (3.000 món, gọi 20 lần dưới 1 giây) cũng chỉ giải pháp 1 đạt thoải mái.

**Nếu giỏ luôn xáo trộn thì lựa chọn có đổi.** Khi đó giải pháp 1 mất lợi thế gần xếp, trở thành O(n²) và còn phải xếp hai giỏ (n = 2.000: khoảng 2.045.000 phép so sánh, 155 ms), trong khi giải pháp 2 chỉ khoảng 981.000 phép so sánh, 58 ms. Hai bên cùng bậc hai nhưng giải pháp 2 có hằng số nhỏ hơn khoảng 2 đến 3 lần, nên nên chọn giải pháp 2. (Với giỏ xáo trộn thật sự lớn thì cả hai đều không đủ tốt, cần thuật toán xếp O(n log n) hoặc bảng băm, nhưng bài này chưa cho dùng.)

## 7. Chạy tay

Cặp giỏ ở dòng thứ hai của kịch bản: `A = [101, 101, 203]`, `B = [101, 203, 203]` (viết gọn bỏ tiền tố `SKU`). Cùng độ dài 3, nên qua B1.

**Giải pháp 1.**
- Xếp A: i = 1, key = 101, so `A[0] = 101 > 101`? Không (1 phép so sánh). i = 2, key = 203, so `A[1] = 101 > 203`? Không (1 phép). Bản chép `A' = [101, 101, 203]`, tổng 2 phép.
- Xếp B: i = 1, key = 203, so `B[0] = 101 > 203`? Không (1 phép). i = 2, key = 203, so `B[1] = 203 > 203`? Không (1 phép). Bản chép `B' = [101, 203, 203]`, tổng 2 phép.
- So từng vị trí: vị trí 0 là 101 và 101, bằng nhau (1 phép). Vị trí 1 là 101 và 203, khác nhau (1 phép), trả `False` ngay.
- Tổng: 2 + 2 + 2 = **6 phép so sánh**. Kết quả `False`, dòng in: `Lệch món: cần đồng bộ lại`.

**Giải pháp 2.** `used = [F, F, F]`.
- Món A[0] = 101: ô 0 chưa đánh dấu, `B[0] = 101` bằng (1 phép). Đánh dấu, `used = [T, F, F]`.
- Món A[1] = 101: ô 0 đã đánh dấu, bỏ qua (không so mã). Ô 1: `B[1] = 203` khác 101 (1 phép). Ô 2: `B[2] = 203` khác 101 (1 phép). Hết giỏ B mà không tìm được, `found = False`, trả `False`.
- Tổng: 1 + 2 = **3 phép so sánh** (và 4 lần duyệt ô). Kết quả `False`, dòng in: `Lệch món: cần đồng bộ lại`.

Hai giải pháp cùng kết quả `False`, khớp với `python doi_soat_gio.py`.
