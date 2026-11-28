# FAMCS Artificial Neural Networks and Applied Data Mining Lab 2

## English Version

**Topic** — Linear Regression and Model Evaluation

**Data** — `../datasets/players.csv`. The target is player market value in euros (`value_eur`).

### Assignment

1. Choose a tabular dataset of roughly 1,000 or more rows with a numerical target. State the source, units, and practical purpose of the prediction.
2. Check missing values and duplicates, inspect the target distribution, and remove identifiers. Convert any nonnumeric predictors before fitting.
3. Split the data into training and test sets, fit the scaler on the training set, and train ordinary least squares. Report MAE, MSE, RMSE, MAPE and $R^2$.
4. Plot observed vs. predicted values, inspect the five largest absolute errors, and interpret the three largest absolute coefficients. Plot a histogram of residuals and residuals against fitted values.
5. Plot a correlation heatmap for training features and flag pairs with absolute correlation above 0.8. Compare the full model with a reduced feature set and a set of three to five features selected using domain knowledge. Summarize the results and proposed improvements in 5–7 sentences.

### Results

The full model reached MAE of €1.83 million, RMSE of €4.49 million, and $R^2$ of 0.678. The model using rating, wages, and age achieved similar scores.

Open the [notebook](ANN_ADM_lab2.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Линейная регрессия и оценка качества

**Данные** — `../datasets/players.csv`. Целевая переменная — рыночная стоимость игрока в евро (`value_eur`).

### Задание

1. Выбрать табличный набор примерно от 1000 строк с числовой целевой переменной. Указать источник, единицы измерения и прикладную цель прогноза.
2. Проверить пропуски и дубликаты, изучить распределение целевой переменной, удалить идентификаторы и преобразовать нечисловые признаки.
3. Разделить данные на обучение и тест, настроить стандартизацию по обучающей выборке и обучить модель методом наименьших квадратов. Рассчитать MAE, MSE, RMSE, MAPE и $R^2$.
4. Сопоставить фактические и предсказанные значения на графике, разобрать пять наибольших абсолютных ошибок и три коэффициента с наибольшим модулем. Построить гистограмму остатков и график остатков от прогноза.
5. Построить тепловую карту корреляций обучающих признаков и отметить пары с корреляцией выше 0,8 по модулю. Сравнить полную модель с сокращённой и с моделью на 3–5 признаках, выбранных по смыслу задачи. Подвести итоги и предложить улучшения в 5–7 предложениях.

### Результаты

Для полной модели MAE составила 1,83 млн евро, RMSE — 4,49 млн евро, а $R^2$ — 0,678. Модель на рейтинге, зарплате и возрасте дала близкие результаты.

Открыть [ноутбук](ANN_ADM_lab2.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
