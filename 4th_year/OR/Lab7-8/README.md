# FAMCS Operations Research Lab 7-8

## English Version

**Topic** — Zero-sum games and decisions under uncertainty, variant 14.

### Assignment

1. For the $2\times2$ payoff matrix below, find the lower and upper values in pure strategies and a mixed equilibrium. The row player maximizes the payoff and the column player minimizes it.

   $$
   A=\begin{pmatrix}-2&3\\6&-2\end{pmatrix}.
   $$

2. Solve the following $2\times4$ and $3\times2$ games using the graphical envelope method. Report the optimal strategies and the value of each game.

   $$
   A_1=\begin{pmatrix}0&-3&-2&3\\-1&4&5&-2\end{pmatrix},
   \qquad
   A_2=\begin{pmatrix}1&5\\0&6\\4&-1\end{pmatrix}.
   $$

3. Divide a field among five crops to maximize guaranteed profit per hectare across five weather scenarios. Let $x_i$ be the fraction allocated to crop $i$ and $a_{ij}$ its profit in scenario $j$. Maximize $v$ subject to $x_i\ge0$, $\sum_i x_i=1$, and $\sum_i a_{ij}x_i\ge v$ for every scenario. The [payoff matrix](7_Evdokimov_7-8_14.dat) is included.
4. Choose an initial stock $a$ when stock and demand $S$ are integer values from 5 to 8. Each unit sells for 340 rubles. Surplus costs 40 per unit and emergency replenishment costs 50 per unit, so all demand can be met. Build the profit matrix $340S-40\max(a-S,0)-50\max(S-a,0)$ and the regret matrix. Compare Wald, Savage, Hurwicz with $\alpha=0.5$, and Laplace criteria.

### Run and results

From this directory, run the matrix and stock calculations in Python and the crop model in AMPL with HiGHS.

```bash
python3 7_Evdokimov_7-8_14.py
ampl 7_Evdokimov_7-8_14.run
```

| Game | Row strategy $p$ | Column strategy $q$ | Value |
| --- | --- | --- | ---: |
| $2\times2$ | $(8/13,5/13)$ | $(5/13,8/13)$ | $14/13$ |
| $2\times4$ | $(5/8,3/8)$ | $(7/8,1/8,0,0)$ | $-3/8$ |
| $3\times2$ | $(5/9,0,4/9)$ | $(2/3,1/3)$ | $7/3$ |

The crop fractions are $(0,44/75,8/75,0,23/75)$ and guaranteed profit is $347/75$ per hectare. For stock, Wald selects 5, Savage and Laplace select 7, and Hurwicz selects 8.

---

## Русская версия

**Тема** — Антагонистические игры и принятие решений в условиях неопределённости, вариант 14.

### Задание

1. Для матричной игры $2\times2$ найти нижнюю и верхнюю цены в чистых стратегиях и равновесие в смешанных стратегиях. Игрок по строкам максимизирует выигрыш, игрок по столбцам минимизирует его.

   $$
   A=\begin{pmatrix}-2&3\\6&-2\end{pmatrix}.
   $$

2. Решить следующие игры $2\times4$ и $3\times2$ графическим методом огибающих. Указать оптимальные стратегии и цену каждой игры.

   $$
   A_1=\begin{pmatrix}0&-3&-2&3\\-1&4&5&-2\end{pmatrix},
   \qquad
   A_2=\begin{pmatrix}1&5\\0&6\\4&-1\end{pmatrix}.
   $$

3. Распределить поле между пятью культурами с максимальной гарантированной прибылью с гектара при пяти состояниях погоды. Пусть $x_i$ — доля поля под культурой $i$, а $a_{ij}$ — её прибыль при погоде $j$. Максимизировать $v$ при $x_i\ge0$, $\sum_i x_i=1$ и $\sum_i a_{ij}x_i\ge v$ для каждого сценария. Исходные прибыли заданы в [матрице](7_Evdokimov_7-8_14.dat).
4. Выбрать начальный запас $a$, если запас и спрос $S$ принимают целые значения от 5 до 8. Цена продажи — 340 руб. за единицу, хранения излишка — 40, довоза недостающей единицы — 50. Весь спрос удовлетворяется. Построить матрицы прибыли $340S-40\max(a-S,0)-50\max(S-a,0)$ и риска. Сопоставить критерии Вальда, Сэвиджа, Гурвица при $\alpha=0{,}5$ и Лапласа.

### Запуск и результаты

Из этого каталога запустить расчёт матричных игр и запасов на Python и модель посева в AMPL с HiGHS.

```bash
python3 7_Evdokimov_7-8_14.py
ampl 7_Evdokimov_7-8_14.run
```

| Игра | Стратегия строк $p$ | Стратегия столбцов $q$ | Цена |
| --- | --- | --- | ---: |
| $2\times2$ | $(8/13,5/13)$ | $(5/13,8/13)$ | $14/13$ |
| $2\times4$ | $(5/8,3/8)$ | $(7/8,1/8,0,0)$ | $-3/8$ |
| $3\times2$ | $(5/9,0,4/9)$ | $(2/3,1/3)$ | $7/3$ |

План посева даёт доли $(0,44/75,8/75,0,23/75)$ и гарантированную прибыль $347/75$ с гектара. В задаче запаса Вальд выбирает 5, Сэвидж и Лаплас выбирают 7, Гурвиц выбирает 8.
