# FAMCS Artificial Neural Networks and Applied Data Mining Lab 8

## English Version

**Topic** — Multilayer Perceptrons in PyTorch

**Data** — Telco Customer Churn for binary classification and `../datasets/players.csv` for regression.

### Assignment

1. Explain why consecutive linear layers without activation collapse to a single linear layer. Prepare train, validation, and test sets, fit preprocessing on training data, and convert the transformed features into tensor batches.
2. Fit a PyTorch MLP for churn. Vary hidden width and the epoch budget, plot learning curves, and compare AP and ROC-AUC with logistic regression.
3. Build an MLP with one or two hidden layers for player valuation. Specify the loss function and optimizer, tune the number of epochs using validation, and restore the best weights after early stopping.
4. Evaluate the regression model on test with RMSE and $R^2$ and compare it with Ridge and histogram gradient boosting. Summarize the effect of model size and training duration in 5–7 sentences.

### Results

On player valuation, the early-stopped MLP reached an RMSE of €1.08 million and $R^2$ of 0.978. Logistic regression had slightly higher AP than the MLP on churn.

Open the [notebook](ANN_ADM_lab8.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Многослойные перцептроны в PyTorch

**Данные** — Telco Customer Churn для бинарной классификации и `../datasets/players.csv` для регрессии.

### Задание

1. Показать, почему линейные слои без функции активации сводятся к одному линейному слою. Разделить данные на обучение, валидацию и тест, настроить предобработку на обучающей выборке и сформировать пакеты тензоров.
2. Обучить MLP для прогнозирования оттока. Изменять число нейронов скрытого слоя и число эпох, строить кривые обучения и сравнивать AP и ROC-AUC с логистической регрессией.
3. Собрать MLP с одним или двумя скрытыми слоями для прогноза стоимости игроков. Выбрать функцию потерь и оптимизатор, подобрать число эпох на валидации и восстановить лучшие веса после ранней остановки.
4. Рассчитать RMSE и $R^2$ на тесте и сравнить MLP с Ridge и гистограммным градиентным бустингом. В 5–7 предложениях описать влияние размера сети и числа эпох на результат.

### Результаты

При прогнозе стоимости игроков MLP с ранней остановкой показал RMSE 1,08 млн евро и $R^2$ 0,978. В задаче оттока логистическая регрессия дала немного более высокую AP, чем MLP.

Открыть [ноутбук](ANN_ADM_lab8.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
