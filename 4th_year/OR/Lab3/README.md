# FAMCS Operations Research Lab 3

## English Version

**Topic** — Shortest path around square obstacles, variant 14.

### Assignment

A square site $[0,100]\times[0,100]$ contains $N$ axis-aligned houses, each 5 m by 5 m. Their lower-left coordinates are integers, and the distance between houses is at least 1 m. Find a shortest route from $(0,0)$ to $(100,100)$. The route may touch and follow walls or corners. It must stay outside each house's interior.

The input is $0\le N\le30$ followed by $N$ coordinate pairs. Report the length with absolute error at most 0.1 m and the vertices of the piecewise-linear route.

### Method

Build a visibility graph from the endpoints and obstacle corners. Join two vertices with a Euclidean-length edge if the segment misses all house interiors. Test intersections by clipping the segment parameter against open coordinate intervals. Python's `Fraction` distinguishes boundary contact from an interior crossing exactly. Run Dijkstra's algorithm and recover the route via predecessors. Time is $O((N+1)^3)$ and space is $O((N+1)^2)$.

### Run and result

```bash
python3 7_Evdokimov_3_14.py < 7_Evdokimov_3_14_input.txt
```

The included input gives 142.230547 m via $(0,0)$, $(10,5)$, $(20,13)$, $(30,25)$, $(55,50)$, and $(100,100)$.

---

## Русская версия

**Тема** — Кратчайший путь в обход квадратных препятствий, вариант 14.

### Задание

На участке $[0,100]\times[0,100]$ стоят $N$ домиков размером 5 × 5 м со сторонами, параллельными осям. Координаты левых нижних углов целочисленные, расстояние между домиками не меньше 1 м. Найти кратчайший путь из $(0,0)$ в $(100,100)$. Можно касаться стен и углов и двигаться вдоль стен. Путь должен проходить вне внутренности каждого домика.

На входе $0\le N\le30$ и $N$ пар координат. Вывести длину с абсолютной погрешностью не более 0,1 м и вершины ломаного маршрута.

### Метод

Построить граф видимости на начальной и конечной точках и углах препятствий. Соединить две вершины ребром евклидовой длины, если отрезок минует внутренности всех домиков. Проверять пересечения по открытым интервалам параметра отрезка. `Fraction` позволяет точно различать касание и пересечение внутренности. Найти путь алгоритмом Дейкстры и восстановить его по предшественникам. Время — $O((N+1)^3)$, память — $O((N+1)^2)$.

### Запуск и результат

```bash
python3 7_Evdokimov_3_14.py < 7_Evdokimov_3_14_input.txt
```

Для приложенного входа длина равна 142,230547 м. Маршрут проходит через $(0,0)$, $(10,5)$, $(20,13)$, $(30,25)$, $(55,50)$ и $(100,100)$.
