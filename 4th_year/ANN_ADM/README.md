# FAMCS Artificial Neural Networks and Applied Data Mining

## English Version

**Course** — Artificial Neural Networks and Applied Data Mining

The course covers data preparation, supervised and unsupervised learning, and neural networks in Python. The labs progress from exploratory analysis and classical models in scikit-learn to multilayer perceptrons and convolutional networks in PyTorch.

---

## Laboratory Works

- [Lab 1 — Exploratory Data Analysis and Preprocessing](Lab1/README.md) — descriptive statistics, cleaning, feature engineering, and sales visualization.
- [Lab 2 — Linear Regression and Model Evaluation](Lab2/README.md) — market-value prediction, regression metrics, and residual analysis.
- [Lab 3 — Logistic Regression and Decision Thresholds](Lab3/README.md) — churn prediction, class imbalance, and cost-sensitive threshold selection.
- [Lab 4 — Classification Methods and Model Comparison](Lab4/README.md) — nearest neighbors, naive Bayes, decision trees, and ensembles.
- [Lab 5 — Cross-Validation and Regularization](Lab5/README.md) — cross-validation, grid search, Ridge, Lasso, and Elastic Net.
- [Lab 6 — Clustering and Principal Component Analysis](Lab6/README.md) — k-means, agglomerative clustering, DBSCAN, and PCA.
- [Lab 7 — Anomaly Detection](Lab7/README.md) — threshold rules, Isolation Forest, LOF, and One-Class SVM.
- [Lab 8 — Multilayer Perceptrons in PyTorch](Lab8/README.md) — tabular classification and regression, learning curves, and early stopping.
- [Lab 9 — Convolutional Neural Networks and Transfer Learning](Lab9/README.md) — digit recognition, pooling, and freezing a learned feature extractor.

## Running the Notebooks

From the course directory, create a Python 3.13 environment and start Jupyter Notebook.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

Open the notebook in its `LabN/` directory and run the cells in order. Labs 3–9 disable Weights & Biases tracking by default. To record runs in your own account, authenticate with `wandb login` and start Jupyter with `WANDB_MODE=online jupyter notebook`.

## Datasets

Place the files below in the Git-ignored `datasets/` directory at the course root. Labs 1 and 9 use generated or built-in data. Lab 6 also includes the built-in Wine dataset. The notebooks can fetch the Telco and Housing examples if those local files are absent and the network is available.

| Local file | Labs | Source |
| --- | --- | --- |
| `players.csv` | 2, 3, 5, 6, 7, 8 | [Stefano Leone — FIFA 22](https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset?select=players_22.csv) |
| `telco_churn.csv` | 3, 4, 8 | [IBM — Telco Customer Churn](https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv) |
| `housing.csv` | 5 | [Aurélien Géron — California Housing](https://github.com/ageron/handson-ml2/blob/master/datasets/housing/housing.csv) |

To prepare `players.csv`, place the downloaded `players_22.csv` in the course directory temporarily and run the following code from there with the environment activated.

```python
from pathlib import Path

import pandas as pd

columns = [
    "sofifa_id", "overall", "value_eur", "wage_eur",
    "age", "height_cm", "weight_kg",
]
Path("datasets").mkdir(exist_ok=True)
pd.read_csv("players_22.csv", usecols=columns)[columns].to_csv(
    "datasets/players.csv", index=False
)
```

---

## Русская версия

**Дисциплина** — Искусственные нейронные сети и прикладной интеллектуальный анализ данных

Курс охватывает подготовку данных, обучение с учителем и без учителя и нейросетевые методы на Python. Лабораторные работы идут от разведочного анализа и классических моделей scikit-learn до многослойных перцептронов и свёрточных сетей в PyTorch.

---

## Лабораторные работы

- [Лабораторная 1 — Разведочный анализ и обработка данных](Lab1/README.md) — описательные статистики, очистка, построение признаков и визуализация продаж.
- [Лабораторная 2 — Линейная регрессия и оценка качества](Lab2/README.md) — прогноз рыночной стоимости, метрики регрессии и анализ остатков.
- [Лабораторная 3 — Логистическая регрессия и пороги решения](Lab3/README.md) — прогноз оттока, дисбаланс классов и подбор порога с учётом стоимости ошибок.
- [Лабораторная 4 — Методы классификации и сравнение моделей](Lab4/README.md) — ближайшие соседи, наивный Байес, деревья решений и ансамбли.
- [Лабораторная 5 — Кросс-валидация и регуляризация](Lab5/README.md) — кросс-валидация, поиск по сетке, Ridge, Lasso и Elastic Net.
- [Лабораторная 6 — Кластеризация и метод главных компонент](Lab6/README.md) — k-means, агломеративная кластеризация, DBSCAN и PCA.
- [Лабораторная 7 — Обнаружение аномалий](Lab7/README.md) — пороговые правила, Isolation Forest, LOF и One-Class SVM.
- [Лабораторная 8 — Многослойные перцептроны в PyTorch](Lab8/README.md) — классификация и регрессия на табличных данных, кривые обучения и ранняя остановка.
- [Лабораторная 9 — Свёрточные нейросети и перенос обучения](Lab9/README.md) — распознавание цифр, пулинг и заморозка обученных свёрточных слоёв.

## Запуск ноутбуков

Из каталога курса создать окружение с Python 3.13 и запустить Jupyter Notebook.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

Открыть ноутбук из каталога `LabN/` и выполнить ячейки по порядку. В работах 3–9 отправка метрик в Weights & Biases по умолчанию отключена. Для записи экспериментов в свой аккаунт выполнить `wandb login` и запустить Jupyter командой `WANDB_MODE=online jupyter notebook`.

## Данные

Поместить указанные файлы в папку `datasets/` в корне курса. Git игнорирует эту папку. В работах 1 и 9 используются синтетические или встроенные данные. В работе 6 также используется встроенный набор Wine. Если локальных файлов Telco и Housing нет, ноутбуки могут скачать их при наличии сети.

| Локальный файл | Работы | Источник |
| --- | --- | --- |
| `players.csv` | 2, 3, 5, 6, 7, 8 | [Stefano Leone — FIFA 22](https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset?select=players_22.csv) |
| `telco_churn.csv` | 3, 4, 8 | [IBM — Telco Customer Churn](https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv) |
| `housing.csv` | 5 | [Aurélien Géron — California Housing](https://github.com/ageron/handson-ml2/blob/master/datasets/housing/housing.csv) |

Чтобы получить `players.csv`, временно поместить скачанный `players_22.csv` в каталог курса и выполнить следующий код из этого каталога в активированном окружении.

```python
from pathlib import Path

import pandas as pd

columns = [
    "sofifa_id", "overall", "value_eur", "wage_eur",
    "age", "height_cm", "weight_kg",
]
Path("datasets").mkdir(exist_ok=True)
pd.read_csv("players_22.csv", usecols=columns)[columns].to_csv(
    "datasets/players.csv", index=False
)
```
