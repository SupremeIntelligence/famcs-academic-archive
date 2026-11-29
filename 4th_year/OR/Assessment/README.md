# FAMCS Operations Research Assessment

## English Version

**Topic** — Lexicographic goal programming for a food mix, problem 44.

### Assignment

Choose nonnegative quantities of milk, beef, and eggs in 500 g portions. Meet vitamin requirements while minimizing cholesterol and cost. Input values are per 500 g.

| Quantity | Milk | Beef | Eggs | Minimum |
| --- | ---: | ---: | ---: | ---: |
| Vitamin A, mg | 1 | 1 | 10 | 1 |
| Vitamin C, mg | 100 | 10 | 10 | 30 |
| Vitamin D, mg | 10 | 100 | 10 | 10 |
| Cholesterol, units | 70 | 50 | 120 | — |
| Cost, rubles | 1.5 | 8 | 4 | — |

### Model

For each vitamin, use the equation $\sum_i a_{vi}x_i+d_v^- -d_v^+=r_v$, with target $r_v$, shortfall $d_v^-$, and excess $d_v^+$. Minimize the normalized shortfall $d_A^-+d_C^-/30+d_D^-/10$ first, cholesterol second, and cost third. Each attained objective is fixed before the next solve. Excess vitamins carry no penalty.

### Run and result

```bash
ampl 7_Evdokimov_KR_44.run
```

The optimal portions are $(31/108,7/108,7/108)$, approximately 143.52 g milk and 32.41 g each of beef and eggs. Each vitamin reaches its required amount. Cholesterol is approximately 31.1111 units and cost is 1.20833 rubles.

---

## Русская версия

**Тема** — Лексикографическое программирование целей для рациона, задача 44.

### Задание

Выбрать неотрицательные количества молока, говядины и яиц в порциях по 500 г. Обеспечить нормы витаминов, минимизируя холестерин и расходы. Данные приведены на 500 г продукта.

| Показатель | Молоко | Говядина | Яйца | Минимум |
| --- | ---: | ---: | ---: | ---: |
| Витамин A, мг | 1 | 1 | 10 | 1 |
| Витамин C, мг | 100 | 10 | 10 | 30 |
| Витамин D, мг | 10 | 100 | 10 | 10 |
| Холестерин, ед. | 70 | 50 | 120 | — |
| Стоимость, руб. | 1,5 | 8 | 4 | — |

### Модель

Для каждого витамина записать $\sum_i a_{vi}x_i+d_v^- -d_v^+=r_v$, где $r_v$ — норма, $d_v^-$ — недостаток, $d_v^+$ — избыток. В первую очередь минимизировать относительный недостаток $d_A^-+d_C^-/30+d_D^-/10$, затем холестерин, затем стоимость. Перед каждым следующим этапом зафиксировать достигнутый минимум. Избыток витаминов не штрафуется.

### Запуск и результат

```bash
ampl 7_Evdokimov_KR_44.run
```

Оптимальные порции $(31/108,7/108,7/108)$ соответствуют примерно 143,52 г молока и по 32,41 г говядины и яиц. Нормы всех витаминов достигнуты. Холестерин составляет около 31,1111 ед., расходы — 1,20833 руб.
