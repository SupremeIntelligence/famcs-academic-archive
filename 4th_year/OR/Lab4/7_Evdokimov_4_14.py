"""Неограниченный рюкзак: таблица ДП и обратный ход."""
import sys


def knapsack(weights, values, capacity):
    n = len(weights)
    f = [[0] * (capacity + 1) for _ in range(n + 1)]
    take = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        weight, value = weights[i - 1], values[i - 1]
        for w in range(capacity + 1):
            f[i][w] = f[i - 1][w]
            if w >= weight:
                candidate = value + f[i][w - weight]
                if candidate > f[i][w]:
                    f[i][w] = candidate
                    take[i][w] = 1

    counts = [0] * n
    trace = []
    i, w = n, capacity
    while i > 0:
        previous = (i, w)
        choice = take[i][w]
        if choice == 1:
            counts[i - 1] += 1
            w -= weights[i - 1]
        else:
            i -= 1
        trace.append((*previous, choice, i, w))
    return f, take, counts, trace


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if len(data) < 2:
        raise ValueError("Ожидаются n, W, массы и стоимости")
    n, capacity = data[:2]
    if n < 1 or capacity < 0 or len(data) != 2 + 2 * n:
        raise ValueError("Неверный размер входных данных")
    weights, values = data[2:2 + n], data[2 + n:]
    if min(weights) <= 0 or min(values) <= 0:
        raise ValueError("Массы и стоимости положительны")
    f, take, counts, trace = knapsack(weights, values, capacity)

    print("w", *(f"f{i} p{i}" for i in range(1, n + 1)))
    for w in range(capacity + 1):
        row = [w]
        for i in range(1, n + 1):
            row.extend((f[i][w], take[i][w]))
        print(*row)
    print("Backtracking: (i,w) p -> (i,w)")
    for i, w, choice, next_i, next_w in trace:
        print(f"({i},{w}) {choice} -> ({next_i},{next_w})")
    mass = sum(a * b for a, b in zip(weights, counts))
    print("x =", *counts)
    print("Maximum value =", f[n][capacity])
    print("Total weight =", mass)
    print("Unused capacity =", capacity - mass)


if __name__ == "__main__":
    main()
