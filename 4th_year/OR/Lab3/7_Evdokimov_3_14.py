# Лабораторная 3, вариант 14: Домики.

import math
import sys
from fractions import Fraction


def crosses_interior(a, b, house):
    """Есть ли точка отрезка строго внутри домика 5 x 5?"""
    low, high = Fraction(0), Fraction(1)
    for axis in (0, 1):
        start = a[axis]
        delta = b[axis] - start
        left, right = house[axis], house[axis] + 5
        if delta == 0:
            if not left < start < right:
                return False
        else:
            first = Fraction(left - start, delta)
            last = Fraction(right - start, delta)
            if first > last:
                first, last = last, first
            low = max(low, first)
            high = min(high, last)
        if low >= high:
            return False
    return low < high


def shortest_path(houses):
    """Построение графа видимости и алгоритм Дейкстры."""
    points = [(0, 0), (100, 100)]
    for x, y in houses:
        points.extend(((x, y), (x + 5, y),
                       (x, y + 5), (x + 5, y + 5)))
    points = list(dict.fromkeys(points))
    count = len(points)
    graph = [[math.inf] * count for _ in points]
    for i in range(count):
        for j in range(i + 1, count):
            if not any(crosses_interior(points[i], points[j], h)
                       for h in houses):
                weight = math.dist(points[i], points[j])
                graph[i][j] = graph[j][i] = weight

    distance = [math.inf] * count
    parent = [-1] * count
    used = [False] * count
    distance[0] = 0.0
    for _ in range(count):
        u = min((i for i in range(count) if not used[i]),
                key=distance.__getitem__, default=-1)
        if u == -1 or math.isinf(distance[u]):
            break
        used[u] = True
        if u == 1:
            break
        for v, weight in enumerate(graph[u]):
            candidate = distance[u] + weight
            if not used[v] and candidate < distance[v]:
                distance[v] = candidate
                parent[v] = u

    if math.isinf(distance[1]):
        raise ValueError("Путь не найден")
    route = []
    u = 1
    while u != -1:
        route.append(points[u])
        u = parent[u]
    return distance[1], route[::-1]


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        raise ValueError("Входные данные отсутствуют")
    n = data[0]
    if not 0 <= n <= 30 or len(data) != 1 + 2 * n:
        raise ValueError("Ожидаются N и N пар координат")
    houses = list(zip(data[1::2], data[2::2]))
    if any(not (0 <= x <= 95 and 0 <= y <= 95)
           for x, y in houses):
        raise ValueError("Домики должны лежать внутри участка")
    length, route = shortest_path(houses)
    print(f"{length:.6f}")
    print(" ".join(f"({x};{y})" for x, y in route))


if __name__ == "__main__":
    main()
