"""ЛР 7–8, вариант 14. Задания 1, 2 и 4."""

from fractions import Fraction
from itertools import combinations


A1 = ((-2, 3), (6, -2))
A21 = ((0, -3, -2, 3), (-1, 4, 5, -2))
A22 = ((1, 5), (0, 6), (4, -1))


def solve_two_rows(matrix):
    """Максимум нижней огибающей для игры с двумя строками."""
    columns = list(zip(*matrix))
    lower = max(map(min, matrix))
    upper = min(map(max, columns))

    if lower == upper:
        row = next(i for i, payoffs in enumerate(matrix) if min(payoffs) == lower)
        col = next(j for j, payoffs in enumerate(columns) if max(payoffs) == upper)
        return (
            tuple(Fraction(i == row) for i in range(2)),
            tuple(Fraction(j == col) for j in range(len(columns))),
            Fraction(lower),
        )

    # При вероятности t первой строки выигрыш против столбца j равен
    # intercept[j] + slope[j] * t.
    intercept = matrix[1]
    slope = [top - bottom for top, bottom in columns]
    candidates = {Fraction(0), Fraction(1)}
    for i, j in combinations(range(len(columns)), 2):
        if slope[i] != slope[j]:
            t = Fraction(intercept[j] - intercept[i], slope[i] - slope[j])
            if 0 <= t <= 1:
                candidates.add(t)

    def guaranteed_payoff(t):
        return min(b + a * t for a, b in zip(slope, intercept))

    t = max(sorted(candidates), key=guaranteed_payoff)
    value = guaranteed_payoff(t)
    active = [j for j, (a, b) in enumerate(zip(slope, intercept)) if b + a * t == value]

    # Второй игрок смешивает активные столбцы. Наклоны их прямых
    # в среднем дают ноль, поэтому выигрыши обеих строк равны.
    flat = next((j for j in active if slope[j] == 0), None)
    q = [Fraction(0) for _ in columns]
    if flat is None:
        i = next(j for j in active if slope[j] < 0)
        j = next(j for j in active if slope[j] > 0)
        q[i] = Fraction(slope[j], slope[j] - slope[i])
        q[j] = 1 - q[i]
    else:
        q[flat] = Fraction(1)

    return (t, 1 - t), tuple(q), value


def solve_two_columns(matrix):
    """После обмена ролями и знака решаем игру с двумя строками."""
    transposed = tuple(tuple(-value for value in col) for col in zip(*matrix))
    q, p, value = solve_two_rows(transposed)
    return p, q, -value


def print_game(title, matrix, solve):
    columns = list(zip(*matrix))
    p, q, value = solve(matrix)
    print(title)
    print('Нижняя и верхняя цены в чистых стратегиях:',
          max(map(min, matrix)), min(map(max, columns)))
    print('p =', '(' + ', '.join(map(str, p)) + ')')
    print('q =', '(' + ', '.join(map(str, q)) + ')')
    print('Цена игры:', value)
    print()


def inventory_game():
    price, storage, delivery = 340, 40, 50
    levels = range(5, 9)
    profits = [
        [price * demand - storage * max(stock - demand, 0)
         - delivery * max(demand - stock, 0) for demand in levels]
        for stock in levels
    ]
    column_max = list(map(max, zip(*profits)))
    regrets = [
        [best - profit for best, profit in zip(column_max, row)] for row in profits
    ]
    wald = [min(row) for row in profits]
    savage = [max(row) for row in regrets]
    hurwicz = [Fraction(min(row) + max(row), 2) for row in profits]
    laplace = [Fraction(sum(row), len(row)) for row in profits]

    print('Задание 4. Запас товара')
    print('Запас / спрос:', *levels)
    for title, matrix in [('Матрица прибыли:', profits), ('Матрица рисков:', regrets)]:
        print(title)
        for stock, row in zip(levels, matrix):
            print(stock, '|', *row)

    print('Оценки по запасам 5, 6, 7, 8:')
    for title, scores, choose in [
        ('Вальд', wald, max),
        ('Сэвидж', savage, min),
        ('Гурвиц', hurwicz, max),
        ('Лаплас', laplace, max),
    ]:
        best = choose(scores)
        options = [stock for stock, score in zip(levels, scores) if score == best]
        print(f'{title}:', ', '.join(map(str, scores)), '-> запас', *options)


def main():
    print_game('Задание 1. Игра A14', A1, solve_two_rows)
    print_game('Задание 2а. Игра A14,1', A21, solve_two_rows)
    print_game('Задание 2б. Игра A14,2', A22, solve_two_columns)
    inventory_game()


if __name__ == '__main__':
    main()
