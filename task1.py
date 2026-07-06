
from collections import defaultdict, deque


class EdmondsKarp:
    def __init__(self):
        self.graph = defaultdict(dict)

    def add_edge(self, u, v, capacity):
        self.graph[u][v] = capacity

        # Зворотне ребро для залишкового графа
        if u not in self.graph[v]:
            self.graph[v][u] = 0

    def bfs(self, source, sink, parent):
        visited = set()
        queue = deque([source])
        visited.add(source)

        while queue:
            u = queue.popleft()

            for v, capacity in self.graph[u].items():
                if v not in visited and capacity > 0:
                    visited.add(v)
                    parent[v] = u

                    if v == sink:
                        return True

                    queue.append(v)

        return False

    def max_flow(self, source, sink):
        parent = {}
        max_flow = 0

        while self.bfs(source, sink, parent):

            path_flow = float("inf")
            v = sink

            while v != source:
                u = parent[v]
                path_flow = min(path_flow, self.graph[u][v])
                v = u

            max_flow += path_flow

            v = sink
            while v != source:
                u = parent[v]

                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow

                v = u

        return max_flow


# Створення графа
ek = EdmondsKarp()

SOURCE = "Source"
SINK = "Sink"

# Джерело -> Термінали
ek.add_edge(SOURCE, "Термінал 1", float("inf"))
ek.add_edge(SOURCE, "Термінал 2", float("inf"))

# Термінали -> Склади
ek.add_edge("Термінал 1", "Склад 1", 25)
ek.add_edge("Термінал 1", "Склад 2", 20)
ek.add_edge("Термінал 1", "Склад 3", 15)

ek.add_edge("Термінал 2", "Склад 2", 10)
ek.add_edge("Термінал 2", "Склад 3", 15)
ek.add_edge("Термінал 2", "Склад 4", 30)

# Склад 1 -> Магазини
ek.add_edge("Склад 1", "Магазин 1", 15)
ek.add_edge("Склад 1", "Магазин 2", 10)
ek.add_edge("Склад 1", "Магазин 3", 20)

# Склад 2 -> Магазини
ek.add_edge("Склад 2", "Магазин 4", 15)
ek.add_edge("Склад 2", "Магазин 5", 10)
ek.add_edge("Склад 2", "Магазин 6", 25)

# Склад 3 -> Магазини
ek.add_edge("Склад 3", "Магазин 7", 20)
ek.add_edge("Склад 3", "Магазин 8", 15)
ek.add_edge("Склад 3", "Магазин 9", 10)

# Склад 4 -> Магазини
ek.add_edge("Склад 4", "Магазин 10", 20)
ek.add_edge("Склад 4", "Магазин 11", 10)
ek.add_edge("Склад 4", "Магазин 12", 15)
ek.add_edge("Склад 4", "Магазин 13", 5)
ek.add_edge("Склад 4", "Магазин 14", 10)

# Магазини -> Стік
for i in range(1, 15):
    ek.add_edge(f"Магазин {i}", SINK, float("inf"))

# Обчислення максимального потоку
max_flow = ek.max_flow(SOURCE, SINK)

print(f"Максимальний потік: {max_flow}")

print("\n--- Фактичний розподіл потоків ---")
print(f"{'Від (Вузол)':<15} -> {'До (Вузол)':<15} | {'Потік'}")
print("-" * 45)

# 1. Потоки від Терміналів до Складів
terminals = ["Термінал 1", "Термінал 2"]
for t in terminals:
    for w in ek.graph[t]:
        flow = ek.graph[w].get(t, 0) # Зворотне ребро зберігає значення потоку
        if flow > 0:
            print(f"{t:<15} -> {w:<15} | {flow}")

print("-" * 45)

# 2. Потоки від Складів до Магазинів
warehouses = ["Склад 1", "Склад 2", "Склад 3", "Склад 4"]
for w in warehouses:
    for shop in ek.graph[w]:
        flow = ek.graph[shop].get(w, 0) 
        if flow > 0:
            print(f"{w:<15} -> {shop:<15} | {flow}")