import pytest

tk = pytest.importorskip("tkinter")


def test_root_window_opens():
    try:
        root = tk.Tk()
    except tk.TclError:
        pytest.skip("no display")
    root.destroy()
