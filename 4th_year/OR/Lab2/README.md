# FAMCS Operations Research Lab 2

## English Version

**Topic** — Purchasing and inventory planning, variant 14.

### Assignment

Schedule purchases of canned provisions from September through May. Purchases occur at the start of a month. Cover every month's demand and minimize purchasing plus storage costs.

| Month | Demand, cans | Price per can |
| --- | ---: | ---: |
| September | 1,000 | 20 |
| October | 900 | 20 |
| November | 850 | 20 |
| December | 500 | 21 |
| January | 600 | 21 |
| February | 1,000 | 21 |
| March | 1,000 | 22 |
| April | 1,000 | 22 |
| May | 500 | 22 |

Storage costs 0.2 per can carried to the next month. Initial and final stock are zero, and purchase and storage capacity are unlimited. For purchase $x_t$, end-of-month inventory $s_t$, demand $d_t$, and price $c_t$, use

$$
s_{t-1}+x_t=d_t+s_t,\qquad s_0=s_9=0,\qquad x_t,s_t\in\mathbb{Z}_{\ge0}.
$$

Minimize $\sum_{t=1}^{9}c_tx_t+0.2\sum_{t=1}^{8}s_t$.

### Run and result

Run from this directory with AMPL and HiGHS.

```bash
ampl 7_Evdokimov_14.run
```

Buy 1,000 cans in September, 900 in October, and 5,450 in November. November covers 850 cans of current demand and 4,600 for later months. Purchasing costs 147,000 and storage costs 3,340, for a total of 150,340. The solution can be checked independently by minimizing $c_i+0.2(t-i)$ over purchase months $i\le t$ for each demand month $t$.

---

## Русская версия

**Тема** — Планирование закупок и запасов, вариант 14.

### Задание

Составить план закупок консервов с сентября по май. Закупки совершаются в начале месяца. Нужно покрыть потребность каждого месяца с минимальными суммарными затратами на закупку и хранение.

| Месяц | Потребность, банок | Цена за банку |
| --- | ---: | ---: |
| Сентябрь | 1 000 | 20 |
| Октябрь | 900 | 20 |
| Ноябрь | 850 | 20 |
| Декабрь | 500 | 21 |
| Январь | 600 | 21 |
| Февраль | 1 000 | 21 |
| Март | 1 000 | 22 |
| Апрель | 1 000 | 22 |
| Май | 500 | 22 |

Хранение одной банки, переносимой на следующий месяц, стоит 0,2. Начальный и конечный запасы равны нулю. Закупки и вместимость склада не ограничены. Для закупки $x_t$, конечного запаса $s_t$, потребности $d_t$ и цены $c_t$ использовать

$$
s_{t-1}+x_t=d_t+s_t,\qquad s_0=s_9=0,\qquad x_t,s_t\in\mathbb{Z}_{\ge0}.
$$

Минимизировать $\sum_{t=1}^{9}c_tx_t+0{,}2\sum_{t=1}^{8}s_t$.

### Запуск и результат

Из этого каталога запустить AMPL с HiGHS.

```bash
ampl 7_Evdokimov_14.run
```

Оптимально закупить 1 000 банок в сентябре, 900 в октябре и 5 450 в ноябре. Последняя закупка покрывает 850 банок ноября и 4 600 банок последующих месяцев. Закупки стоят 147 000, хранение — 3 340, полная стоимость — 150 340. Для независимой проверки можно минимизировать $c_i+0{,}2(t-i)$ по месяцам закупки $i\le t$ отдельно для каждого месяца потребности $t$.
