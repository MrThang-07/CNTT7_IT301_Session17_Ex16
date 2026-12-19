"""Đối soát giỏ hàng giữa ứng dụng và trang web Lazada."""


def _sorted_copy(cart):
    """Bản chép đã xếp tăng dần bằng insertion sort (không đụng vào giỏ gốc).

    Ý tưởng: chèn lần lượt từng phần tử vào đoạn đầu đã xếp.
    Độ phức tạp: tốt nhất O(n) (đã xếp), xấu nhất O(n^2); bộ nhớ phụ O(n).
    Giỏ gần xếp theo mã thì số lần dịch chuyển rất ít nên gần O(n).
    """
    items = cart[:]
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0 and items[j] > key:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = key
    return items


def same_items_v1(cart_a, cart_b):
    """Giải pháp 1: True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ.

    Ý tưởng: chép và xếp cả hai giỏ bằng insertion sort, rồi so từng vị trí.
    Độ phức tạp: tốt nhất O(n) (giỏ đã/gần xếp), xấu nhất O(n^2); bộ nhớ phụ O(n).
    """
    if len(cart_a) != len(cart_b):
        return False
    sorted_a = _sorted_copy(cart_a)
    sorted_b = _sorted_copy(cart_b)
    for i in range(len(sorted_a)):
        if sorted_a[i] != sorted_b[i]:
            return False
    return True


def same_items_v2(cart_a, cart_b):
    """Giải pháp 2: True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ.

    Ý tưởng: với mỗi món của giỏ A, tìm một món cùng mã CHƯA đánh dấu trong giỏ B rồi đánh dấu nó.
    Không tìm được thì False. Hai giỏ cùng độ dài nên ghép hết là khớp từng đôi một.
    Độ phức tạp: luôn O(n^2) khi hai giỏ khớp (mỗi món phải duyệt qua các ô đã đánh dấu từ đầu giỏ B),
    không phụ thuộc giỏ đã xếp hay chưa; bộ nhớ phụ O(n) cho mảng đánh dấu.
    """
    n = len(cart_a)
    if n != len(cart_b):
        return False
    used = [False] * n
    for item in cart_a:
        found = False
        for j in range(n):
            if not used[j] and cart_b[j] == item:
                used[j] = True
                found = True
                break
        if not found:
            return False
    return True


def compare_carts(cart_a, cart_b):
    """Dòng kết quả đối soát, dùng giải pháp đã chọn (giải pháp 1).

    Ý tưởng: kiểm tra số món trước, rồi mới đối soát chi tiết bằng same_items_v1.
    Độ phức tạp: như same_items_v1 (gần O(n) với giỏ gần xếp theo mã).
    """
    len_a = len(cart_a)
    len_b = len(cart_b)
    if len_a != len_b:
        return "Lệch số món: ứng dụng %d, web %d" % (len_a, len_b)
    if same_items_v1(cart_a, cart_b):
        return "Khớp %d món" % len_a
    return "Lệch món: cần đồng bộ lại"


if __name__ == "__main__":
    app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]
    web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]
    print(compare_carts(app, web), same_items_v1(app, web), same_items_v2(app, web))
    print(compare_carts(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))
    print(compare_carts(app, web[:4]))
    print(compare_carts([], []))
    print("Giỏ ứng dụng:", app)
