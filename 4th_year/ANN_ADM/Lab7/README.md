# FAMCS Artificial Neural Networks and Applied Data Mining Lab 7

## English Version

**Topic** — Anomaly Detection

**Data** — A synthetic labeled example and `../datasets/players.csv` for the practical work.

### Assignment

1. Compare z-scores, Tukey's rule, Isolation Forest, Local Outlier Factor (LOF), and One-Class SVM on the synthetic example. Evaluate anomaly scores by ROC-AUC and AP.
2. For Isolation Forest, count TP, FP, and FN at 5% contamination. Examine how 2% and 15% affect decisions, and explain the implications of class imbalance for interpreting metrics.
3. Select and standardize numerical player features after handling missing values. Apply a z-score cutoff of 3 and Tukey's rule, then compare their flags with those of Isolation Forest and LOF at an expected anomaly rate.
4. Plot anomalous records in the first two principal components. Compare which records the methods share and whether flagged points are isolated or form groups.
5. In 5–7 sentences, justify the method and threshold, interpret flagged records, and describe limitations such as sparse labels, drift, and the cost of false alerts.
6. Optional. Explain why AP is more informative than ROC-AUC for assessing detection of very rare anomalies.

### Results

On the labeled synthetic data, Isolation Forest reached ROC-AUC of 0.988 and AP of 0.770. The player plots show where Isolation Forest and LOF flag different records.

Open the [notebook](ANN_ADM_lab7.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Обнаружение аномалий

**Данные** — Синтетический пример с метками и `../datasets/players.csv` для практикума.

### Задание

1. Сравнить z-оценки, правило Тьюки, Isolation Forest, Local Outlier Factor (LOF) и One-Class SVM на синтетическом наборе. Оценить скоры аномальности по ROC-AUC и AP.
2. Для Isolation Forest подсчитать TP, FP и FN при ожидаемой доле выбросов 5%. Посмотреть, как разметку меняют значения 2% и 15%, и объяснить влияние дисбаланса на метрики.
3. Выбрать числовые признаки игроков, обработать пропуски и стандартизовать данные. Применить порог z-оценки 3 и правило Тьюки, затем сопоставить найденные записи с результатами Isolation Forest и LOF при ожидаемой доле аномалий.
4. Отобразить аномальные записи в координатах первых двух главных компонент. Сравнить пересечение результатов и определить, образуют ли аномалии отдельные группы.
5. В 5–7 предложениях обосновать метод и порог, интерпретировать обнаруженные записи и указать ограничения, включая нехватку меток, дрейф и стоимость ложных срабатываний.
6. Задание со звёздочкой. Объяснить, почему AP информативнее ROC-AUC при оценке детекции очень редких аномалий.

### Результаты

На синтетических данных с метками Isolation Forest показал ROC-AUC 0,988 и AP 0,770. На графиках игроков видно, где расходится разметка Isolation Forest и LOF.

Открыть [ноутбук](ANN_ADM_lab7.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
