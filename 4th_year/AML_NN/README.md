# FAMCS Applied Machine Learning and Neural Networks

## English Version

**Course** — Applied Machine Learning and Neural Networks

The laboratory works in this archive cover regression, classification, clustering, and evaluation. They use Python and Jupyter to compare models under fixed experimental protocols, interpret predictions, and document decisions.

---

## Laboratory Works

- [Lab 2 — Linear and Logistic Regression](Lab2/README.md) — online purchase intent, gradient descent, regularization, and utility-based thresholds.
- [Lab 3 — k-Nearest Neighbors and Naive Bayes](Lab3/README.md) — SMS spam filtering with structural and sparse text features.
- [Lab 4 — Decision Trees and Ensembles](Lab4/README.md) — pruning, random forests, gradient boosting, and subgroup evaluation on Adult Income.
- [Lab 5 — Support Vector Machines and Features](Lab5/README.md) — scaling, kernel tuning, feature selection, and PCA.
- [Lab 6 — Clustering and Dimensionality Reduction](Lab6/README.md) — clustering stability, Gaussian mixtures, PCA, and t-SNE.
- [Lab 7 — Model Evaluation](Lab7/README.md) — out-of-fold predictions, thresholds, calibration, bootstrap intervals, and error slices.

## Running the Notebooks

Create a Python 3.13 environment from the course directory.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

Open each notebook from its `LabN/` directory. Lab 4 includes CatBoost and nested cross-validation and can take several minutes. Lab 6 runs t-SNE with the dependencies above and also runs UMAP when `umap-learn` is installed.

## Datasets

Put the external files in the Git-ignored `datasets/` directory at the course root. Extract ZIP archives to obtain the named data files. In Lab 4, save the UCI CSV as `adult.csv`. The SMS, Adult, and Seeds notebooks can also load their datasets from UCI when the local file is absent and the network is available.

| Local file | Lab | Source |
| --- | ---: | --- |
| `online_shoppers_intention.csv` | 2 | [UCI Online Shoppers](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset) |
| `SMSSpamCollection` | 3 | [UCI SMS Spam Collection ZIP](https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip) |
| `adult.csv` | 4 | [UCI Adult CSV](https://archive.ics.uci.edu/static/public/2/data.csv) |
| `seeds_dataset.txt` | 6 | [UCI Seeds ZIP](https://archive.ics.uci.edu/static/public/236/seeds.zip) |

Wine, Wisconsin Diagnostic Breast Cancer, and Diabetes are available through scikit-learn's built-in loaders.

---

## Русская версия

**Дисциплина** — Прикладное машинное обучение и нейронные сети

В архиве собраны лабораторные по регрессии, классификации, кластеризации и оценке моделей. В работах используются Python и Jupyter для сравнения моделей по фиксированному протоколу, интерпретации прогнозов и обоснования решений.

---

## Лабораторные работы

- [Лабораторная 2 — Линейная и логистическая регрессия](Lab2/README.md) — прогноз покупки, градиентный спуск, регуляризация и выбор порога по полезности.
- [Лабораторная 3 — Ближайшие соседи и наивный Байес](Lab3/README.md) — фильтрация SMS-спама по структурным и текстовым признакам.
- [Лабораторная 4 — Деревья решений и ансамбли](Lab4/README.md) — обрезка деревьев, случайный лес, градиентный бустинг и аудит подгрупп на Adult Income.
- [Лабораторная 5 — Метод опорных векторов и признаки](Lab5/README.md) — масштабирование, настройка ядер, отбор признаков и PCA.
- [Лабораторная 6 — Кластеризация и снижение размерности](Lab6/README.md) — устойчивость кластеров, гауссовские смеси, PCA и t-SNE.
- [Лабораторная 7 — Оценка качества моделей](Lab7/README.md) — OOF-прогнозы, пороги, калибровка, bootstrap-интервалы и срезы ошибок.

## Запуск ноутбуков

Создать окружение с Python 3.13 из каталога курса.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

Открыть каждый ноутбук из каталога `LabN/`. Работа 4 включает CatBoost и вложенную кросс-валидацию и может выполняться несколько минут. В работе 6 t-SNE запускается с указанными зависимостями, а UMAP выполняется при наличии пакета `umap-learn`.

## Данные

Поместить внешние файлы в каталог `datasets/` в корне курса. Git игнорирует этот каталог. Из ZIP-архивов извлечь указанные в таблице файлы. CSV для работы 4 сохранить под именем `adult.csv`. Ноутбуки с SMS, Adult и Seeds могут также загрузить данные из UCI при отсутствии локальной копии и наличии сети.

| Локальный файл | Работа | Источник |
| --- | ---: | --- |
| `online_shoppers_intention.csv` | 2 | [UCI Online Shoppers](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset) |
| `SMSSpamCollection` | 3 | [Архив SMS Spam Collection в UCI](https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip) |
| `adult.csv` | 4 | [CSV Adult в UCI](https://archive.ics.uci.edu/static/public/2/data.csv) |
| `seeds_dataset.txt` | 6 | [Архив Seeds в UCI](https://archive.ics.uci.edu/static/public/236/seeds.zip) |

Wine, Wisconsin Diagnostic Breast Cancer и Diabetes входят в scikit-learn и загружаются встроенными функциями.
