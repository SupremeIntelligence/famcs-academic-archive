# FAMCS Fundamentals of Data Mining Lab 1

## English Version

**Topic:** Descriptive Statistics\
**Dataset:** `players.csv`\
**Implementation:** [OIAD_lab1.ipynb](OIAD_lab1.ipynb)

---

### Task 1 — Descriptive Statistics

Compute the mean, median, standard deviation, skewness, excess kurtosis, interquartile range ($IQR = Q_3 - Q_1$), and the 5th and 95th percentiles for each feature. Exclude the player identifier `sofifa_id` and interpret the results for rating, market value, wages, age, height, and weight.

### Task 2 — Distribution Plots

Plot a histogram with a kernel density estimate and a box plot for each feature. Compare distribution shape, spread, and potential outliers.

### Task 3 — Normality Testing

Select a feature that appears approximately normal. Apply at least two normality tests at $\alpha = 0.05$ and plot a normal Q–Q plot. The notebook tests `overall` using the D’Agostino–Pearson and Anderson–Darling tests.

**Result:** Market value and wages show the strongest right skew. The `overall` rating is nearly symmetric, and both tests reject normality at the 5% level.

---

## Русская версия

**Тема:** Описательные статистики\
**Датасет:** `players.csv`\
**Реализация:** [OIAD_lab1.ipynb](OIAD_lab1.ipynb)

---

### Задание 1 — Описательные статистики

Вычислить для каждого признака среднее, медиану, стандартное отклонение, асимметрию, эксцесс, межквартильный размах ($IQR = Q_3 - Q_1$), 5-й и 95-й процентили. Исключить идентификатор `sofifa_id` и интерпретировать статистики рейтинга, стоимости, зарплаты, возраста, роста и веса футболистов.

### Задание 2 — Визуализация распределений

Для каждого признака построить гистограмму с ядерной оценкой плотности и диаграмму «ящик с усами». Сравнить форму распределений, разброс и возможные выбросы.

### Задание 3 — Проверка нормальности

Выбрать признак, визуально близкий к нормальному распределению. Применить не менее двух критериев при $\alpha = 0.05$ и построить Q–Q-график. В ноутбуке для `overall` применены критерии Д’Агостино–Пирсона и Андерсона–Дарлинга.

**Результат:** Самая сильная правосторонняя асимметрия наблюдается у рыночной стоимости и зарплаты. Распределение рейтинга `overall` близко к симметричному, а оба критерия отвергают гипотезу о нормальности на уровне 5%.
