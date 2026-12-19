"""Đếm số phép so sánh và đo thời gian của hai giải pháp (phục vụ PHAN_TICH.md)."""
import platform
import random
import timeit
from doi_soat_gio import same_items_v1, same_items_v2


def count_v1(cart_a, cart_b):
    """Bản đếm của giải pháp 1: số phép so sánh phần tử (xếp hai giỏ + so từng vị trí)."""
    cnt = 0

    def sort_count(cart):
        nonlocal cnt
        items = cart[:]
        for i in range(1, len(items)):
            key = items[i]
            j = i - 1
            while j >= 0:
                cnt += 1
                if items[j] > key:
                    items[j + 1] = items[j]
                    j -= 1
                else:
                    break
            items[j + 1] = key
        return items

    sa, sb = sort_count(cart_a), sort_count(cart_b)
    for i in range(len(sa)):
        cnt += 1
        if sa[i] != sb[i]:
            break
    return cnt


visits = 0


def count_v2(cart_a, cart_b):
    """Bản đếm của giải pháp 2: số phép so sánh cart_b[j] == item."""
    global visits
    cnt = 0
    visits = 0
    n = len(cart_a)
    used = [False] * n
    for item in cart_a:
        found = False
        for j in range(n):
            visits += 1
            if not used[j]:
                cnt += 1
                if cart_b[j] == item:
                    used[j] = True
                    found = True
                    break
        if not found:
            return cnt
    return cnt


def make(n, kind):
    a = ["SKU%05d" % k for k in range(n)]
    b = a[:]
    rng = random.Random(16)
    if kind == "gần xếp":
        b[10], b[11] = b[11], b[10]
    else:
        rng.shuffle(a)
        rng.shuffle(b)
    return a, b


if __name__ == "__main__":
    print(platform.python_version(), platform.platform(), platform.processor())
    for kind in ("gần xếp", "xáo trộn"):
        for n in (500, 1000, 2000):
            a, b = make(n, kind)
            assert same_items_v1(a, b) and same_items_v2(a, b)
            c1, c2 = count_v1(a, b), count_v2(a, b)
            t1 = timeit.timeit(lambda: same_items_v1(a, b), number=20) / 20 * 1000
            t2 = timeit.timeit(lambda: same_items_v2(a, b), number=20) / 20 * 1000
            print(f"{kind} n={n}: so sánh v1={c1} v2={c2} (duyệt ô {visits}) | ms v1={t1:.3f} v2={t2:.3f}")
    # chạy tay
    for name, f in (("v1", count_v1), ("v2", count_v2)):
        print(name, f(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))
