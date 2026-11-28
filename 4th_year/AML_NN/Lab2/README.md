# FAMCS Applied Machine Learning and Neural Networks Lab 2

## English Version

**Topic** — Linear and logistic regression, gradient descent, decision thresholds, and regularization.

**Dataset** — Online Shoppers Purchasing Intention contains 12,330 online-store sessions, of which 1,908 end in a purchase. Use `PageValues` as the regression target and `Revenue` as the classification target. [UCI dataset](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset)

### Experimental protocol

- Use a 60/20/20 train, validation, and test split with `random_state=42` and stratification for classification.
- Fit preprocessing in a `ColumnTransformer` and `Pipeline` on training data. Start with dummy baselines. Tune hyperparameters and thresholds on validation, then evaluate once on test.
- Exclude `Revenue` from the regression predictors and `PageValues` from the early purchase-intent classifier. Discuss when each variable becomes available.

### Assignment

1. **Exploratory analysis.** Report shape, types, missing values, and duplicates. Compare purchase prevalence with the accuracy of always predicting no purchase. Plot the distributions of `PageValues`, `ProductRelated_Duration`, `BounceRates`, and `ExitRates`. Identify numerical, categorical, and binary features and at least two leakage or timing risks.
2. **Linear regression.** Compare `DummyRegressor`, `LinearRegression`, Ridge, and either Huber or quantile regression. Report MAE, RMSE, and R² on validation and test. Try `log1p(PageValues)`, explain the inverse transform, and plot observed values and residuals against predictions. Interpret R² in relation to the baseline.
3. **Logistic regression.** Compare `DummyClassifier`, logistic regression with and without balanced class weights, and `SGDClassifier(loss="log_loss")`. Report the confusion matrix, precision, recall, F1, ROC-AUC, average precision (AP), and log loss. Plot ROC, PR, and calibration curves. Explain the effect of imbalance and class weighting.
4. **Threshold and utility.** Use TP = +8, FP = −1, FN = −3, and TN = 0. Sweep thresholds 0.01–0.99 on validation. Compare maximum utility with threshold 0.5 and maximum F1, then apply the selected threshold to test.
5. **Gradient descent from scratch.** Implement a stable sigmoid, log loss, and its analytical gradient. Verify the gradient by finite differences. Plot loss against iteration for learning rates 0.001, 0.01, 0.1, and 1.0. Compare batch sizes 1, 32, 256, and the full training set for the same epoch budget, then add momentum with β = 0.9. Compare coefficients and metrics with scikit-learn under equivalent preprocessing and regularization.
6. **Regularization.** Compare L2, L1, and Elastic Net with compatible solvers. Sweep `C` over 0.001, 0.01, 0.1, 1, 10, and 100. Plot coefficient norm and validation AP against `C`. Report the ten largest absolute coefficients with their encoded feature names. Interpret them as associations.
7. **Optional analysis.** Compare a random split with a holdout based on `Month` and discuss the unknown year. Test `PageValues` under early and end-of-session decision scenarios. Estimate bootstrap intervals for ROC-AUC and AP or run stratified cross-validation.

### Submission

Submit a runnable notebook and a short report covering the prediction time, data, loss, metrics, baseline, preprocessing, thresholds, and experiment table. Include labeled plots, gradient-check evidence, library versions, and three to six findings with limitations and a follow-up experiment.

| Component | Points |
| --- | ---: |
| Problem formulation and data | 15 |
| Regression | 15 |
| Classification and metrics | 20 |
| Threshold and utility | 15 |
| Gradient descent and gradient check | 20 |
| Regularization and interpretation | 10 |
| Reproducibility and conclusions | 5 |

### Review questions

1. Why does logistic regression solve a classification problem? How does the training loss differ from a reporting metric?
2. Why is MSE more sensitive to outliers than MAE? Why is it important to fit scaling after splitting?
3. What does exp(wⱼ) mean? Why can the decision threshold differ from 0.5? What do ROC-AUC, AP, and log loss measure?
4. How does class weighting affect the boundary and probabilities? Why can a high learning rate diverge, and what does a finite-difference gradient check verify?
5. How do the geometries of L1 and L2 differ? When is `SGDClassifier` preferable to `LogisticRegression`?

### Results in the notebook

Ridge achieved a test RMSE of 16.923 versus 17.360 for the dummy baseline. Balanced logistic regression reached test ROC-AUC 0.760 and AP 0.354. The validation-selected threshold of 0.26 increased test utility from 1,338 to 1,439.

Open the [completed notebook](AML_NN_lab2.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Линейная и логистическая регрессия, градиентный спуск, пороги решения и регуляризация.

**Данные** — Online Shoppers Purchasing Intention содержит 12 330 сессий интернет-магазина, из них 1 908 завершились покупкой. Цель регрессии — `PageValues`, цель классификации — `Revenue`. [Датасет UCI](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset)

### Протокол эксперимента

- Использовать разбиение train, validation и test 60/20/20 с `random_state=42` и стратификацией для классификации.
- Обучать предобработку в `ColumnTransformer` и `Pipeline` только на обучении. Начать с Dummy-моделей. Подбирать гиперпараметры и пороги на валидации, затем один раз оценивать на тесте.
- Исключить `Revenue` из признаков регрессии и `PageValues` из раннего прогноза покупки. Объяснить, когда становится доступна каждая переменная.

### Задание

1. **Разведочный анализ.** Проверить размер, типы, пропуски и дубликаты. Сравнить долю покупок с accuracy правила «всегда нет покупки». Построить распределения `PageValues`, `ProductRelated_Duration`, `BounceRates` и `ExitRates`. Выделить числовые, категориальные и бинарные признаки. Описать не менее двух рисков утечки или временного несоответствия.
2. **Линейная регрессия.** Сравнить `DummyRegressor`, `LinearRegression`, Ridge и Huber либо квантильную регрессию. Рассчитать MAE, RMSE и R² на валидации и тесте. Проверить `log1p(PageValues)`, объяснить обратное преобразование, построить графики факта и остатков от прогноза. Интерпретировать R² относительно базовой модели.
3. **Логистическая регрессия.** Сравнить `DummyClassifier`, логистическую регрессию с балансировкой классов и без неё, а также `SGDClassifier(loss="log_loss")`. Показать матрицу ошибок, precision, recall, F1, ROC-AUC, average precision (AP) и log loss. Построить ROC, PR и кривые калибровки. Объяснить влияние дисбаланса и весов классов.
4. **Порог и полезность.** Использовать TP = +8, FP = −1, FN = −3 и TN = 0. Перебрать пороги от 0,01 до 0,99 на валидации. Сопоставить максимум полезности с порогом 0,5 и максимумом F1, затем применить выбранный порог на тесте.
5. **Градиентный спуск с нуля.** Реализовать устойчивую сигмоиду, log loss и аналитический градиент. Проверить градиент конечными разностями. Построить кривые потерь для скоростей обучения 0,001, 0,01, 0,1 и 1,0. При одинаковом числе эпох сравнить пакеты 1, 32, 256 и всю обучающую выборку. Добавить momentum с β = 0,9. Сопоставить коэффициенты и метрики со scikit-learn при одинаковой предобработке и регуляризации.
6. **Регуляризация.** Сравнить L2, L1 и Elastic Net с подходящими решателями. Перебрать `C` из 0,001, 0,01, 0,1, 1, 10 и 100. Построить норму коэффициентов и AP на валидации в зависимости от `C`. Вывести десять наибольших по модулю коэффициентов с именами закодированных признаков. Интерпретировать их как ассоциации.
7. **Задание со звёздочкой.** Сравнить случайное разбиение с отложенной выборкой по `Month` и обсудить неизвестный год. Проверить `PageValues` для раннего прогноза и решения в конце сессии. Оценить bootstrap-интервалы ROC-AUC и AP или выполнить стратифицированную кросс-валидацию.

### Сдача

Приложить исполняемый ноутбук и краткий отчёт с моментом прогноза, данными, функцией потерь, метриками, базовыми моделями, предобработкой, порогами и таблицей запусков. Добавить подписанные графики, проверку градиента, версии библиотек и 3–6 выводов с ограничениями и следующим экспериментом.

| Компонент | Баллы |
| --- | ---: |
| Постановка и данные | 15 |
| Регрессия | 15 |
| Классификация и метрики | 20 |
| Порог и полезность | 15 |
| Градиентный спуск и проверка градиента | 20 |
| Регуляризация и интерпретация | 10 |
| Воспроизводимость и выводы | 5 |

### Контрольные вопросы

1. Почему логистическая регрессия решает задачу классификации? Чем функция потерь отличается от отчётной метрики?
2. Почему MSE чувствительнее к выбросам, чем MAE? Почему параметры масштабирования оценивают после разбиения?
3. Как интерпретировать exp(wⱼ)? Почему порог может отличаться от 0,5? Что измеряют ROC-AUC, AP и log loss?
4. Как веса классов влияют на границу и вероятности? Почему большой шаг может приводить к расходимости и что проверяет метод конечных разностей?
5. Чем геометрия L1 отличается от L2? Когда `SGDClassifier` предпочтительнее `LogisticRegression`?

### Результаты в ноутбуке

Ridge показала RMSE 16,923 на тесте при 17,360 у Dummy. Логистическая регрессия с балансировкой классов получила ROC-AUC 0,760 и AP 0,354. Порог 0,26, выбранный на валидации, повысил тестовую полезность с 1 338 до 1 439.

Открыть [выполненный ноутбук](AML_NN_lab2.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
