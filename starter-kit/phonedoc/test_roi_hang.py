"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")
    ket_qua = q.roi_hang("C")
    assert ket_qua is True
    assert q.size() == 2
    assert q.head.value == "A"
    assert q.tail.value == "B"
    assert q.to_list() == ["A", "B"]
    q.enqueue("D")
    assert q.size() == 3
    assert q.tail.value == "D"
    assert q.to_list() == ["A", "B", "D"]

def test_roi_may_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    ket_qua = q.roi_hang("A")
    assert ket_qua is True
    assert q.size() == 1
    assert q.to_list() == ["B"]
    assert q.dequeue() == "B"
    assert q.size() == 0
