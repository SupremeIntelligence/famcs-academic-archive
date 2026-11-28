# FAMCS Artificial Neural Networks and Applied Data Mining Lab 1

## English Version

**Topic** — Exploratory Data Analysis and Preprocessing

**Data** — Synthetic online-store orders generated in the notebook.

### Assignment

1. Inspect the table and compute descriptive statistics. Find the mode of `Category`, the 90th percentile of `Price`, and the number and share of prices outside the 1.5 IQR bounds. Compare the coefficients of variation of `Price` and `Customer_Age`.
2. Remove exact and order-ID duplicates, handle missing values, correct types and invalid ages, and cap price outliers. Compute `Total_Amount` as price × quantity × (1 − discount / 100).
3. Convert `Is_Member` to nullable boolean, group ages into under 30, 30–50 inclusive, and above 50, and normalize payment labels. Find categories whose mean order amount exceeds the overall median.
4. Plot an eight-bin age histogram, mean quantity by loyalty status, and monthly order counts by region.
5. Compare mean and median customer age by category. For loyalty groups and regions, compare order counts, mean order amounts, and revenue. Include the median order amount for loyalty groups. Identify the leading regions by revenue and average order value.
6. Find the highest- and lowest-revenue months and the percentage change from the first month to the last. Build a 2×2 figure for revenue by category, order amounts by loyalty status, monthly revenue, and revenue by region. Write a 5–7 sentence summary with one or two recommendations.

### Results

In the synthetic example, Electronics led in total revenue and the average order value was higher for loyalty members.

Open the [notebook](ANN_ADM_lab1.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Разведочный анализ и обработка данных

**Данные** — Синтетические заказы интернет-магазина, сгенерированные в ноутбуке.

### Задание

1. Изучить таблицу и рассчитать описательные статистики. Найти моду `Category`, 90-й перцентиль `Price`, число и долю цен за границами 1,5 IQR. Сравнить коэффициенты вариации `Price` и `Customer_Age`.
2. Удалить полные дубликаты и повторы по идентификатору заказа, обработать пропуски, исправить типы и некорректный возраст, ограничить выбросы цены. Рассчитать `Total_Amount` как цену × количество × (1 − скидка / 100).
3. Привести `Is_Member` к логическому типу с поддержкой пропусков, выделить возрастные группы до 30, от 30 до 50 включительно и старше 50, унифицировать названия способов оплаты. Найти категории, где средняя сумма заказа выше общей медианы.
4. Построить гистограмму возраста с восемью интервалами, график среднего количества товаров по участию в программе лояльности и график числа заказов по месяцам для каждого региона.
5. Сравнить средний и медианный возраст по категориям. Для групп лояльности и регионов сопоставить число заказов, средний чек и выручку. Для групп лояльности также рассчитать медианный чек. Найти регионы с максимальной выручкой и средним чеком.
6. Найти месяцы с наибольшей и наименьшей выручкой и изменение выручки от первого месяца к последнему в процентах. В сетке 2×2 отобразить выручку по категориям, суммы заказов по группам лояльности, месячную выручку и выручку по регионам. Написать резюме из 5–7 предложений с одной или двумя рекомендациями.

### Результаты

На синтетических данных наибольшую выручку дала категория «Электроника». Средний чек был выше у участников программы лояльности.

Открыть [ноутбук](ANN_ADM_lab1.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
