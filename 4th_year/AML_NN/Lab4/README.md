# FAMCS Applied Machine Learning and Neural Networks Lab 4

## English Version

**Topic** — Decision trees and ensemble methods on Adult Income.

**Dataset** — Adult contains 48,842 records with 14 numerical and categorical features. Predict whether annual income exceeds $50,000. Normalize `?` to missing values and strip spaces and trailing periods from the target labels. Keep `sex` and `race` available for subgroup auditing. [UCI Adult](https://archive.ics.uci.edu/dataset/2/adult)

### Assignment

1. **Data audit and split (10 points).** Report shape, types, missing values, duplicates, and positive-class prevalence. Freeze a stratified 80/20 split with seed 42 before fitting preprocessing. Explain the limitations of a random split.
2. **Pipeline and baselines (10 points).** Impute numerics by the median and categories by the mode, then one-hot encode categories with unknown levels ignored. Compare the prior dummy classifier and logistic regression on the same five stratified folds. Report mean and standard deviation for ROC-AUC, AP, balanced accuracy, and log loss.
3. **Diagnostic tree (12 points).** Fit a tree with depth 3–5, visualize the top levels and export its rules. Report depth, nodes, leaves, and train/CV ROC-AUC. Explain at least three paths and their stability without attributing causal effects.
4. **Complexity curves (10 points).** Sweep `max_depth` from 1 to 20 and `min_samples_leaf` over {1, 5, 20, 50, 200}. Plot train and CV ROC-AUC and explain underfitting, overfitting, and the selected balance.
5. **Cost-complexity pruning (10 points).** Compute the pruning path on transformed training data or tune `ccp_alpha` within grid search. Compare the selected and unpruned tree by CV and final test metrics, depth, and number of leaves.
6. **Random Forest and OOB (12 points).** Enable bootstrap and out-of-bag predictions. Explore `n_estimators`, `max_features`, `min_samples_leaf`, and `max_samples`. Plot OOB convergence as trees are added. Compare OOB with CV, and report fit time and size or node count.
7. **Extra Trees (6 points).** Use a comparable tree count and compare quality, fit time, and variation across folds with Random Forest. Explain how extra randomization changes the model.
8. **Gradient boosting (12 points).** Fit histogram gradient boosting or an external equivalent. Explore `learning_rate × max_iter` and `max_leaf_nodes` with early stopping. Report a CV heatmap or curve, parameters, iterations used, and comparison with Random Forest.
9. **Interpretation (8 points).** Run permutation importance at least ten times on held-out data after model selection. Show the top ten features with variability and compare against impurity importance where available. Explain at least two differences and the effect of correlated and one-hot features.
10. **Threshold and subgroup audit (5 points).** Choose a threshold on validation, for example to maximize precision with recall ≥ 0.75. Report the test confusion matrix and recall and false-positive rate by `sex` and pooled `race` groups where sample sizes allow. Discuss the ethical and statistical limits.
11. **Recommendation (5 points).** Write half a page to one page for a technical lead. Name the recommended and fallback models, give four quantitative reasons, and discuss latency, complexity, three risks, and three checks after launch.

### Optional work

- Compare CatBoost with native categorical handling against CatBoost with one-hot encoding on the same folds (+5).
- Use nested cross-validation to choose a model family (+5).
- Compare probability calibration with reliability diagrams, Brier score, and log loss (+5).
- Evaluate grouped permutation importance for one-hot levels that represent the same original feature (+5).

### Report and grading

Include a data card, split and compute budget, metrics with variation, labeled graphics, and a common test table produced after model selection. Record the random seed, package versions, fit time, model recommendation, subgroup results, and monitoring plan.

| Component | Points |
| --- | ---: |
| Data and leakage prevention | 20 |
| Single tree and pruning | 22 |
| Ensembles | 30 |
| Interpretation and subgroup audit | 13 |
| Recommendation and reproducibility | 15 |

### Results in the notebook

CatBoost with native categorical features achieved test ROC-AUC 0.9316 and AP 0.8367. The notebook compares it with baselines and ensembles and audits the threshold by subgroup.

Open the [completed notebook](AML_NN_lab4.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Деревья решений и ансамблевые методы на Adult Income.

**Данные** — Adult содержит 48 842 записи с 14 числовыми и категориальными признаками. Цель — прогноз годового дохода свыше 50 000 долларов. Значения `?` преобразовать в пропуски, из меток убрать пробелы и конечную точку. Сохранить `sex` и `race` для аудита подгрупп. [Adult в UCI](https://archive.ics.uci.edu/dataset/2/adult)

### Задание

1. **Паспорт данных и разбиение (10 баллов).** Проверить размер, типы, пропуски, дубликаты и долю положительного класса. До обучения предобработки зафиксировать стратифицированное разбиение 80/20 с seed 42. Объяснить ограничения случайного разбиения.
2. **Пайплайн и базовые модели (10 баллов).** Заполнить числовые пропуски медианой, категориальные — модой. Выполнить one-hot кодирование с поддержкой неизвестных категорий. Сравнить DummyClassifier с априорными вероятностями и логистическую регрессию на одинаковых пяти стратифицированных блоках. Привести среднее и стандартное отклонение ROC-AUC, AP, balanced accuracy и log loss.
3. **Диагностическое дерево (12 баллов).** Обучить дерево глубины 3–5, визуализировать верхние уровни и экспортировать правила. Указать глубину, число узлов и листьев, ROC-AUC на обучении и кросс-валидации. Интерпретировать не менее трёх путей к листьям и их устойчивость без причинных утверждений.
4. **Кривые сложности (10 баллов).** Перебрать `max_depth` от 1 до 20 и `min_samples_leaf` из {1, 5, 20, 50, 200}. Построить ROC-AUC на обучении и кросс-валидации, объяснить недообучение и переобучение, обосновать выбранную конфигурацию.
5. **Обрезка дерева (10 баллов).** Получить траекторию обрезки на преобразованном обучении или подобрать `ccp_alpha` поиском по сетке. Сравнить выбранное дерево с необрезанным по глубине, числу листьев, метрикам кросс-валидации и финального теста.
6. **Random Forest и OOB (12 баллов).** Включить bootstrap и out-of-bag оценку. Исследовать `n_estimators`, `max_features`, `min_samples_leaf` и `max_samples`. Показать стабилизацию OOB с ростом числа деревьев, сравнить OOB с кросс-валидацией, записать время обучения и размер модели или число узлов.
7. **Extra Trees (6 баллов).** При сопоставимом числе деревьев сравнить качество, время и разброс по блокам со случайным лесом. Объяснить влияние дополнительной случайности.
8. **Градиентный бустинг (12 баллов).** Обучить гистограммный бустинг или внешнюю реализацию. Исследовать `learning_rate × max_iter` и `max_leaf_nodes` с ранней остановкой. Привести карту или кривую кросс-валидации, параметры, число итераций и сравнение со случайным лесом.
9. **Интерпретация (8 баллов).** После выбора модели рассчитать перестановочную важность на отложенных данных не менее чем с десятью повторами. Показать десять ведущих признаков с разбросом. Сопоставить их с важностью по снижению неоднородности, если она доступна. Объяснить не менее двух расхождений и влияние корреляций и one-hot кодирования.
10. **Порог и аудит подгрупп (5 баллов).** Выбрать порог по валидации, например для максимальной precision при recall ≥ 0,75. На тесте вывести общую матрицу ошибок, recall и долю ложных срабатываний по `sex` и укрупнённым группам `race`, если объём данных позволяет. Обсудить этические и статистические ограничения.
11. **Рекомендация (5 баллов).** Подготовить 0,5–1 страницу для технического руководителя. Указать основную и резервную модели, четыре числовых аргумента, задержку, сложность, не менее трёх рисков и трёх проверок после запуска.

### Дополнительные задачи

- Сравнить CatBoost с нативной обработкой категорий и CatBoost с one-hot кодированием на одинаковых блоках (+5).
- Провести вложенную кросс-валидацию для выбора семейства моделей (+5).
- Проверить калибровку по диаграмме надёжности, Brier score и log loss (+5).
- Проверить групповую перестановочную важность, объединяя one-hot уровни исходного признака (+5).

### Отчёт и оценивание

Включить паспорт данных, разбиение, вычислительный бюджет, метрики с разбросом, подписанные графики и общую таблицу на тесте после выбора моделей. Указать seed, версии библиотек, время обучения, рекомендацию, результаты аудита подгрупп и мониторинг.

| Компонент | Баллы |
| --- | ---: |
| Данные и предотвращение утечки | 20 |
| Одиночное дерево и обрезка | 22 |
| Ансамбли | 30 |
| Интерпретация и аудит подгрупп | 13 |
| Рекомендация и воспроизводимость | 15 |

### Результаты в ноутбуке

CatBoost с нативной обработкой категорий показал ROC-AUC 0,9316 и AP 0,8367 на тесте. В ноутбуке он сопоставлен с базовыми моделями и ансамблями, а порог проверен по подгруппам.

Открыть [выполненный ноутбук](AML_NN_lab4.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
