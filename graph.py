from typing import Any, Self


import json


class Graph:
    def __init__(self, directed=False) -> None:
        # Создаёт пустой граф с заданной направленностью.
        self.vertices: list[Any] = []
        self.edges: list[Any] = []
        self.directed: bool = directed

    def add_vertex(self, vertex) -> None:
        # Добавляет вершину, если её ещё нет.
        if vertex not in self.vertices:
            self.vertices.append(vertex)

    def add_edge(self, source, target, weight=1) -> None:
        # Проверяет вершины и вес, затем добавляет ребро без дубликатов.
        if source not in self.vertices or target not in self.vertices:
            raise ValueError("Одна или обе вершины не существуют")

        if not isinstance(weight, (int, float)) or isinstance(weight, bool):
            raise ValueError("Вес должен быть числом")

        if weight == 0:
            raise ValueError("Вес ребра не должен быть равен нулю")

        for edge_source, edge_target, _ in self.edges:
            same_order: bool = (edge_source, edge_target) == (source, target)
            reverse_order: bool = (
                edge_source, edge_target) == (target, source)
            if same_order or (not self.directed and reverse_order):
                raise ValueError("Такое ребро уже существует")

        self.edges.append((source, target, weight))

    def adjacency_matrix(self) -> list[list[int]]:
        # Заполняет матрицу смежности весами рёбер.
        n: int = len(self.vertices)
        matrix: list[list[int]] = [[0] * n for _ in range(n)]

        for source, target, weight in self.edges:
            i: int = self.vertices.index(source)
            j: int = self.vertices.index(target)

            matrix[i][j] = weight

            if not self.directed:
                matrix[j][i] = weight

        return matrix

    def incidence_matrix(self) -> list[list[int]]:
        # Строит матрицу со столбцом для каждого ребра.
        n: int = len(self.vertices)
        m: int = len(self.edges)

        matrix: list[list[int]] = [[0] * m for _ in range(n)]

        for column, (source, target, _) in enumerate(self.edges):
            source_row: int = self.vertices.index(source)
            target_row: int = self.vertices.index(target)

            matrix[source_row][column] += -1 if self.directed else 1
            matrix[target_row][column] += 1

        return matrix

    def adjacency_list(self) -> dict[Any, list[Any]]:
        # Собирает соседей и веса рёбер для каждой вершины.
        neighbors: dict[Any, list[Any]] = {v: [] for v in self.vertices}

        for source, target, weight in self.edges:
            neighbors[source].append((target, weight))

            if not self.directed and source != target:
                neighbors[target].append((source, weight))

        return neighbors

    def edge_list(self) -> list[Any]:
        # Возвращает копию списка рёбер.
        return self.edges.copy()

    def save(self, filename) -> None:
        # Сохраняет граф в файл JSON.
        data: dict[str, Any] = {
            "napravlenie": self.directed,
            "vershini": self.vertices,
            "rebra": self.edges
        }

        with open(file=filename, mode="w", encoding="utf-8") as file:
            json.dump(obj=data, fp=file, ensure_ascii=False, indent=4)

    @classmethod
    def load(cls, filename) -> Self:
        # Восстанавливает граф из файла JSON.
        with open(file=filename, mode="r", encoding="utf-8") as file:
            data = json.load(fp=file)

        graph = cls(data["napravlenie"])

        for vertex in data["vershini"]:
            graph.add_vertex(vertex)

        for source, target, weight in data["rebra"]:
            graph.add_edge(source, target, weight)

        return graph


if __name__ == "__main__":
    graph: Graph = Graph(directed=False)

    graph.add_vertex(vertex='A')
    graph.add_vertex(vertex='B')
    graph.add_vertex(vertex='C')
    graph.add_vertex(vertex='D')

    graph.add_edge(source='A', target='B', weight=5)
    graph.add_edge(source='A', target='C', weight=10)
    graph.add_edge(source='B', target='D', weight=3)
    graph.add_edge(source='C', target='D', weight=7)

    print("Вершины:")
    print(graph.vertices)

    print("\nРёбра:")
    print(graph.edge_list())

    print("\nМатрица смежности:")
    for row in graph.adjacency_matrix():
        print(row)

    print("\nМатрица инцидентности:")
    for row in graph.incidence_matrix():
        print(row)

    print("\nСписок смежности:")
    for vertex, neighbors in graph.adjacency_list().items():
        print(vertex, ":", neighbors)

    graph.save(filename="graph.json")

    print("\nГраф сохранён в файл graph.json")

    new_graph: Graph = Graph.load(filename="graph.json")

    print("\nПроверка загрузки:")
    print("Вершины:", new_graph.vertices)
    print("Рёбра:", new_graph.edges)
    print("Направленность:", new_graph.directed)
