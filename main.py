from dat_coc import make_list, to_text, normalize_code, valid_code

MENU = '''===== CELLPHONES - ĐẶT CỌC TRƯỚC =====
1. Xem danh sách
2. Khách đặt cọc
3. Chèn khách ưu tiên
4. Hủy suất theo vị trí
5. Thoát'''


def read_position(prompt, limit):
    try:
        k = int(input(prompt))
        if 1 <= k <= limit:
            return k
    except ValueError:
        pass
    print(f'Vị trí không hợp lệ. Vui lòng nhập từ 1 đến {limit}.')
    return None


def read_code(customers):
    code = normalize_code(input('Mã khách: '))
    if not valid_code(code):
        print('Mã khách không hợp lệ.')
        return None
    if customers.contains(code):
        print('Mã khách đã tồn tại.')
        return None
    return code


def main():
    customers = make_list()
    while True:
        print(MENU)
        choice = input('Chọn chức năng (1-5): ').strip()
        if choice == '1':
            print('1. Toàn bộ  2. Một trang 3 khách')
            mode = input('Chọn cách xem: ').strip()
            if mode == '1':
                print(to_text(customers))
                print(f'Tổng: {len(customers)} khách')
            elif mode == '2':
                if not len(customers):
                    print('Danh sách trống.')
                    continue
                k = read_position('Từ vị trí: ', len(customers))
                if k is not None:
                    for position, code in customers.page(k):
                        print(f'{position}. {code}')
            else:
                print('Lựa chọn không hợp lệ.')
        elif choice in ('2', '3'):
            code = read_code(customers)
            if code is None:
                continue
            k = len(customers) + 1 if choice == '2' else read_position('Vị trí chèn: ', len(customers) + 1)
            if k is not None:
                customers.insert_at(k, code)
                if choice == '2':
                    print(f'Đã nhận cọc của {code}, vị trí {k}.')
                else:
                    print(f'Đã chèn khách {code} vào vị trí {k}.')
        elif choice == '4':
            if not len(customers):
                print('Danh sách trống.')
                continue
            k = read_position('Vị trí hủy: ', len(customers))
            if k is not None:
                code = customers.remove_at(k)
                print(f'Đã hủy suất của {code}, vị trí {k}.')
        elif choice == '5':
            print('Tạm biệt!')
            break
        else:
            print('Lựa chọn không hợp lệ.')
        print()


if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nĐã thoát chương trình.')
