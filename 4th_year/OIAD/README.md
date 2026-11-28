# FAMCS Fundamentals of Data Mining (OIAD)

## English Version

**Course:** Fundamentals of Data Mining

The course covers exploratory analysis, regression, classification, and text processing. The laboratory works use Python and Jupyter notebooks to fit models, evaluate their predictions, and interpret the results.

---

## Laboratory Works

- [Lab 1 — Descriptive Statistics](Lab1/README.md) — descriptive measures, distributions, outliers, and normality tests.
- [Lab 2 — Simple Linear Regression](Lab2/README.md) — five model forms, regression metrics, and residual plots.
- [Lab 3 — Multiple Linear Regression](Lab3/README.md) — partial correlation, Ridge and Lasso, coefficient significance and stability, and residual diagnostics.
- [Lab 4 — Binary Classification](Lab4/README.md) — SVM, logistic regression, KNN, decision trees, and threshold selection.
- [Lab 5 — Text Processing](Lab5/README.md) — TF-IDF, SMS spam classification with XGBoost and LightGBM, and n-gram language models.

---

## Running the Notebooks

With a Python 3.13 virtual environment activated, run these commands from the `OIAD` directory:

```bash
python -m pip install -r requirements.txt
jupyter notebook
```

Copy the original course data into a local `datasets/` directory alongside `Lab1/`–`Lab5/`. Git ignores this directory. Open the notebook from its laboratory folder so it can resolve `../datasets/`.

| Input file | Laboratory works |
| --- | --- |
| `players.csv` | 1, 3 |
| `auto-mpg.csv` | 2 |
| `student.csv` | 4 |
| `sms_spam.csv` | 5 |
| `crime_and_punishment.txt` | 5 |

---

## Русская версия

**Дисциплина:** Основы интеллектуального анализа данных

Курс охватывает разведочный анализ данных, регрессию, классификацию и обработку текста. В лабораторных работах модели обучаются и оцениваются на Python в ноутбуках Jupyter.

---

## Лабораторные работы

- [Лабораторная 1 — Описательные статистики](Lab1/README.md) — числовые характеристики, визуализация распределений, выбросы и проверка нормальности.
- [Лабораторная 2 — Линейная регрессия с одним признаком](Lab2/README.md) — пять форм модели, метрики регрессии и графики остатков.
- [Лабораторная 3 — Многомерная линейная регрессия](Lab3/README.md) — частная корреляция, Ridge и Lasso, значимость и устойчивость коэффициентов, анализ остатков.
- [Лабораторная 4 — Бинарная классификация](Lab4/README.md) — SVM, логистическая регрессия, KNN, деревья решений и подбор порога.
- [Лабораторная 5 — Обработка текста](Lab5/README.md) — TF-IDF, классификация SMS-спама с XGBoost и LightGBM и n-граммные языковые модели.

---

## Запуск ноутбуков

Активировать виртуальное окружение с Python 3.13 и выполнить команды из каталога `OIAD`:

```bash
python -m pip install -r requirements.txt
jupyter notebook
```

Скопировать исходные данные курса в локальную папку `datasets/` рядом с `Lab1/`–`Lab5/`. Git игнорирует эту папку. Открыть ноутбук из каталога лабораторной, чтобы он мог прочитать данные по пути `../datasets/`.

| Входной файл | Лабораторные работы |
| --- | --- |
| `players.csv` | 1, 3 |
| `auto-mpg.csv` | 2 |
| `student.csv` | 4 |
| `sms_spam.csv` | 5 |
| `crime_and_punishment.txt` | 5 |
