from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    # HOAN_THIEN
    hang_doi = LinkedQueue()
    hang_doi.enqueue("HS-101")
    hang_doi.enqueue("HS-102")
    hang_doi.enqueue("HS-103")

    assert hang_doi.roi_hang("HS-103") is True
    assert hang_doi.to_list() == ["HS-101", "HS-102"]

    hang_doi.enqueue("HS-104")
    assert hang_doi.to_list() == ["HS-101", "HS-102", "HS-104"]


def test_roi_benh_nhan_dau_hang():
    # HOAN_THIEN
    hang_doi = LinkedQueue()
    hang_doi.enqueue("HS-201")
    hang_doi.enqueue("HS-202")

    assert hang_doi.roi_hang("HS-201") is True
    assert hang_doi.to_list() == ["HS-202"]
    assert hang_doi.dequeue() == "HS-202"
    assert hang_doi.is_empty() is True