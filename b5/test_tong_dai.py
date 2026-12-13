
from tong_dai import SupportDesk


def test_empty_queue():
    desk = SupportDesk()

    assert desk.serve() is None
    assert desk.recent_list() == []


def test_normal_and_urgent():
    desk = SupportDesk()

    desk.add("YC01")
    desk.add("YC02")
    desk.add("YC03")
    desk.add_urgent("GAP1")

    assert desk.serve() == "GAP1"
    assert desk.serve() == "YC01"
    assert desk.serve() == "YC02"
    assert desk.serve() == "YC03"


def test_urgent_order():
    desk = SupportDesk()

    desk.add("YC01")
    desk.add_urgent("G1")
    desk.add_urgent("G2")

    assert desk.serve() == "G2"
    assert desk.serve() == "G1"
    assert desk.serve() == "YC01"


def test_recent_list():
    desk = SupportDesk()

    for code in ["YC01", "YC02", "YC03", "YC04", "YC05"]:
        desk.add(code)

    for _ in range(5):
        desk.serve()

    assert desk.recent_list() == ["YC05", "YC04", "YC03"]

    desk.serve()
    assert desk.recent_list() == ["YC05", "YC04", "YC03"]
