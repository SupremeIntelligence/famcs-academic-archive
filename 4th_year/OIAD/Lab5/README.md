# FAMCS Fundamentals of Data Mining Lab 5

## English Version

**Topic:** Text Processing\
**Datasets:** `sms_spam.csv`, `crime_and_punishment.txt`\
**Implementation:** [OIAD_lab5.ipynb](OIAD_lab5.ipynb)

---

### Task 1 — Tokenization and TF-IDF

Tokenize SMS messages and convert them to TF-IDF vectors. Use a stratified 80/20 train/test split and fit the vectorizer on the training messages.

### Task 2 — SMS Spam Classification

Choose two algorithms from XGBoost, LightGBM, and CatBoost. The notebook compares XGBoost and LightGBM. Tune their hyperparameters by five-fold cross-validation using F1, with TF-IDF fitted inside each pipeline. Compute accuracy, precision, recall, and F1 on the test set and plot confusion matrices and ROC curves.

**Result:** LightGBM has the higher test F1 (0.9281 versus 0.9137), and XGBoost has a slightly higher ROC-AUC (0.9878 versus 0.9870).

### Task 3 — N-Gram Language Models

Use the Russian text of *Crime and Punishment* to build bigram, trigram, and four-gram language models. Estimate next-word probabilities from observed transition counts and generate a 100-word sample with each model.

**Result:** Longer contexts improve local coherence in the generated examples and increase the tendency to reproduce passages from the corpus.

---

## Русская версия

**Тема:** Обработка текста\
**Датасеты:** `sms_spam.csv`, `crime_and_punishment.txt`\
**Реализация:** [OIAD_lab5.ipynb](OIAD_lab5.ipynb)

---

### Задание 1 — Токенизация и TF-IDF

Разбить SMS-сообщения на токены и представить их TF-IDF-векторами. Выполнить стратифицированное разбиение 80/20 и обучить векторизатор на сообщениях из обучающей выборки.

### Задание 2 — Классификация SMS-спама

Выбрать два алгоритма из XGBoost, LightGBM и CatBoost. В ноутбуке сравниваются XGBoost и LightGBM. Подобрать гиперпараметры пятикратной кросс-валидацией по F1 с обучением TF-IDF внутри каждого пайплайна. На тестовой выборке вычислить accuracy, precision, recall и F1, построить матрицы ошибок и ROC-кривые.

**Результат:** LightGBM даёт более высокую тестовую F1 (0.9281 против 0.9137), а XGBoost — немного более высокий ROC-AUC (0.9878 против 0.9870).

### Задание 3 — N-граммные языковые модели

На русском тексте романа «Преступление и наказание» построить биграммную, триграммную и четырёхграммную модели. Оценить вероятности следующего слова по частотам переходов и сгенерировать каждой моделью текст из 100 слов.

**Результат:** С увеличением длины контекста сгенерированные примеры становятся локально связнее и чаще воспроизводят фрагменты исходного текста.
