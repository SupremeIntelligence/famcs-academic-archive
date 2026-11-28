# FAMCS Fundamentals of Data Mining Lab 4

## English Version

**Topic:** Binary Classification with Multiple Features\
**Dataset:** `student.csv`\
**Implementation:** [OIAD_lab4.ipynb](OIAD_lab4.ipynb)

---

### Task 1 — Prepare the Features

Predict the binary target `G3`. Use a stratified 80/20 train/test split. Standardize numerical features and one-hot encode categorical features inside a preprocessing pipeline.

### Task 2 — Train and Tune the Models

Train a support vector machine (SVM), logistic regression, $k$-nearest neighbors (KNN), and a decision tree. Select hyperparameters by five-fold cross-validation using F1.

### Task 3 — Compare Test Performance

Compute accuracy, precision, recall, and F1 for each classifier. Plot confusion matrices and ROC curves and report ROC-AUC.

### Task 4 — Tune the Classification Threshold

For logistic regression, evaluate thresholds from 0.01 to 0.99 using out-of-fold probabilities from the training data. Plot the metrics against the threshold and compare the F1-selected threshold with 0.5 on the test set.

**Result:** SVM has the highest test F1 (0.7000) and ROC-AUC (0.7091), and logistic regression has the highest accuracy (0.6203). Lowering the logistic regression threshold from 0.5 to 0.16 improves F1 from 0.6739 to 0.6957 and recall from 0.7381 to 0.9524, with lower precision and accuracy.

---

## Русская версия

**Тема:** Многомерная бинарная классификация\
**Датасет:** `student.csv`\
**Реализация:** [OIAD_lab4.ipynb](OIAD_lab4.ipynb)

---

### Задание 1 — Подготовка признаков

Предсказать бинарную целевую переменную `G3`. Выполнить стратифицированное разбиение 80/20. Стандартизовать числовые признаки и применить one-hot-кодирование категориальных признаков внутри пайплайна.

### Задание 2 — Обучение и подбор гиперпараметров

Обучить SVM, логистическую регрессию, метод $k$ ближайших соседей (KNN) и дерево решений. Подобрать гиперпараметры пятикратной кросс-валидацией по метрике F1.

### Задание 3 — Сравнение моделей на тестовой выборке

Вычислить accuracy, precision, recall и F1 для каждой модели. Построить матрицы ошибок и ROC-кривые, вычислить ROC-AUC.

### Задание 4 — Подбор порога классификации

Для логистической регрессии перебрать пороги от 0.01 до 0.99 по вероятностям, полученным на валидационных фолдах обучающей выборки. Построить зависимости метрик от порога и сравнить выбранный по F1 порог с 0.5 на тестовой выборке.

**Результат:** SVM показывает наибольшие тестовые F1 (0.7000) и ROC-AUC (0.7091), а логистическая регрессия — наибольшую accuracy (0.6203). Снижение порога логистической регрессии с 0.5 до 0.16 повышает F1 с 0.6739 до 0.6957 и recall с 0.7381 до 0.9524. При этом precision и accuracy снижаются.
