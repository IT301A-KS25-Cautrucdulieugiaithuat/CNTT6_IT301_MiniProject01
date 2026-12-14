"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def _lay_het_list(hang):
    while len(hang) > 0:
        hang.pop(0)


def _lay_het_linked(hang):
    while not hang.is_empty():
        hang.dequeue()


def _lay_het_deque(hang):
    while len(hang) > 0:
        hang.popleft()


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []
    for n in cac_n:
        hang_list = list(range(n))
        hang_linked = LinkedQueue()
        hang_deque = deque(range(n))
        for value in range(n):
            hang_linked.enqueue(value)

        # Chỉ bấm giờ thao tác lấy hết; phần dựng dữ liệu nằm ngoài phép đo.
        thoi_gian_list = timeit.timeit(lambda: _lay_het_list(hang_list), number=1) * 1000
        thoi_gian_linked = timeit.timeit(lambda: _lay_het_linked(hang_linked), number=1) * 1000
        thoi_gian_deque = timeit.timeit(lambda: _lay_het_deque(hang_deque), number=1) * 1000
        ket_qua.append((n, round(thoi_gian_list, 1), round(thoi_gian_linked, 1), round(thoi_gian_deque, 1)))
    return ket_qua
