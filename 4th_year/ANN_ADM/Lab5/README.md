# FAMCS Artificial Neural Networks and Applied Data Mining Lab 5

## English Version

**Topic** — Cross-Validation and Regularization

**Data** — California Housing for the example and `../datasets/players.csv` for the practical work.

### Assignment

1. Measure RMSE across eight holdout splits and compare the variation with K-fold cross-validation. Keep preprocessing and the estimator in one pipeline.
2. Tune polynomial degree and regularization strength by grid search on training data. Interpret the curve of cross-validated RMSE against `alpha` and compare the effect of regularization on linear and cubic models.
3. Derive the Ridge solution $\hat{w}=(X^\top X+\lambda I)^{-1}X^\top y$ and explain how the penalty affects multicollinearity.
4. Specify the practical target, its units and a measure of acceptable accuracy. Compare ordinary least squares with Ridge, Lasso, and Elastic Net on the same cross-validation splits. Tune the regularized models by cross-validation.
5. Select a pipeline, evaluate it on the held-out test set, and summarize the metric, hyperparameters, and effect of regularization in 5–7 sentences.

### Results

For player valuation, all four models had cross-validated RMSE close to €4.05 million. Elastic Net had the lowest value, only slightly ahead of ordinary least squares.

Open the [notebook](ANN_ADM_lab5.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Кросс-валидация и регуляризация

**Данные** — California Housing для примера и `../datasets/players.csv` для практикума.

### Задание

1. Измерить RMSE на восьми отложенных разбиениях и сопоставить разброс с K-блочной кросс-валидацией. Объединить предобработку и модель в одном пайплайне.
2. Подобрать степень полинома и силу регуляризации поиском по сетке на обучающей выборке. Объяснить форму кривой RMSE кросс-валидации от `alpha` и сравнить эффект регуляризации для линейной и кубической моделей.
3. Вывести решение Ridge $\hat{w}=(X^\top X+\lambda I)^{-1}X^\top y$ и объяснить влияние штрафа при мультиколлинеарности.
4. Определить целевую переменную практикума, её единицы и критерий приемлемого качества. Сравнить метод наименьших квадратов, Ridge, Lasso и Elastic Net на одних и тех же блоках кросс-валидации. Настроить параметры регуляризованных моделей по кросс-валидации.
5. Выбрать пайплайн, оценить его на отложенном тесте и подвести итоги в 5–7 предложениях, указав метрику, гиперпараметры и эффект регуляризации.

### Результаты

При прогнозе стоимости игроков RMSE кросс-валидации у всех четырёх моделей составила около 4,05 млн евро. Elastic Net показал наименьшее значение с небольшим отрывом от метода наименьших квадратов.

Открыть [ноутбук](ANN_ADM_lab5.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
