# FAMCS Applied Machine Learning and Neural Networks Lab 3

## English Version

**Topic** — k-nearest neighbors and naive Bayes for SMS spam filtering.

**Dataset** — SMS Spam Collection contains 5,574 English-language messages labeled `ham` or `spam`. Spam is the positive class. A false positive blocks a legitimate message, while a false negative lets spam through. [UCI dataset](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

### Assignment

1. **Data audit and EDA.** Verify the schema, labels, missing and empty texts, duplicates, and conflicts in labels. Count each class, compare message length in characters and words, and inspect 5–10 examples per class with personal details masked. Explain the limitations of majority-class accuracy and identify candidate structural signals.
2. **Split and features.** Use a stratified 80/20 split with seed 42. Compare spam prevalence across sets. Use the same shuffled, stratified five folds on training data throughout. Implement a scikit-learn transformer with at least six structural features. Candidates include character and word counts, digit share, uppercase share among letters, punctuation share, exclamation count, URLs, and currency indicators. Fit the scaler and the text vocabulary within their respective pipelines.
3. **kNN.** Search neighbors {3, 5, 7, 11, 15, 21}, weights {uniform, distance}, and Minkowski p {1, 2} by cross-validated F1. Report best parameters and score. Plot CV F1 by k, metric, and weighting, inspect train–validation gaps, and compare with unscaled features. Report neighbors, distances, and labels for three messages.
4. **Naive Bayes.** Train MultinomialNB and another variant, such as ComplementNB or BernoulliNB, on the same split and folds. Use count or TF–IDF vectors. Search α in {0.01, 0.1, 0.3, 1.0, 3.0} and compare unigrams with bigrams. Explain smoothing using $P(w_j\mid c) = (N_{cj} + \alpha) / (N_c + \alpha V)$ and why MultinomialNB expects nonnegative features.
5. **Model comparison.** Report CV F1, test accuracy, precision, recall, F1, and AP in one table. Include confusion matrices and FP/FN counts. Compare fit and prediction times for the extended work. Choose a model using the consequences of missed spam and blocked legitimate messages.
6. **Threshold.** Estimate out-of-fold training probabilities. Sweep 0.05–0.95 and minimize 10·FP + FN. Compare the chosen threshold with 0.5 and apply the fixed rule once on test. Explain the resulting trade-off.
7. **Interpretation and errors.** Inspect neighbors for representative TP, TN, FP, and FN cases. Rank token evidence by log P(token ∣ spam) − log P(token ∣ ham) and report at least 15 leading tokens for each class. Discuss token dependence and spurious correlations. Analyze at least five errors, including two FP and two FN when available. Use near-threshold cases when one error type is absent. Record the masked excerpt, score, probable cause, and a proposed improvement.

### Individual variants

When assigned, use the last digit of the student number. Keep the common split with seed 42.

| Last digit | Additional experiment |
| --- | --- |
| 0–1 | Character n-grams instead of word n-grams |
| 2–3 | Separate analysis of messages of at most 50 characters |
| 4–5 | BernoulliNB and binary features |
| 6–7 | Compare L1 and L2 and measure sensitivity to one noise feature |
| 8 | Calibrate the best model |
| 9 | Mask frequent spam tokens in a test copy as a stress test after the main evaluation |

### Submission and grading

Submit a fully executed notebook with environment versions, EDA, a split rationale, tuning, a common test table, and error analysis. End with five to eight sentences giving the model, threshold, target metric, actual FP/FN, limitations, and drift monitoring. The original submission filename is `Group_Surname_Lab03.ipynb`.

| Component | Points |
| --- | ---: |
| Formulation and EDA | 10 |
| Structural kNN features | 15 |
| kNN tuning | 15 |
| Naive Bayes | 20 |
| Evaluation | 15 |
| Interpretation and error analysis | 10 |
| Engineering recommendation | 10 |
| Notebook quality | 5 |

The grading bands are 90–100 excellent, 75–89 good, 60–74 satisfactory, and below 60 requires revision. The assignment assigns up to 20 penalty points for test leakage, 15 for a nonreproducible notebook, 10 for reporting accuracy alone, and 25 for omitting a model family. Copied results without an explanation may invalidate the submission.

### Review questions

- Why is kNN called lazy learning, what does it store after fitting, and how do scaling, L1 vs. L2, k, and dimensionality affect the neighbors?
- How does Bayes' theorem give the classification rule, what does conditional independence mean, and why use logarithms? What happens for unseen tokens, how does α change the estimate, and when are BernoulliNB and ComplementNB useful?
- Why can accuracy mislead here? How does threshold selection differ from model selection, and why use training folds for both? What does an FP mean in this application?
- How do neighbors and tokens explain the two types of models? What drift might occur in an SMS stream?

### Results in the notebook

MultinomialNB with α = 0.1 was selected by cross-validated F1. The OOF threshold of 0.95 gave test F1 0.9317, two false positives, and fifteen false negatives. Under the assignment cost, this yielded 35 compared with 100 at threshold 0.5.

Open the [completed notebook](AML_NN_lab3.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Метод ближайших соседей и наивный байесовский классификатор для фильтрации SMS-спама.

**Данные** — SMS Spam Collection содержит 5 574 англоязычных сообщения с метками `ham` и `spam`. Положительный класс — спам. Ошибка FP блокирует полезное сообщение, FN пропускает спам. [Датасет UCI](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

### Задание

1. **Аудит и EDA.** Проверить схему, метки, пропуски, пустые тексты, дубликаты и противоречивые метки. Посчитать объекты каждого класса, сравнить длину в символах и словах и просмотреть по 5–10 примеров каждого класса со скрытыми персональными данными. Объяснить ограничения accuracy класса большинства и предложить структурные признаки.
2. **Разбиение и признаки.** Использовать стратифицированное разбиение 80/20 с seed 42, сравнить доли спама и использовать одинаковые пять перемешанных стратифицированных блоков на обучении. Реализовать трансформер scikit-learn минимум с шестью структурными признаками. Кандидаты — длина в символах и словах, доли цифр, прописных среди букв и пунктуации, число восклицательных знаков, наличие ссылки и признака валюты. Обучать scaler и словарь внутри соответствующих пайплайнов.
3. **kNN.** Подобрать число соседей {3, 5, 7, 11, 15, 21}, веса {uniform, distance} и p метрики Минковского {1, 2} по F1 кросс-валидации. Вывести лучшие параметры и F1. Построить график по k, метрикам и весам, сопоставить обучение с валидацией и проверить результат без масштабирования. Для трёх сообщений показать соседей, расстояния и метки.
4. **Наивный Байес.** Обучить MultinomialNB и второй вариант, например ComplementNB или BernoulliNB, на одинаковом разбиении и блоках. Использовать частоты или TF–IDF. Перебрать α из {0,01, 0,1, 0,3, 1,0, 3,0}, сравнить униграммы и биграммы. Объяснить сглаживание по формуле $P(w_j\mid c) = (N_{cj} + \alpha) / (N_c + \alpha V)$ и требование неотрицательности признаков MultinomialNB.
5. **Сравнение.** Собрать общую таблицу CV F1 и тестовых accuracy, precision, recall, F1 и AP. Показать матрицы ошибок, FP и FN. Для повышенного уровня сопоставить время обучения и прогноза. Выбрать модель с учётом последствий пропущенного спама и блокировки полезных сообщений.
6. **Порог.** Получить OOF-вероятности на обучении. Перебрать пороги от 0,05 до 0,95 и минимизировать 10·FP + FN. Сравнить выбранный порог с 0,5 и один раз применить фиксированное правило к тесту. Объяснить компромисс между ошибками.
7. **Объяснение и ошибки.** Рассмотреть соседей для примеров TP, TN, FP и FN. Ранжировать токены по log P(токен ∣ spam) − log P(токен ∣ ham) и привести не менее 15 характерных токенов для каждого класса. Обсудить зависимость токенов и ложные корреляции. Разобрать не менее пяти ошибок, включая два FP и два FN, если они есть. При отсутствии одного типа использовать объекты около порога. Для каждого случая указать обезличенный фрагмент, скор, возможную причину и улучшение.

### Индивидуальные варианты

Если назначен вариант, использовать последнюю цифру номера студента. Общее разбиение с seed 42 сохраняется.

| Последняя цифра | Дополнительное исследование |
| --- | --- |
| 0–1 | Символьные n-граммы вместо словесных |
| 2–3 | Отдельный анализ сообщений длиной до 50 символов |
| 4–5 | BernoulliNB и бинаризация признаков |
| 6–7 | Сравнение L1 и L2 и чувствительность к одному шумовому признаку |
| 8 | Калибровка лучшей модели |
| 9 | Скрытие частых спам-токенов в копии теста как стресс-тест после основной оценки |

### Сдача и оценивание

Сдать выполненный ноутбук с версиями библиотек, EDA, обоснованием разбиения, настройкой моделей, общей тестовой таблицей и анализом ошибок. В 5–8 предложениях указать модель, порог, целевую метрику, фактические FP/FN, ограничения и мониторинг дрейфа. Имя файла для сдачи по исходному условию — `Group_Surname_Lab03.ipynb`.

| Компонент | Баллы |
| --- | ---: |
| Постановка и EDA | 10 |
| Структурные признаки kNN | 15 |
| Настройка kNN | 15 |
| Наивный Байес | 20 |
| Оценка | 15 |
| Интерпретация и ошибки | 10 |
| Инженерная рекомендация | 10 |
| Качество ноутбука | 5 |

Шкала оценивания: 90–100 — отлично, 75–89 — хорошо, 60–74 — удовлетворительно, меньше 60 — доработка. По условию снимается до 20 баллов за утечку теста, 15 за невоспроизводимость, 10 за отчёт только по accuracy и 25 за отсутствие одного семейства моделей. Необъяснённые скопированные результаты могут привести к незачёту.

### Контрольные вопросы

- Почему kNN называют ленивым, что хранится после обучения и как масштаб, L1 и L2, число соседей и размерность влияют на поиск?
- Как из теоремы Байеса получить правило классификации, что такое условная независимость и зачем нужны логарифмы? Как α влияет на вероятность невстреченного токена и когда полезны BernoulliNB и ComplementNB?
- Почему accuracy вводит в заблуждение? Чем выбор порога отличается от выбора модели и зачем в обоих случаях использовать обучающие блоки? Что означает FP для SMS-фильтра?
- Как объяснить прогноз через соседей или токены? Какой дрейф возможен в потоке SMS?

### Результаты в ноутбуке

По F1 кросс-валидации выбран MultinomialNB с α = 0,1. При OOF-пороге 0,95 на тесте получены F1 0,9317, два FP и пятнадцать FN. Стоимость по условию составила 35 против 100 при пороге 0,5.

Открыть [выполненный ноутбук](AML_NN_lab3.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
