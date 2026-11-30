import pytest

from graph import Graph


def test_undirected_graph():
    # Проверяет представления графа с двусторонним ребром.
    graph = Graph()
    graph.add_vertex("A")
    graph.add_vertex("B")
    graph.add_vertex("A")
    graph.add_edge("A", "B", 5)

    assert graph.vertices == ["A", "B"]
    assert graph.edge_list() == [("A", "B", 5)]
    assert graph.adjacency_matrix() == [[0, 5], [5, 0]]
    assert graph.incidence_matrix() == [[1], [1]]
    assert graph.adjacency_list() == {"A": [("B", 5)], "B": [("A", 5)]}


def test_directed_graph():
    # Проверяет направление ребра и добавление обратного.
    graph = Graph(directed=True)
    graph.add_vertex("A")
    graph.add_vertex("B")
    graph.add_edge("A", "B")

    assert graph.adjacency_matrix() == [[0, 1], [0, 0]]
    assert graph.incidence_matrix() == [[-1], [1]]
    assert graph.adjacency_list() == {"A": [("B", 1)], "B": []}

    graph.add_edge("B", "A", 2)
    assert graph.edge_list() == [("A", "B", 1), ("B", "A", 2)]


@pytest.mark.parametrize("directed, incidence", [(False, 2), (True, 0)])
def test_loop(directed, incidence):
    # Проверяет представление петли в обоих типах графа.
    graph = Graph(directed=directed)
    graph.add_vertex("A")
    graph.add_edge("A", "A", 3)

    assert graph.adjacency_matrix() == [[3]]
    assert graph.incidence_matrix() == [[incidence]]
    assert graph.adjacency_list() == {"A": [("A", 3)]}


def test_invalid_edges():
    # Проверяет отклонение неверных рёбер и дубликатов.
    graph = Graph()
    graph.add_vertex("A")
    graph.add_vertex("B")

    with pytest.raises(ValueError):
        graph.add_edge("A", "C")
    with pytest.raises(ValueError):
        graph.add_edge("A", "B", 0)
    with pytest.raises(ValueError):
        graph.add_edge("A", "B", True)

    graph.add_edge("A", "B")
    with pytest.raises(ValueError):
        graph.add_edge("A", "B")
    with pytest.raises(ValueError):
        graph.add_edge("B", "A")

    assert graph.edge_list() == [("A", "B", 1)]


def test_save_and_load(tmp_path):
    # Проверяет, что загрузка восстанавливает направленность, вершины и рёбра.
    graph = Graph(directed=True)
    graph.add_vertex("A")
    graph.add_vertex("B")
    graph.add_vertex("C")
    graph.add_edge("A", "B", -2.5)

    filename = tmp_path / "graph.json"
    graph.save(filename)
    loaded = Graph.load(filename)

    assert loaded.directed is True
    assert loaded.vertices == ["A", "B", "C"]
    assert loaded.edge_list() == [("A", "B", -2.5)]
