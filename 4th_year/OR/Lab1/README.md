# FAMCS Operations Research Lab 1

## English Version

**Topic** — Production planning with linear programming, variant 14.

### Assignment

Find a profit-maximizing production plan for tables, cabinets, and nightstands. The available stocks of the two wood types are 60 m³ and 40 m³. Produce at least 200 cabinets. Production of tables and nightstands is optional.

| Product | Wood type 1, m³ | Wood type 2, m³ | Profit, rubles |
| --- | ---: | ---: | ---: |
| Table | 0.15 | 0.20 | 12 |
| Cabinet | 0.20 | 0.10 | 15 |
| Nightstand | 0.05 | 0 | 3 |

Let $x_1,x_2,x_3$ be the quantities in table order. Maximize $12x_1+15x_2+3x_3$ subject to both resource limits, $x_2\ge200$, and $x_i\ge0$. The model uses continuous quantities and yields an integer optimum.

### Run and result

With AMPL and HiGHS available, run from this directory.

```bash
ampl 7_Evdokimov_14.run
```

The `.run` file loads the [model](7_Evdokimov_14.mod) and [data](7_Evdokimov_14.dat). The optimal plan is 80 tables, 240 cabinets, and zero nightstands. Both wood stocks are fully used and profit is 4,560 rubles. Weighting the two resource inequalities by 72 and 6 gives a profit upper bound of 4,560, attained by this plan.

---

## Русская версия

**Тема** — Планирование производства методом линейного программирования, вариант 14.

### Задание

Найти план выпуска столов, шкафов и тумбочек, максимизирующий прибыль. Запасы двух видов древесины составляют 60 м³ и 40 м³. Нужно выпустить не менее 200 шкафов. Для столов и тумбочек обязательного минимума нет.

| Изделие | Древесина 1, м³ | Древесина 2, м³ | Прибыль, руб. |
| --- | ---: | ---: | ---: |
| Стол | 0,15 | 0,20 | 12 |
| Шкаф | 0,20 | 0,10 | 15 |
| Тумбочка | 0,05 | 0 | 3 |

Пусть $x_1,x_2,x_3$ — объёмы выпуска в порядке строк таблицы. Максимизировать $12x_1+15x_2+3x_3$ при ограничениях на запасы, $x_2\ge200$ и $x_i\ge0$. В модели переменные непрерывны, а найденный оптимум целочисленный.

### Запуск и результат

При установленных AMPL и HiGHS выполнить из этого каталога.

```bash
ampl 7_Evdokimov_14.run
```

Файл `.run` загружает [модель](7_Evdokimov_14.mod) и [данные](7_Evdokimov_14.dat). Оптимальный план — 80 столов, 240 шкафов и ноль тумбочек. Оба запаса израсходованы полностью, прибыль равна 4 560 руб. Сумма ограничений на ресурсы с весами 72 и 6 даёт верхнюю оценку прибыли 4 560, которую этот план достигает.
