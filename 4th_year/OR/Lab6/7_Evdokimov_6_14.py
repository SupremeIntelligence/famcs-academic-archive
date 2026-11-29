"""ЛР6, вариант 14. Запуск: python3 7_Evdokimov_6_14.py."""

from collections import deque
from itertools import permutations


LEFT = [0, 1, 2, 3, 4, 5]
RIGHT = [6, 7, 8, 9, 10, 11, 12]
EDGES = [
    (0, 7),
    (1, 6), (1, 8),
    (2, 6), (2, 7), (2, 9), (2, 10),
    (3, 8), (3, 11),
    (4, 9), (4, 11), (4, 12),
    (5, 10),
]
COST = [
    [8, 4, 4, 1, 2],
    [3, 7, 8, 4, 4],
    [1, 2, 3, 7, 8],
    [2, 1, 5, 5, 1],
    [9, 1, 7, 5, 9],
]


def maximum_matching(left, adjacency):
    """Алгоритм Куна. Результат — словарь {левая вершина: правая}."""
    right_partner = {}

    def augment(vertex, visited):
        if vertex in visited:
            return False
        visited.add(vertex)
        for neighbor in adjacency[vertex]:
            # Свободную вершину занимаем, занятой ищем другого партнера.
            if neighbor not in right_partner or augment(
                right_partner[neighbor], visited
            ):
                right_partner[neighbor] = vertex
                return True
        return False

    for vertex in left:
        augment(vertex, set())
    return {vertex: neighbor for neighbor, vertex in right_partner.items()}


def minimum_vertex_cover(left, adjacency, matching):
    """Покрытие (U \\ Z_U) объединение Z_V по максимальному паросочетанию."""
    right_partner = {neighbor: vertex for vertex, neighbor in matching.items()}
    reached_left = set(left) - set(matching)
    reached_right = set()
    queue = deque(sorted(reached_left))

    while queue:
        vertex = queue.popleft()
        for neighbor in adjacency[vertex]:
            # Слева направо идем по ребрам вне паросочетания.
            if matching.get(vertex) == neighbor or neighbor in reached_right:
                continue
            reached_right.add(neighbor)
            # Справа налево идем по ребру паросочетания.
            partner = right_partner.get(neighbor)
            if partner is not None and partner not in reached_left:
                reached_left.add(partner)
                queue.append(partner)

    return (set(left) - reached_left) | reached_right


def minimum_cost_assignment(cost):
    """Перебирает назначения и возвращает номера работ с нуля и общую стоимость."""
    size = len(cost)
    if any(len(row) != size for row in cost):
        raise ValueError('Матрица стоимостей должна быть квадратной')

    best_jobs = ()
    best_cost = float('inf')
    for jobs in permutations(range(size)):
        total_cost = sum(cost[worker][job] for worker, job in enumerate(jobs))
        if total_cost < best_cost:
            best_jobs = jobs
            best_cost = total_cost

    return best_jobs, best_cost


def main():
    adjacency = {vertex: [] for vertex in LEFT}
    for vertex, neighbor in EDGES:
        adjacency[vertex].append(neighbor)

    matching = maximum_matching(LEFT, adjacency)
    cover = minimum_vertex_cover(LEFT, adjacency, matching)
    assignment, total_cost = minimum_cost_assignment(COST)

    print('Максимальное паросочетание:')
    for vertex, neighbor in sorted(matching.items()):
        print(f'({vertex}, {neighbor})')
    print(f'Количество ребер: {len(matching)}')

    print('\nМинимальное вершинное покрытие:')
    print(', '.join(map(str, sorted(cover))))
    print(f'Количество вершин: {len(cover)}')

    print('\nОптимальное назначение:')
    for worker, job in enumerate(assignment):
        print(f'Работник {worker + 1} -> работа {job + 1}; стоимость {COST[worker][job]}')
    print('Перестановка:', tuple(job + 1 for job in assignment))
    print(f'Общая стоимость: {total_cost}')


if __name__ == '__main__':
    main()
