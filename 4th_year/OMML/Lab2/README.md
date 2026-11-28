# FAMCS Optimization Methods in Machine Learning Lab 2

## English Version

**Topic** — LASSO in the regression and classification assignment.

For a feature matrix $X\in\mathbb{R}^{m\times n}$, a target vector $y\in\mathbb{R}^{m}$, and regularization strength $C>0$, consider

$$
\min_{w\in\mathbb{R}^{n}}\ \frac{1}{2m}\lVert Xw-y\rVert_2^2+C\lVert w\rVert_1.
$$

### Theory

1. Derive the dual problem (2 points).
2. Give explicit formulas for recovering a primal solution $w^*$ from a dual solution $\nu^*$ (1 point).
3. Find the threshold for $C$ at which $w^*=0$. Compare it with the empirical value from the practical work (2 points).

Introduce an explicit equality constraint, for example $z=Xw-y$. Another hint is the following identity for $u\in\mathbb{R}^n$.

$$
\inf_{x\in\mathbb{R}^n}\bigl(\lVert x\rVert_1-u^\top x\bigr)=
\begin{cases}
0 & \text{if }\lVert u\rVert_\infty\le 1,\\
-\infty & \text{otherwise}.
\end{cases}
$$

### Bonus

1. Prove the identity above (2 points).
2. Derive the LASSO dual from the equivalent quadratic program below. Include the implicit constraint $t\ge 0$ explicitly in the derivation (3 points).

$$
\begin{aligned}
\min_{w,t\in\mathbb{R}^n}\quad &\frac{1}{2m}\lVert Xw-y\rVert_2^2+C\mathbf{1}^\top t\\
\text{subject to}\quad &w-t\le 0,\\
&-w-t\le 0.
\end{aligned}
$$

### Practical work

Use a dataset from EduFPMI or another suitable regression dataset. [UCI Machine Learning Repository](https://archive.ics.uci.edu/)

1. Standardize the features (1 point).
2. Fit LASSO at one value of $C$ and count the nonzero coefficients (1 point).
3. Investigate how the number of nonzero coefficients changes with regularization. Plot the coefficient paths $w^*(C)$ with $C$ on a logarithmic horizontal axis (1 point).
4. Determine empirically the value of $C$ at which all coefficients become zero (2 points).

### Notebook results

The [notebook](Lasso.ipynb) uses `../datasets/Boston.csv` and predicts `medv`. At $C=0.1$, 11 of the 13 coefficients are nonzero. The notebook calculates a critical $C$ of approximately 6.77765, with one nonzero coefficient just below it and zero at the threshold.

---

## Русская версия

**Тема** — LASSO в расчётно-графическом задании по регрессии и классификации.

Для матрицы признаков $X\in\mathbb{R}^{m\times n}$, вектора целевых значений $y\in\mathbb{R}^{m}$ и параметра регуляризации $C>0$ рассматривается задача

$$
\min_{w\in\mathbb{R}^{n}}\ \frac{1}{2m}\lVert Xw-y\rVert_2^2+C\lVert w\rVert_1.
$$

### Теория

1. Построить двойственную задачу (2 балла).
2. Записать явные формулы восстановления решения прямой задачи $w^*$ по решению двойственной $\nu^*$ (1 балл).
3. Найти значение $C$, начиная с которого $w^*=0$, и сравнить его с эмпирическим значением из практической части (2 балла).

Удобно ввести явное ограничение-равенство, например $z=Xw-y$. Вторая подсказка — следующее равенство для $u\in\mathbb{R}^n$.

$$
\inf_{x\in\mathbb{R}^n}\bigl(\lVert x\rVert_1-u^\top x\bigr)=
\begin{cases}
0 & \text{при }\lVert u\rVert_\infty\le 1,\\
-\infty & \text{иначе}.
\end{cases}
$$

### Бонус

1. Доказать приведённое равенство (2 балла).
2. Построить двойственную задачу LASSO из эквивалентной задачи квадратичного программирования. В выводе явно записать неявное ограничение $t\ge 0$ (3 балла).

$$
\begin{aligned}
\min_{w,t\in\mathbb{R}^n}\quad &\frac{1}{2m}\lVert Xw-y\rVert_2^2+C\mathbf{1}^\top t\\
\text{при условиях}\quad &w-t\le 0,\\
&-w-t\le 0.
\end{aligned}
$$

### Практика

Использовать выборку EduFPMI или другой подходящий набор для регрессии. [Репозиторий данных UCI](https://archive.ics.uci.edu/)

1. Стандартизовать признаки (1 балл).
2. Решить задачу LASSO при одном значении $C$ и посчитать ненулевые коэффициенты (1 балл).
3. Проследить изменение числа ненулевых коэффициентов при изменении регуляризации. Построить траектории $w^*(C)$ с логарифмическим масштабом по оси $C$ (1 балл).
4. Эмпирически определить значение $C$, при котором все коэффициенты обнуляются (2 балла).

### Результаты в ноутбуке

В [ноутбуке](Lasso.ipynb) используется `../datasets/Boston.csv` с целевой переменной `medv`. При $C=0{,}1$ ненулевыми остаются 11 из 13 коэффициентов. Расчётное критическое значение $C$ равно примерно 6,77765. Чуть ниже него коэффициент остаётся у одного признака, а на пороге обнуляются все.
