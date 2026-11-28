# FAMCS Optimization Methods in Machine Learning Lab 6

## English Version

**Topic** — Multidimensional scaling by gradient descent.

The distance matrix $D\in\mathbb{R}^{n\times n}$ gives distances between $n$ objects (cities). Entry $d_{ij}$ is the distance between cities $i$ and $j$, with $d_{ii}=0$. Find planar coordinates $w_i=(x_i,y_i)$ so that the resulting distances approximate the entries of $D$. Minimize

$$
L(W)=\sum_{i,j=1}^n\bigl(\lVert w_i-w_j\rVert_2-d_{ij}\bigr)^2.
$$

### Practical work (5 points)

Start with `distances_6cities.csv` (six cities), then repeat with `distances.csv` (35 cities).

1. Randomly generate initial planar coordinates. Plot them with city labels.
2. Minimize $L(W)$ using gradient descent and select a learning rate.
3. Plot the final coordinates and the cities' trajectories over the iterations.

### Bonus (5 points)

The objective is nonconvex and has multiple local minima. A rotation or an axis reflection may be needed to recognize the map of Europe. Write a procedure that performs these transformations.

The supplied material for this lab is the assignment statement. Running an implementation requires the two distance matrices named above.

---

## Русская версия

**Тема** — Многомерное шкалирование методом градиентного спуска.

В матрице $D\in\mathbb{R}^{n\times n}$ заданы расстояния между $n$ объектами (городами). Элемент $d_{ij}$ означает расстояние между городами $i$ и $j$, причём $d_{ii}=0$. Требуется найти координаты $w_i=(x_i,y_i)$ на плоскости так, чтобы соответствующие расстояния были близки к элементам $D$. Минимизировать функцию

$$
L(W)=\sum_{i,j=1}^n\bigl(\lVert w_i-w_j\rVert_2-d_{ij}\bigr)^2.
$$

### Практика (5 баллов)

Сначала использовать `distances_6cities.csv` (6 городов), затем повторить на `distances.csv` (35 городов).

1. Случайно сгенерировать исходные координаты и подписать города на графике.
2. Минимизировать $L(W)$ градиентным методом и подобрать скорость обучения.
3. Визуализировать конечные координаты и траектории городов по итерациям.

### Бонус (5 баллов)

Целевая функция невыпуклая и имеет несколько локальных минимумов. Чтобы распознать карту Европы, может потребоваться повернуть её или отразить относительно осей. Написать процедуру для этих преобразований.

В исходных материалах для этой работы было условие. Для запуска реализации понадобятся обе указанные матрицы расстояний.
