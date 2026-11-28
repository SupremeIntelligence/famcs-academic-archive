# FAMCS Optimization Methods in Machine Learning Lab 4

## English Version

**Topic** — Gradient descent on a convex quadratic.

Minimize $f(x)=\tfrac12 x^\top Ax+b^\top x$ over $x\in\mathbb{R}^n$, where $A$ is symmetric positive definite. Measure how the number of gradient descent iterations depends on the condition number $\kappa$ and dimension $n$.

### Practical work (5 points)

1. For selected $n$ and $\kappa$, generate a random $n\times n$ matrix $A$ with condition number $\kappa$ and a random vector $b$. One construction is $A=\operatorname{diag}(1,a_2,\ldots,a_{n-1},\kappa)$ with the interior entries sampled uniformly on $[1,\kappa]$.
2. Run gradient descent and record $I(n,\kappa)$, the number of iterations required to reach tolerance $10^{-6}$.
3. Fix $n$ and plot $I(n,\kappa)$ for $\kappa\in[1,1000]$.
4. Repeat for $n=10,100,1000,10000$ and explain the observed dependence on condition number and dimension.

### Notebook results

The [notebook](SGD.ipynb) generates the quadratic problems and plots four iteration-count curves. It uses a constant step of $1/\lambda_{\max}(A)$ and stops when the gradient norm is at most $10^{-6}$.

---

## Русская версия

**Тема** — Градиентный спуск для выпуклой квадратичной функции.

Минимизировать $f(x)=\tfrac12 x^\top Ax+b^\top x$ по $x\in\mathbb{R}^n$, где $A$ — симметричная положительно определённая матрица. Исследовать зависимость числа итераций от числа обусловленности $\kappa$ и размерности $n$.

### Практика (5 баллов)

1. Для заданных $n$ и $\kappa$ сгенерировать случайную матрицу $A$ размера $n\times n$ с числом обусловленности $\kappa$ и случайный вектор $b$. Например, взять $A=\operatorname{diag}(1,a_2,\ldots,a_{n-1},\kappa)$, распределив внутренние элементы равномерно на $[1,\kappa]$.
2. Запустить градиентный спуск и измерить $I(n,\kappa)$ — число итераций до достижения точности $10^{-6}$.
3. Зафиксировать $n$ и построить график $I(n,\kappa)$ при $\kappa\in[1,1000]$.
4. Повторить для $n=10,100,1000,10000$ и объяснить наблюдаемую зависимость от обусловленности и размерности.

### Результаты в ноутбуке

[Ноутбук](SGD.ipynb) генерирует квадратичные задачи и строит четыре кривые числа итераций. Метод использует постоянный шаг $1/\lambda_{\max}(A)$ и останавливается при норме градиента не выше $10^{-6}$.
