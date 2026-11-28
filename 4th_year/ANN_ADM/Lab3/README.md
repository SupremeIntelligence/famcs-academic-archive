# FAMCS Artificial Neural Networks and Applied Data Mining Lab 3

## English Version

**Topic** — Logistic Regression and Decision Thresholds

**Data** — Telco Customer Churn for the example and `../datasets/players.csv` for the practical work.

### Assignment

1. Audit the data and explain at least four possible sources of leakage. Define the positive class, its prevalence, and the costs of false positives (FP) and false negatives (FN).
2. Derive the gradient of binary cross-entropy for logistic regression. Fit preprocessing and the classifier in one pipeline with a stratified split and compare it with a dummy baseline.
3. Inspect the confusion matrix and compute accuracy, precision, recall, F1, ROC-AUC, average precision (AP), and log loss. Explain how dropping prevalence from 26% to 5% affects precision at the same recall.
4. Select thresholds on validation for FN-to-FP cost ratios of 1, 5, 20, and 100 in the churn example. Evaluate them on test. In the practical work, compare with the default 0.5 threshold and constrain the number of positive decisions to 50, 100, or 500 per 10,000 cases.
5. Compare the baseline logistic model with class weighting. Report the main metric, selected threshold, and practical limitations in 5–7 sentences. Compare experiment logs in Weights & Biases if tracking is enabled.
6. Optional. Relate ROC-AUC to the probability that a positive example receives a higher score than a negative example.

### Results

Logistic regression reached a test ROC-AUC of 0.832 on Telco. The practical work compares the default threshold with thresholds selected for different error costs and workloads.

Open the [notebook](ANN_ADM_lab3.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Логистическая регрессия и пороги решения

**Данные** — Telco Customer Churn для примера и `../datasets/players.csv` для практикума.

### Задание

1. Провести аудит данных и объяснить не менее четырёх возможных источников утечки. Определить положительный класс, его долю и стоимость ложноположительных (FP) и ложноотрицательных (FN) решений.
2. Вывести градиент бинарной кросс-энтропии для логистической регрессии. Поместить предобработку и классификатор в один пайплайн, использовать стратифицированное разбиение и сравнить модель с DummyClassifier.
3. Разобрать матрицу ошибок и рассчитать accuracy, precision, recall, F1, ROC-AUC, average precision (AP) и log loss. Объяснить, как изменение доли положительного класса с 26% до 5% влияет на precision при том же recall.
4. На примере оттока подобрать пороги на валидации при отношениях стоимости FN к FP 1, 5, 20 и 100, затем оценить их на тесте. В практикуме сравнить с порогом 0,5 и ограничить число положительных решений до 50, 100 или 500 на 10 000 объектов.
5. Сравнить базовую логистическую регрессию со взвешиванием классов. В 5–7 предложениях указать основную метрику, выбранный порог и ограничения. Если логирование включено, сравнить эксперименты в Weights & Biases.
6. Задание со звёздочкой. Связать ROC-AUC с вероятностью того, что положительный объект получит более высокий скор, чем отрицательный.

### Результаты

На Telco логистическая регрессия показала ROC-AUC 0,832 на тесте. В практикуме порог по умолчанию сопоставляется с порогами, выбранными при разных затратах на ошибки и ограничениях нагрузки.

Открыть [ноутбук](ANN_ADM_lab3.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
