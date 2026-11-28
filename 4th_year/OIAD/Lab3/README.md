# FAMCS Fundamentals of Data Mining Lab 3

## English Version

**Topic:** Multiple Linear Regression\
**Dataset:** `players.csv`\
**Implementation:** [OIAD_lab3.ipynb](OIAD_lab3.ipynb)

---

### Task 1 — Correlation Analysis

Predict the player rating `overall`. Drop the player identifier and rows with missing values. Compute pairwise Pearson correlations and plot a heatmap. For the strongest pair (`value_eur` and `wage_eur`), use partial correlation to control for `overall`.

### Task 2 — Train/Test Split and Standardization

Split the data 80/20. Fit the standardization parameters on the training features and apply them to both splits.

### Task 3 — Model Comparison and Coefficient Analysis

Fit ordinary least squares, Ridge, and Lasso. Select the regularization strengths by five-fold cross-validation with standardization inside the pipeline. Report coefficients, rank features by the magnitude of their standardized coefficients, and compare MSE, MAE, and $R^2$. Use Student's $t$-tests for ordinary least squares coefficients and 95% percentile intervals from 1,000 bootstrap samples to assess coefficient stability for Ridge and Lasso.

### Task 4 — Residual Analysis

Plot the residuals against predictions for the selected Ridge model and draw a normal Q–Q plot. Apply the D’Agostino–Pearson normality test to test residuals and the Breusch–Pagan test for heteroskedasticity to training residuals.

**Result:** Partial correlation between market value and wages is 0.737, down from 0.824. All three models have a test $R^2$ of approximately 0.526, and `age` has the largest absolute standardized coefficient. The Ridge residual tests reject normality and constant variance.

---

## Русская версия

**Тема:** Многомерная линейная регрессия\
**Датасет:** `players.csv`\
**Реализация:** [OIAD_lab3.ipynb](OIAD_lab3.ipynb)

---

### Задание 1 — Корреляционный анализ

Предсказать рейтинг футболиста `overall`. Исключить идентификатор игрока и строки с пропусками. Вычислить парные коэффициенты корреляции Пирсона и построить тепловую карту. Для наиболее сильно связанных признаков (`value_eur` и `wage_eur`) вычислить частную корреляцию с контролем `overall`.

### Задание 2 — Разбиение и стандартизация

Разделить данные в пропорции 80/20. Вычислить параметры стандартизации по обучающей выборке и применить их к обеим выборкам.

### Задание 3 — Сравнение моделей и анализ коэффициентов

Обучить обычную линейную регрессию, Ridge и Lasso. Подобрать параметры регуляризации пятикратной кросс-валидацией со стандартизацией внутри пайплайна. Вывести коэффициенты, определить наиболее важные для предсказания признаки по модулю стандартизированных коэффициентов и сравнить MSE, MAE и $R^2$. Для коэффициентов обычной регрессии применить $t$-критерии Стьюдента, а устойчивость коэффициентов Ridge и Lasso оценить по 95%-м процентильным интервалам на основе 1000 бутстрэп-выборок.

### Задание 4 — Анализ остатков

Для выбранной модели Ridge построить график остатков от предсказаний и Q–Q-график. Проверить нормальность тестовых остатков критерием Д’Агостино–Пирсона, а гетероскедастичность обучающих остатков — критерием Бройша–Пагана.

**Результат:** Частная корреляция стоимости и зарплаты равна 0.737 при парной корреляции 0.824. У всех трёх моделей тестовое $R^2$ составляет около 0.526, а наибольший по модулю стандартизированный коэффициент соответствует возрасту. Для остатков Ridge отвергаются гипотезы о нормальности и постоянной дисперсии.
