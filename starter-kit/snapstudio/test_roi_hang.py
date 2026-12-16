"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục snapstudio: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_cap_doi_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("CD01")
    q.enqueue("CD02")
    q.enqueue("CD03")

    ket_qua = q.roi_hang("CD03")
    q.enqueue("CD04")

    assert ket_qua is True
    assert q.to_list() == ["CD01", "CD02", "CD04"]
    assert q.size() == 3


def test_roi_cap_doi_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("CD01")
    q.enqueue("CD02")

    ket_qua = q.roi_hang("CD01")

    assert ket_qua is True
    assert q.dequeue() == "CD02"
    assert q.is_empty() is True
