# FAMCS Optimization Methods in Machine Learning

## English Version

**Course** — Optimization Methods in Machine Learning

The laboratory works connect optimization problems with regression, classification, and multidimensional scaling. They cover duality and optimality conditions, coefficient regularization, and the convergence of first-order methods.

---

## Laboratory Works

- [Lab 2 — LASSO](Lab2/README.md) — duality, coefficient paths, and the regularization threshold.
- [Lab 3 — Support Vector Machines](Lab3/README.md) — the hard-margin dual, support vectors, and multiclass decision boundaries.
- [Lab 4 — Gradient Descent on a Convex Quadratic](Lab4/README.md) — iteration counts as a function of condition number and dimension.
- [Lab 5 — Logistic Regression](Lab5/README.md) — gradient verification, fixed steps, and Armijo backtracking.
- [Lab 6 — Multidimensional Scaling](Lab6/README.md) — an assignment on reconstructing planar city coordinates from pairwise distances.

## Running the Notebooks

From the course directory, create a Python 3.13 environment and start Jupyter Notebook.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

Open the notebook in its laboratory folder so it resolves `../datasets/`. Lab 4 generates its own inputs. Lab 6 is provided as an assignment statement with the required distance tables named there.

## Datasets

Place course CSV files in the Git-ignored `datasets/` folder alongside the laboratory directories.

| File | Lab | Expected format |
| --- | ---: | --- |
| `Boston.csv` | 2 | Boston Housing with column headers, an index column, and target `medv`. [MASS Boston dataset](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/Boston.html) |
| `multi-class.csv` | 3 | Course data with the columns `x`, `y`, and `flag`. |
| `ionosphere.csv` | 5 | Headerless Ionosphere data with labels `g` and `b` in the last column. [UCI Ionosphere](https://archive.ics.uci.edu/dataset/52/ionosphere) |

---

## Русская версия

**Дисциплина** — Методы оптимизации в машинном обучении

Лабораторные работы связывают задачи оптимизации с регрессией, классификацией и многомерным шкалированием. В них рассматриваются двойственность и условия оптимальности, регуляризация коэффициентов и сходимость методов первого порядка.

---

## Лабораторные работы

- [Лабораторная 2 — LASSO](Lab2/README.md) — двойственность, траектории коэффициентов и порог регуляризации.
- [Лабораторная 3 — Метод опорных векторов](Lab3/README.md) — двойственная задача SVM с жёстким зазором, опорные векторы и многоклассовые границы решений.
- [Лабораторная 4 — Градиентный спуск для выпуклой квадратичной функции](Lab4/README.md) — зависимость числа итераций от обусловленности и размерности.
- [Лабораторная 5 — Логистическая регрессия](Lab5/README.md) — проверка градиента, постоянные шаги и бэктрекинг по условию Армихо.
- [Лабораторная 6 — Многомерное шкалирование](Lab6/README.md) — условие задачи о восстановлении координат городов на плоскости по попарным расстояниям.

## Запуск ноутбуков

Из каталога курса создать окружение с Python 3.13 и запустить Jupyter Notebook.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

Открыть ноутбук из каталога лабораторной, чтобы он мог читать `../datasets/`. Лабораторная 4 генерирует данные. Для лабораторной 6 приведено условие с именами файлов матриц расстояний.

## Данные

Поместить CSV курса в папку `datasets/` рядом с каталогами лабораторных. Git игнорирует эту папку.

| Файл | Работа | Ожидаемый формат |
| --- | ---: | --- |
| `Boston.csv` | 2 | Boston Housing с заголовками, индексом и целевым столбцом `medv`. [Набор Boston из MASS](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/Boston.html) |
| `multi-class.csv` | 3 | Выборка курса со столбцами `x`, `y` и `flag`. |
| `ionosphere.csv` | 5 | Ionosphere без заголовка с метками `g` и `b` в последнем столбце. [Ionosphere в UCI](https://archive.ics.uci.edu/dataset/52/ionosphere) |
