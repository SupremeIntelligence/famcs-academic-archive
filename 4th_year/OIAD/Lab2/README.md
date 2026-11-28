# FAMCS Fundamentals of Data Mining Lab 2

## English Version

**Topic:** Simple Linear Regression\
**Dataset:** `auto-mpg.csv`\
**Implementation:** [OIAD_lab2.ipynb](OIAD_lab2.ipynb)

---

### Task — Compare Five Regression Models

Use engine power (`horsepower`) as the predictor $x$ and fuel economy (`mpg`) as the response $y$. On a common 80/20 train/test split, fit the following models:

1. $y = wx$
2. $y = wx + b$
3. $y = wx^2$
4. $y = w/x$
5. $y = w\log(x)$

Compute MSE, MAE, and $R^2$ on both splits. For each model, plot the fitted relationship against the test observations and plot residuals against predicted values. Compare the models by their test metrics and residual patterns.

**Result:** The model $y = wx + b$ has the lowest test MSE (26.308) and highest test $R^2$ (0.493). The reciprocal model $y = w/x$ has the lowest test MAE (3.634).

---

## Русская версия

**Тема:** Линейная регрессия с одним признаком\
**Датасет:** `auto-mpg.csv`\
**Реализация:** [OIAD_lab2.ipynb](OIAD_lab2.ipynb)

---

### Задание — Сравнение пяти моделей регрессии

Взять мощность двигателя (`horsepower`) в качестве признака $x$ и топливную экономичность в милях на галлон (`mpg`) в качестве целевой переменной $y$. На общем разбиении 80/20 обучить следующие модели:

1. $y = wx$
2. $y = wx + b$
3. $y = wx^2$
4. $y = w/x$
5. $y = w\log(x)$

Вычислить MSE, MAE и $R^2$ на обучающей и тестовой выборках. Для каждой модели построить график предсказаний и фактических значений на тестовой выборке, а также график остатков от предсказанных значений. Сравнить модели по тестовым метрикам и характеру остатков.

**Результат:** Модель $y = wx + b$ даёт наименьшую тестовую MSE (26.308) и наибольшее тестовое $R^2$ (0.493). Наименьшую тестовую MAE (3.634) даёт модель $y = w/x$.
