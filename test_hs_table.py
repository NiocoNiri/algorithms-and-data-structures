from hs_table import append_table, delete_table, find_table, locate


def test_table(monkeypatch, capsys):
    t = [[]]
    data = iter(["a", "1", "b", "2", "a", "b", "a"])
    monkeypatch.setattr("builtins.input", lambda: next(data))

    append_table(t)
    assert t == [[("a", "1")]]

    append_table(t)
    assert len(t) == 2

    capsys.readouterr()
    find_table(t)
    find_table(t)
    assert capsys.readouterr().out == "1\n2\n"

    delete_table(t)
    assert locate(t, "a")[1] is False
    assert locate(t, "b")[1] is True


def test_collision():
    t = [[], [(1, "10")]]
    assert locate(t, 3) == (0, False)
