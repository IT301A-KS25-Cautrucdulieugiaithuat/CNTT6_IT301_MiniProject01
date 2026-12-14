"""Các kiểm thử tự viết cho cấu trúc dữ liệu và lịch sạc của nhóm A."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def assert_raises(error_type, message, action):
    try:
        action()
    except error_type as error:
        assert str(error) == message
        return
    assert False, "không phát sinh ngoại lệ như mong đợi"


def test_queue_fifo_va_them_sau_khi_rong():
    queue = LinkedQueue()
    queue.enqueue("A")
    queue.enqueue("B")
    assert queue.peek() == "A"
    assert queue.dequeue() == "A"
    assert queue.dequeue() == "B"
    assert queue.is_empty()
    assert queue.size() == 0
    assert queue.head is None and queue.tail is None
    queue.enqueue("C")
    assert queue.dequeue() == "C"
    assert queue.size() == 0


def test_queue_roi_hang_dau_giua_cuoi_va_duy_nhat():
    queue = LinkedQueue()
    for value in ["A", "B", "C"]:
        queue.enqueue(value)
    assert queue.roi_hang("A") is True
    assert queue.to_list() == ["B", "C"]
    assert queue.roi_hang("C") is True
    assert queue.tail.value == "B"
    assert queue.roi_hang("B") is True
    assert queue.head is None and queue.tail is None and queue.size() == 0
    assert queue.roi_hang("missing") is False


def test_queue_bao_loi_khi_rong():
    queue = LinkedQueue()
    assert_raises(IndexError, "hàng đợi rỗng", queue.dequeue)
    assert_raises(IndexError, "hàng đợi rỗng", queue.peek)


def test_stack_lifo_clear_va_hang_rong():
    stack = LinkedStack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert stack.peek() == 3
    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.size() == 1
    stack.clear()
    assert stack.is_empty() and stack.size() == 0
    assert_raises(IndexError, "ngăn xếp rỗng", stack.pop)
    assert_raises(IndexError, "ngăn xếp rỗng", stack.peek)


def test_lich_dat_trung_va_huy():
    schedule = LichSac()
    schedule.dat_lich("A")
    schedule.dat_lich("B")
    assert_raises(ValueError, "Xe đã có lịch sạc", lambda: schedule.dat_lich("A"))
    assert schedule.huy_lich("A") is True
    assert schedule.ds_lich == ["B"]
    assert schedule.huy_lich("missing") is False


def test_lich_hoan_tac_va_lam_lai_dat_lich():
    schedule = LichSac()
    schedule.dat_lich("A")
    assert schedule.hoan_tac() == "A"
    assert schedule.ds_lich == []
    assert schedule.lam_lai() == "A"
    assert schedule.ds_lich == ["A"]
    assert schedule.hoan_tac() == "A"
    assert schedule.hoan_tac() is None


def test_lich_hoan_tac_huy_dung_vi_tri_va_xoa_lam_lai_khi_co_thao_tac_moi():
    schedule = LichSac()
    schedule.dat_lich("A")
    schedule.dat_lich("B")
    schedule.dat_lich("C")
    assert schedule.huy_lich("B") is True
    assert schedule.ds_lich == ["A", "C"]
    assert schedule.hoan_tac() == "B"
    assert schedule.ds_lich == ["A", "B", "C"]
    assert schedule.lam_lai() == "B"
    assert schedule.ds_lich == ["A", "C"]
    assert schedule.hoan_tac() == "B"
    schedule.dat_lich("D")
    assert schedule.lam_lai() is None
    assert schedule.ds_lich == ["A", "B", "C", "D"]
