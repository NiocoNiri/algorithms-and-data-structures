from hs_table import append_table, delete_table, find_table, locate


def test_append(monkeypatch):
    t = [[], []]
    data = iter(["apple", "10"])
    monkeypatch.setattr("builtins.input", lambda: next(data))

    append_table(t)

    assert t[hash("apple") % len(t)] == [("apple", "10")]


def test_find(monkeypatch, capsys):
    t = [[("apple", "10")]]
    monkeypatch.setattr("builtins.input", lambda: "apple")

    find_table(t)

    assert capsys.readouterr().out == "10\n"


def test_delete(monkeypatch):
    t = [[("apple", "10")]]
    monkeypatch.setattr("builtins.input", lambda: "apple")

    delete_table(t)

    assert t == [None]


def test_collision():
    t = [[], [(1, "10")]]

    assert locate(t, 3) == (0, False)


def test_expand(monkeypatch, capsys):
    t = [[]]
    data = iter(["apple", "10", "pear", "20", "apple", "pear"])
    monkeypatch.setattr("builtins.input", lambda: next(data))

    append_table(t)
    append_table(t)
    assert len(t) == 2

    capsys.readouterr()
    find_table(t)
    find_table(t)
    assert capsys.readouterr().out == "10\n20\n"
