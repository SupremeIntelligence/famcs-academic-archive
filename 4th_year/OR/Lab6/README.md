# FAMCS Operations Research Lab 6

## English Version

**Topic** — Bipartite matching, vertex cover, and assignment, variant 14.

### Assignment

For the bipartite graph with $U=\{0,1,2,3,4,5\}$ and $V=\{6,7,8,9,10,11,12\}$, find a maximum matching and a minimum vertex cover. Then assign five workers to five jobs at minimum total cost. Each worker takes exactly one job, and each job receives exactly one worker. The edge list and cost matrix are in the [input file](7_Evdokimov_6_14.dat).

### Methods

Use binary variables to select edges, vertices, and assignments. For matching, maximize selected edges with at most one incident selected edge per vertex. For cover, minimize selected vertices while selecting at least one endpoint of every edge. For assignment, minimize cost with one selected cell in each matrix row and column.

The Python implementation uses augmenting paths for matching and alternating reachability from unmatched left vertices to recover the cover by Kőnig's theorem. It checks all $5!=120$ job permutations for assignment. AMPL formulates the three integer models and solves them with HiGHS.

### Run and result

```bash
python3 7_Evdokimov_6_14.py
ampl 7_Evdokimov_6_14.run
```

The matching size and minimum cover size are both 6. The cover is $U$. The Python solution assigns workers 1–5 to jobs $(4,1,3,5,2)$ at total cost 9.

---

## Русская версия

**Тема** — Двудольное паросочетание, вершинное покрытие и назначения, вариант 14.

### Задание

Для двудольного графа с долями $U=\{0,1,2,3,4,5\}$ и $V=\{6,7,8,9,10,11,12\}$ найти максимальное паросочетание и минимальное вершинное покрытие. Затем назначить пять работников на пять работ с минимальной суммарной стоимостью. Каждому работнику назначается одна работа, каждой работе — один работник. Рёбра и матрица стоимостей заданы в [файле данных](7_Evdokimov_6_14.dat).

### Методы

Использовать бинарные переменные для рёбер, вершин и назначений. Для паросочетания максимизировать число выбранных рёбер при ограничении не более одного ребра на вершину. Для покрытия минимизировать число вершин, включая хотя бы один конец каждого ребра. Для назначений минимизировать стоимость, выбирая одну ячейку на строку и столбец.

Реализация Python находит паросочетание по увеличивающим путям, а покрытие — по чередующейся достижимости из свободных левых вершин с применением теоремы Кёнига. Для назначений перебираются все $5!=120$ перестановок. AMPL решает три целочисленные модели через HiGHS.

### Запуск и результат

```bash
python3 7_Evdokimov_6_14.py
ampl 7_Evdokimov_6_14.run
```

Размер максимального паросочетания и минимального покрытия равен 6. Набор $U$ образует покрытие. Python назначает работникам 1–5 работы $(4,1,3,5,2)$ с суммарной стоимостью 9.
