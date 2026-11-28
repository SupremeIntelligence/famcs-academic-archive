# FAMCS Artificial Neural Networks and Applied Data Mining Lab 4

## English Version

**Topic** — Classification Methods and Model Comparison

**Data** — Telco Customer Churn (`../datasets/telco_churn.csv`).

### Assignment

1. Use the same stratified train, validation, and test split for all models. Sweep the number of neighbors in kNN, plot validation AP against $k$, and compare results with and without scaling.
2. Compare Gaussian and Bernoulli naive Bayes by validation AP, ROC-AUC and F1. Explain how the feature assumptions affect the results.
3. Vary tree depth and compare training and validation AP to locate overfitting. Compare a single tree with a random forest, histogram gradient boosting, and the logistic regression baseline.
4. Compare the top ten features by random-forest impurity importance and boosting permutation importance. Relate them to the coefficients of the logistic model.
5. Select the best model by validation AP and evaluate it on test. Summarize the results and model choice in 5–7 sentences, including the tradeoffs in speed and interpretability.
6. Optional. Derive the variance of the mean of ensemble predictions and explain the role of correlation between trees.

### Results

Logistic regression achieved the highest validation AP in the final comparison and reached a test ROC-AUC of 0.832.

Open the [notebook](ANN_ADM_lab4.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Методы классификации и сравнение моделей

**Данные** — Telco Customer Churn (`../datasets/telco_churn.csv`).

### Задание

1. Использовать одинаковое стратифицированное разбиение на обучение, валидацию и тест для всех моделей. Перебрать число соседей kNN, построить зависимость валидационной AP от $k$ и сравнить результаты с масштабированием и без него.
2. Сопоставить гауссовский и бернуллиевский наивные байесовские классификаторы по AP, ROC-AUC и F1 на валидации. Связать результаты с допущениями о признаках.
3. Перебрать глубину дерева и сравнить AP на обучении и валидации, чтобы выявить переобучение. Сопоставить одиночное дерево со случайным лесом, гистограммным градиентным бустингом и логистической регрессией.
4. Сравнить десять лучших признаков по снижению неоднородности в случайном лесе и по перестановочной важности в бустинге. Сопоставить их с коэффициентами логистической регрессии.
5. Выбрать модель по AP на валидации и оценить её на тесте. В 5–7 предложениях обосновать выбор с учётом качества, скорости и интерпретируемости.
6. Задание со звёздочкой. Вывести дисперсию среднего прогноза ансамбля и объяснить роль корреляции между деревьями.

### Результаты

В итоговом сравнении логистическая регрессия показала наибольшую AP на валидации и ROC-AUC 0,832 на тесте.

Открыть [ноутбук](ANN_ADM_lab4.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
