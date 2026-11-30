from hs_table import hs_table


def test_append_and_find():
    table = hs_table(4)

    table.append_table(1, "one")
    table.append_table(2, "two")

    assert table.find_table(1) == "one"
    assert table.find_table(2) == "two"


def test_collision():
    table = hs_table(4)

    table.append_table(1, "one")
    table.append_table(4, "four")

    assert table.find_table(1) == "one"
    assert table.find_table(4) == "four"


def test_delete_and_reuse_cell():
    table = hs_table(4)
    table.append_table(1, "one")
    table.append_table(2, "two")

    table.delete_table(1)

    assert table.table[1] == []
    assert table.find_table(2) == "two"

    table.append_table(1, "new")
    assert table.find_table(1) == "new"
