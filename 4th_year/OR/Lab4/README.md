# FAMCS Operations Research Lab 4

## English Version

**Topic** — Unbounded knapsack by dynamic programming, variant 14.

### Assignment

Maximize total value with capacity 10. The three item types have weights $(2,3,6)$ and values $(3,7,15)$. Each item type can be selected any nonnegative integer number of times. Build a value table and recover a maximizing selection.

### Method

Let $f_i(w)$ be the best value at capacity $w$ using the first $i$ types, with $f_0(w)=f_i(0)=0$. If type $i$ fits, compare $f_{i-1}(w)$ with $v_i+f_i(w-w_i)$. Otherwise carry over $f_{i-1}(w)$. The second term stays in row $i$ to permit repeated use. On a tie, skip the current item. Recover counts by walking the recorded choices from $(i,w)=(3,10)$.

### Run and result

```bash
python3 7_Evdokimov_4_14.py < 7_Evdokimov_4_14_input.txt
```

The first input line contains the type count and capacity. The next two lines give the weights and values. The program prints the dynamic-programming table and the selection $(0,1,1)$, with value 22, weight 9, and one unit of spare capacity.

---

## Русская версия

**Тема** — Неограниченный рюкзак методом динамического программирования, вариант 14.

### Задание

Максимизировать суммарную стоимость при вместимости 10. Массы трёх типов предметов равны $(2,3,6)$, стоимости — $(3,7,15)$. Каждый тип можно выбирать любое целое неотрицательное число раз. Построить таблицу значений и восстановить оптимальный набор.

### Метод

Пусть $f_i(w)$ — лучшая стоимость при вместимости $w$ и первых $i$ типах, а $f_0(w)=f_i(0)=0$. Если предмет типа $i$ помещается, сравнить $f_{i-1}(w)$ с $v_i+f_i(w-w_i)$. Иначе перенести $f_{i-1}(w)$. Второе слагаемое берётся из текущей строки $i$, чтобы разрешить повторный выбор. При равенстве пропустить текущий тип. Восстановить количества по записанным решениям, начиная с $(i,w)=(3,10)$.

### Запуск и результат

```bash
python3 7_Evdokimov_4_14.py < 7_Evdokimov_4_14_input.txt
```

В первой строке входа указаны число типов и вместимость, в следующих двух — массы и стоимости. Программа печатает таблицу динамического программирования и набор $(0,1,1)$ стоимостью 22 и массой 9. Свободная вместимость равна 1.
