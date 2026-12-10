import subprocess
import sys
from pathlib import Path
from dat_coc import PreorderList, make_list, to_text


def check():
    a = make_list()
    assert len(a) == 5 and a.get(1) == 'KH101' and a.get(5) == 'KH105'
    print('1. Khởi tạo và get: PASS')
    a.insert_at(1, 'KH100'); a.insert_at(3, 'KH110')
    assert a.get(1) == 'KH100' and a.get(3) == 'KH110'
    print('2. Chèn đầu và giữa: PASS')
    a.insert_at(len(a)+1, 'KH111'); a.append('KH112')
    assert a.tail.value == 'KH112' and a.remove_at(len(a)) == 'KH112'
    assert a.tail.value == 'KH111' and a.tail.next is None
    print('3. Chèn và hủy cuối: PASS')
    while len(a):
        a.remove_at(1)
    assert a.head is None and a.tail is None
    a.append('KH999'); assert a.head is a.tail
    assert a.remove_at(1) == 'KH999' and a.tail is None
    print('4. Danh sách rỗng: PASS')
    a = make_list(); assert list(a.page(4)) == [(4,'KH104'),(5,'KH105')]
    for k in (0,6):
        try: a.get(k)
        except IndexError: pass
        else: raise AssertionError('Vị trí sai')
    print('5. Phân trang và giới hạn: PASS')
    data = '1\n1\n1\n2\n4\n1\nx\n2\nkh106\n2\nabc\n3\nKH101\n3\nKH107\n0\n4\nx\n9\n5\n'
    result = subprocess.run([sys.executable, str(Path(__file__).with_name('main.py'))], input=data, text=True, capture_output=True, encoding='utf-8', env={**__import__('os').environ, 'PYTHONIOENCODING':'utf-8'}, check=True)
    for expected in ('Tổng: 5 khách','4. KH104','5. KH105','Đã nhận cọc của KH106, vị trí 6.','Lựa chọn không hợp lệ.','Mã khách không hợp lệ.','Mã khách đã tồn tại.','từ 1 đến 7','từ 1 đến 6','Tạm biệt!'):
        assert expected in result.stdout, expected
    print('6. CLI: PASS')


if __name__ == '__main__':
    check()
