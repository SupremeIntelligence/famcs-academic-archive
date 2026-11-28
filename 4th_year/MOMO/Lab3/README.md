# FAMCS Optimization Methods in Machine Learning Lab 3

## English Version

**Topic** — Support vector machines in the regression and classification assignment.

For a linearly separable sample $\{(x_i,y_i)\}_{i=1}^m$ with $x_i\in\mathbb{R}^n$ and $y_i\in\{-1,1\}$, the hard-margin SVM problem is

$$
\begin{aligned}
\min_{w,b}\quad &\frac12\lVert w\rVert_2^2\\
\text{subject to}\quad &y_i(w^\top x_i+b)\ge 1,\qquad i=1,\ldots,m.
\end{aligned}
$$

### Theory

1. Derive the dual problem (2 points). As an optional hint, write it in matrix form with samples in the rows of $X\in\mathbb{R}^{m\times n}$ and $Y=\operatorname{diag}(y_1,\ldots,y_m)$.
2. State the KKT conditions and give explicit formulas for obtaining the primal solution $(w^*,b^*)$ from a dual solution $\lambda^*$ (2 points).
3. Explain why only support vectors contribute to $w^*$ (1 point).

### Practical work

1. Generate a two-dimensional, linearly separable sample with 40 or 50 points and fit a linear SVM. Use `sklearn.svm.SVC(kernel="linear")` in Python or `fitcsvm` in MATLAB. Plot the classes, decision line and both margin lines, support vectors, and the rule used to generate the labels (2 points).
2. Fit a multiclass SVM to `multi-class.csv`. Plot the classes and their decision boundaries (3 points).

### Notebook results

The [notebook](SVM.ipynb) shows a 50-point binary example and compares linear and RBF kernels on `../datasets/multi-class.csv`. The saved binary run has zero training errors and three support vectors.

---

## Русская версия

**Тема** — Метод опорных векторов в расчётно-графическом задании по регрессии и классификации.

Для линейно разделимой выборки $\{(x_i,y_i)\}_{i=1}^m$, где $x_i\in\mathbb{R}^n$ и $y_i\in\{-1,1\}$, задача SVM с жёстким зазором имеет вид

$$
\begin{aligned}
\min_{w,b}\quad &\frac12\lVert w\rVert_2^2\\
\text{при условиях}\quad &y_i(w^\top x_i+b)\ge 1,\qquad i=1,\ldots,m.
\end{aligned}
$$

### Теория

1. Построить двойственную задачу (2 балла). Необязательная подсказка — записать её в матричном виде, поместив объекты в строки $X\in\mathbb{R}^{m\times n}$ и обозначив $Y=\operatorname{diag}(y_1,\ldots,y_m)$.
2. Записать условия ККТ и явные формулы восстановления решения прямой задачи $(w^*,b^*)$ по двойственному решению $\lambda^*$ (2 балла).
3. Обосновать, почему вклад в $w^*$ вносят только опорные векторы (1 балл).

### Практика

1. Сгенерировать двумерную линейно разделимую выборку из 40 или 50 объектов и обучить линейный SVM. В Python использовать `sklearn.svm.SVC(kernel="linear")`, в MATLAB — `fitcsvm`. На графике показать классы, разделяющую прямую и обе границы полосы, опорные векторы и правило, использованное при генерации меток (2 балла).
2. Обучить многоклассовый SVM на `multi-class.csv` и изобразить объекты по классам и границы решений (3 балла).

### Результаты в ноутбуке

В [ноутбуке](SVM.ipynb) приведён бинарный пример на 50 точках и сравнение линейного и RBF-ядер на `../datasets/multi-class.csv`. В сохранённом бинарном запуске получено ноль ошибок на обучении и три опорных вектора.
