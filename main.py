"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def print_table(rows):
    """In bảng số đo kèm tỉ lệ so với n trước đó."""
    print("n | list (ms) | danh sách liên kết (ms)")
    prev1 = 0
    prev2 = 0
    for i in range(len(rows)):
        n, t1, t2 = rows[i]
        if i == 0:
            print(f"{n} | {t1:.2f} | {t2:.2f}")
        else:
            print(f"{n} | {t1:.2f} (x{t1 / prev1:.1f}) | {t2:.2f} (x{t2 / prev2:.1f})")
        prev1 = t1
        prev2 = t2


def bench_menu():
    """Chức năng 4: chọn phép đo rồi in bảng."""
    print("1. Thêm vào đầu  2. Đọc theo vị trí")
    chon = input("Chọn phép đo: ").strip()
    if chon == "1":
        print_table(bench_front(FRONT_SIZES))
    elif chon == "2":
        print_table(bench_index(INDEX_SIZES))
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            s = input("Số thông báo: ")
            try:
                ds = latest(feed, s)
                for i in range(len(ds)):
                    print(f"{i + 1}. {ds[i]}")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "2":
            s = input("Nội dung: ")
            try:
                push(feed, s)
                print(f"Đã thêm. Có {feed.size} thông báo.")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "3":
            s = input("Thứ tự: ")
            try:
                print(notice_at(feed, s))
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "4":
            bench_menu()
        elif chon == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
