# FAMCS Applied Machine Learning and Neural Networks Lab 5

## English Version

**Topic** — Support vector machines, feature selection, and dimensionality reduction.

**Dataset** — Wisconsin Diagnostic Breast Cancer from `load_breast_cancer` contains 569 records and 30 numeric predictors. Treat malignant as the positive class (212 records, against 357 benign). The task is an exercise in model evaluation. [UCI dataset](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic)

### Experimental protocol

Use seed 42, a stratified 75/25 train/test split, and shuffled stratified five-fold CV on training data. Fit scaling, feature selection, and extraction inside the pipeline. Tune primarily by ROC-AUC and report AP, malignant-class recall and precision, and the confusion matrix. Lock the pipeline and threshold before the final test.

### Assignment

1. **Data audit.** Inspect shape, types, targets, class proportions, duplicates, and feature ranges. Deliver descriptive statistics, a class-balance plot, fixed split indices, and an 8–10 item data card including risks.
2. **Baselines.** Compare the prior dummy classifier and standardized logistic regression by mean and standard deviation across folds. Explain the limits of baseline accuracy.
3. **Scaling.** Compare RBF SVC with no scaler, StandardScaler, RobustScaler, and MinMaxScaler at the same `C` and `gamma="scale"`. Record CV quality and fit time, and explain the effect of units.
4. **Linear SVM.** Sweep `C` from 10⁻⁴ to 10³. Plot train/CV performance, the number of nonzero L1 coefficients, and the L2 coefficient norm. Report the best `C` and ten largest standardised coefficients by magnitude and discuss correlated predictors.
5. **RBF grid.** Search `C` from 10⁻³ to 10³ and `gamma` from 10⁻⁴ to 10¹. Plot heatmaps of CV ROC-AUC and the training–validation gap. Report a stable parameter region, the best pair, and the number of support vectors.
6. **Kernels.** Compare linear, polynomial degrees 2–4, and RBF with separate grids and the same folds. Report ROC-AUC, malignant recall, fit time, and support-vector count.
7. **Filter selection.** Compare ANOVA F and mutual information with `SelectKBest`. Tune k ∈ {5, 10, 15, 20, 25, all} jointly with SVM. Plot the CV score by k and list selected features.
8. **Wrapper and embedded selection.** Compare RFECV with a linear estimator and `SelectFromModel(LinearSVC(penalty="l1", dual=False))`. Report feature counts, stability across folds, time, and score.
9. **PCA and feature engineering.** Compare raw features, PCA retaining 90%, 95%, or 99% of variance, and two meaningful ratio or log features. Compare dimensionality, quality, time, and interpretability.
10. **Error cost and threshold.** Choose a threshold on out-of-fold decision scores that maximizes precision at malignant recall ≥ 0.95. Compare it with decision score 0. Report the test confusion matrix and ROC and PR curves after fixing the threshold.
11. **Noise robustness and memo.** Add 20 random noise features after the split and repeat feature selection inside cross-validation. Report changes in performance and selected features, and write a one-page recommendation with restrictions and monitoring.

### Submission

Provide a 5–8 page report excluding appendices, with code in the notebook. Include a common CV table, at least three diagnostic visualizations, leakage controls, and the final pipeline, parameters, threshold, and limitations.

| Component | Points |
| --- | ---: |
| Protocol and reproducibility | 15 |
| Pipeline and preprocessing | 15 |
| SVM tuning and kernels | 20 |
| Feature processing and selection | 20 |
| Metrics and threshold | 15 |
| Visualizations | 5 |
| Conclusions and limitations | 10 |

### Results in the notebook

The selected RBF SVM used StandardScaler and ANOVA selection of 25 features. Test ROC-AUC was 0.99686. Malignant recall on test was 0.92453 at the threshold selected for 0.95 recall on training OOF predictions.

Open the [completed notebook](AML_NN_lab5.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Метод опорных векторов, отбор признаков и снижение размерности.

**Данные** — Wisconsin Diagnostic Breast Cancer из `load_breast_cancer` содержит 569 наблюдений и 30 числовых признаков. Положительный класс — malignant (212 наблюдений, benign — 357). Набор используется для учебной оценки моделей. [Датасет UCI](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic)

### Протокол эксперимента

Использовать seed 42, стратифицированное разбиение 75/25 и пять перемешанных стратифицированных блоков на обучении. Выполнять масштабирование, отбор и извлечение признаков внутри пайплайна. Подбирать параметры по ROC-AUC, дополнительно показывать AP, recall и precision класса malignant и матрицу ошибок. До финального теста зафиксировать пайплайн и порог.

### Задание

1. **Аудит.** Проверить размер, типы, цель, доли классов, дубликаты и диапазоны признаков. Привести описательные статистики, график баланса, индексы разбиения и паспорт данных из 8–10 пунктов с рисками.
2. **Базовые модели.** Сравнить DummyClassifier с априорными вероятностями и стандартизованную логистическую регрессию по среднему и стандартному отклонению по блокам. Объяснить ограничения accuracy.
3. **Масштабирование.** Сравнить RBF SVC без масштабирования, со StandardScaler, RobustScaler и MinMaxScaler при одинаковых `C` и `gamma="scale"`. Указать качество по кросс-валидации, время обучения и влияние единиц измерения.
4. **Линейный SVM.** Перебрать `C` от 10⁻⁴ до 10³. Построить зависимости качества на обучении и кросс-валидации, числа ненулевых L1-коэффициентов и нормы L2-коэффициентов. Привести лучший `C`, десять наибольших по модулю стандартизованных коэффициентов и комментарий о корреляции.
5. **Сетка RBF.** Перебрать `C` от 10⁻³ до 10³ и `gamma` от 10⁻⁴ до 10¹. Построить тепловые карты ROC-AUC кросс-валидации и разрыва между обучением и валидацией. Найти устойчивую область, лучшую пару и число опорных векторов.
6. **Ядра.** Сравнить линейное, полиномиальные степени 2–4 и RBF с отдельными сетками на одинаковых блоках. Привести ROC-AUC, recall класса malignant, время обучения и число опорных векторов.
7. **Фильтрация признаков.** Сравнить ANOVA F и взаимную информацию через `SelectKBest`. Подобрать k ∈ {5, 10, 15, 20, 25, all} совместно с SVM. Построить кривую качества по k и перечислить выбранные признаки.
8. **Рекурсивный и встроенный отбор.** Сравнить RFECV с линейной моделью и `SelectFromModel(LinearSVC(penalty="l1", dual=False))`. Привести число признаков, устойчивость по блокам, время и метрику.
9. **PCA и инженерия признаков.** Сравнить исходные признаки, PCA с сохранением 90%, 95% и 99% дисперсии и два осмысленных отношения или логарифмических признака. Указать размерность, качество, время и интерпретируемость.
10. **Цена ошибок и порог.** По OOF-скорам выбрать порог, дающий максимальную precision при recall класса malignant ≥ 0,95. Сравнить с порогом 0, построить матрицу ошибок и ROC- и PR-кривые после фиксации решения.
11. **Устойчивость и итоговая рекомендация.** После разбиения добавить 20 случайных шумовых признаков, повторить отбор внутри кросс-валидации и сопоставить метрики и выбранные признаки. Подготовить одностраничную рекомендацию с ограничениями и мониторингом.

### Сдача

Подготовить отчёт на 5–8 страниц без приложений и оставить код в ноутбуке. Включить общую таблицу кросс-валидации, не менее трёх диагностических визуализаций, описание защиты от утечки и итоговый пайплайн с параметрами, порогом и ограничениями.

| Компонент | Баллы |
| --- | ---: |
| Протокол и воспроизводимость | 15 |
| Пайплайн и предобработка | 15 |
| Настройка SVM и ядра | 20 |
| Работа с признаками | 20 |
| Метрики и порог | 15 |
| Визуализации | 5 |
| Выводы и ограничения | 10 |

### Результаты в ноутбуке

Выбранный RBF SVM использует StandardScaler и ANOVA-отбор 25 признаков. ROC-AUC на тесте составила 0,99686. При пороге, выбранном под recall 0,95 на OOF-прогнозах обучения, recall класса malignant на тесте составила 0,92453.

Открыть [выполненный ноутбук](AML_NN_lab5.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
