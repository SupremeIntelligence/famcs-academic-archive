# FAMCS Optimization Methods in Machine Learning Lab 5

## English Version

**Topic** — Logistic regression with fixed-step gradient descent and backtracking.

For samples $(x_i,y_i)$ with $x_i\in\mathbb{R}^n$ and $y_i\in\{-1,1\}$, the decision rule is $h(x,w)=\operatorname{sign}(x^\top w)$. The regularization coefficient is $\lambda\ge 0$. Fit $w$ by minimizing

$$
F(w)=\frac1m\sum_{i=1}^m\log\bigl(1+\exp(-y_i x_i^\top w)\bigr)+\frac{\lambda}{2}\lVert w\rVert_2^2.
$$

### Theory

1. Derive the gradient and Hessian of $F$ in matrix-vector form (3 points).
2. Determine whether $F$ is convex and whether it is strongly convex (2 points).

### Practical work

Use `ionosphere.csv` or another classification dataset. [UCI Ionosphere](https://archive.ics.uci.edu/dataset/52/ionosphere)

1. Check the analytical gradient against forward finite differences with $\varepsilon\approx 10^{-8}$ and coordinate basis vector $e_j$ (2 points).

   $$
   [\nabla F(w)]_j\approx\frac{F(w+\varepsilon e_j)-F(w)}{\varepsilon}.
   $$

2. Train with fixed-step gradient descent and compare multiple learning rates (2 points).
3. Implement gradient descent with backtracking and standard parameters (1 point).

Plot the objective value against iteration for the experiments.

### Notebook results

The [notebook](LogReg.ipynb) reads `../datasets/ionosphere.csv`, standardizes the inputs, and compares four fixed steps with Armijo backtracking. The maximum absolute gradient-check difference is approximately $8.38\times10^{-8}$. The saved backtracking run reaches $F(w)=0.412444$.

---

## Русская версия

**Тема** — Логистическая регрессия с постоянным шагом и бэктрекингом.

Для объектов $(x_i,y_i)$, где $x_i\in\mathbb{R}^n$ и $y_i\in\{-1,1\}$, решающее правило имеет вид $h(x,w)=\operatorname{sign}(x^\top w)$. Коэффициент регуляризации $\lambda\ge 0$. Веса $w$ подбираются минимизацией функции

$$
F(w)=\frac1m\sum_{i=1}^m\log\bigl(1+\exp(-y_i x_i^\top w)\bigr)+\frac{\lambda}{2}\lVert w\rVert_2^2.
$$

### Теория

1. Вывести градиент и гессиан $F$ в матрично-векторном виде (3 балла).
2. Определить, является ли $F$ выпуклой и сильно выпуклой (2 балла).

### Практика

Использовать `ionosphere.csv` или другой набор для классификации. [Ionosphere в UCI](https://archive.ics.uci.edu/dataset/52/ionosphere)

1. Сравнить аналитический градиент с прямыми конечными разностями при $\varepsilon\approx 10^{-8}$, где $e_j$ — координатный базисный вектор (2 балла).

   $$
   [\nabla F(w)]_j\approx\frac{F(w+\varepsilon e_j)-F(w)}{\varepsilon}.
   $$

2. Обучить модель градиентным спуском с постоянным шагом и сопоставить несколько значений скорости обучения (2 балла).
3. Реализовать градиентный спуск с бэктрекингом и стандартными параметрами (1 балл).

Построить график значения целевой функции в зависимости от номера итерации.

### Результаты в ноутбуке

[Ноутбук](LogReg.ipynb) читает `../datasets/ionosphere.csv`, стандартизует признаки и сравнивает четыре постоянных шага с бэктрекингом по условию Армихо. Максимальное абсолютное отклонение при проверке градиента — примерно $8{,}38\times10^{-8}$. В сохранённом запуске с бэктрекингом получено $F(w)=0{,}412444$.
