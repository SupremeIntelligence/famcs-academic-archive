# FAMCS Applied Machine Learning and Neural Networks Lab 7

## English Version

**Topic** — Model evaluation, calibration, decision thresholds, and uncertainty.

**Data** — Use scikit-learn's built-in Wisconsin Diagnostic Breast Cancer dataset (569 observations, 30 numeric features) for classification and Diabetes (442 observations, 10 features) for regression. Both are used to study evaluation protocols.

### Assignment

1. **Evaluation contract.** Define the observation, positive class, prediction time and horizon, proposed action, FP/FN costs, and acceptance criteria.
2. **Target audit and split.** Measure prevalence, create a stratified 75/25 split, and show the indices do not overlap. Set aside the test data for final evaluation.
3. **Baselines.** Compare the prior dummy classifier and logistic regression using five stratified folds on training data. Report accuracy, balanced accuracy, ROC-AUC, and AP.
4. **Confusion matrices.** Generate out-of-fold probabilities for logistic regression with preprocessing inside a pipeline. Compare confusion matrices at thresholds 0.3, 0.5, and 0.7.
5. **ROC and PR.** Plot both curves from out-of-fold probabilities, report ROC-AUC and AP, and mark the three threshold operating points.
6. **Constrained threshold.** Maximize recall at precision ≥ 0.90 or minimize cost 5·FN + FP. Choose the threshold using out-of-fold training predictions.
7. **Calibration.** Compare logistic regression and random forest on training data by log loss, Brier score, calibration curves, and score histograms. If justified, calibrate the forest with the sigmoid or isotonic method.
8. **Final evaluation.** Freeze the model, calibration, and threshold, train on all training data, and evaluate once on test. Report ROC-AUC, AP, log loss, Brier score, the confusion matrix, and threshold-dependent metrics.
9. **Uncertainty.** Use at least 2,000 paired bootstrap resamples of test predictions to estimate a 95% confidence interval for the difference in AP. Use the same sampled indices for both models in each replicate.
10. **Error slices.** Divide test into tertiles of one preselected feature. Show group size, prevalence, recall, precision, and Brier score. Explain uncertainty in small groups.
11. **Regression.** Compare DummyRegressor, Ridge, and RandomForestRegressor on Diabetes with five-fold CV. Compute MAE, RMSE, and R², and plot residuals for the best model.
12. **Model card and decision.** Write a one-page card with purpose, data, split, baselines, model, metrics with intervals, threshold, slices, limitations, risks, and monitoring. Choose deploy, pilot, or reject.

After each applicable task, explain how halving positive-class prevalence or increasing one error cost would change the conclusion. For regression, discuss the analogous effects of a target distribution shift or unequal costs for overprediction and underprediction.

### Grading

| Component | Weight |
| --- | ---: |
| Valid protocol and leakage prevention | 25% |
| Metrics and interpretation | 20% |
| Threshold, calibration, and cost | 20% |
| Uncertainty and slices | 15% |
| Code and reproducibility | 10% |
| Model card and decision | 10% |

### Results in the notebook

The final logistic model achieved test AP 0.9943. The paired bootstrap interval for the forest-minus-logistic AP included zero. Ridge achieved the lowest cross-validated RMSE on Diabetes.

Open the [completed notebook](AML_NN_lab7.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Оценка качества, калибровка, пороги решения и неопределённость.

**Данные** — Для классификации использовать встроенный в scikit-learn набор Wisconsin Diagnostic Breast Cancer (569 наблюдений, 30 числовых признаков), для регрессии — Diabetes (442 наблюдения, 10 признаков). Оба набора используются для изучения протокола оценки.

### Задание

1. **Контракт оценки.** Указать единицу наблюдения, положительный класс, момент и горизонт прогноза, действие, стоимость FP/FN и критерии принятия.
2. **Аудит цели и разбиение.** Определить долю положительного класса, сделать стратифицированное разбиение 75/25 и показать отсутствие общих индексов. Отложить тест для финальной оценки.
3. **Базовые модели.** Сопоставить DummyClassifier с априорными вероятностями и логистическую регрессию на пяти стратифицированных блоках обучающей выборки. Вывести accuracy, balanced accuracy, ROC-AUC и AP.
4. **Матрицы ошибок.** Получить OOF-вероятности логистической регрессии с предобработкой внутри пайплайна. Сравнить матрицы ошибок при порогах 0,3, 0,5 и 0,7.
5. **ROC и PR.** Построить обе кривые по OOF-вероятностям, рассчитать ROC-AUC и AP и отметить три рабочие точки.
6. **Порог с ограничением.** Максимизировать recall при precision ≥ 0,90 либо минимизировать стоимость 5·FN + FP. Выбирать порог по OOF-прогнозам обучающей выборки.
7. **Калибровка.** Сравнить логистическую регрессию и случайный лес на обучающих данных по log loss, Brier score, кривым калибровки и гистограммам скоров. При необходимости откалибровать лес сигмоидальным или изотоническим методом.
8. **Финальная оценка.** Зафиксировать модель, калибровку и порог, обучить на всей обучающей части и один раз оценить тест. Привести ROC-AUC, AP, log loss, Brier score, матрицу ошибок и пороговые метрики.
9. **Неопределённость.** Построить 95% парный bootstrap-интервал для разности AP по тестовым прогнозам с не менее чем 2 000 повторами. В каждом повторе использовать одинаковые индексы для обеих моделей.
10. **Срезы ошибок.** Разбить тест на терцили по одному заранее выбранному признаку. Привести размер, долю положительных, recall, precision и Brier score по срезам. Обсудить неопределённость для малых групп.
11. **Регрессия.** Сравнить DummyRegressor, Ridge и RandomForestRegressor на Diabetes с 5-блочной кросс-валидацией. Рассчитать MAE, RMSE и R², построить графики остатков лучшей модели.
12. **Карточка и решение.** На одной странице указать назначение, данные, разбиение, базовые модели, итоговую модель, метрики с интервалами, порог, срезы, ограничения, риски и мониторинг. Обосновать deploy, pilot или reject.

После каждого применимого задания объяснить, как изменится вывод при снижении доли положительного класса вдвое или росте цены одной ошибки. Для регрессии рассмотреть аналогичные эффекты сдвига распределения цели и разной стоимости завышения и занижения прогноза.

### Критерии оценивания

| Компонент | Вес |
| --- | ---: |
| Корректность протокола и защита от утечки | 25% |
| Метрики и интерпретация | 20% |
| Порог, калибровка и цена ошибок | 20% |
| Неопределённость и срезы | 15% |
| Код и воспроизводимость | 10% |
| Карточка модели и решение | 10% |

### Результаты в ноутбуке

Итоговая логистическая модель получила AP 0,9943 на тесте. Парный bootstrap-интервал разности AP случайного леса и логистической регрессии включил ноль. Для Diabetes наименьшую RMSE кросс-валидации показала Ridge.

Открыть [выполненный ноутбук](AML_NN_lab7.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
