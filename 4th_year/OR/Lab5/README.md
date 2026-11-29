# FAMCS Operations Research Lab 5

## English Version

**Topic** — Project scheduling, PERT, and time–cost optimization, variant 14.

### Assignment

The project has 11 activities with precedence constraints, optimistic, most likely, and pessimistic durations, and a cost per day saved. The [input file](7_Evdokimov_5_14.dat) gives the activity network, including the zero-duration dummy activity. The target deadline is 29 days, the target reliability is 0.90, and each day of the project costs 10 units.

1. Build the activity-on-arrow network for the maximum durations. Compute earliest and latest event times, the critical path, and each activity's total and independent float. For an arc between critical events, compare the path length $b$ with the corresponding critical segment length $a$ and report tension $b/a$.
2. Use both the three-estimate mean $(a+4m+b)/6$ and the two-estimate mean $(2a+3b)/5$, with variance $((b-a)/6)^2$. Here $a,m,b$ are optimistic, most likely, and pessimistic durations. Recompute the critical path for each set of means. Under the normal approximation along that path, estimate the probability of meeting 29 days, the three-sigma interval, and the one-sided completion time at reliability 0.90.
3. Optimize durations $d_k$ between the optimistic and pessimistic estimates, with event times respecting precedence. Minimize $10T+\sum_k s_k(t_{\max,k}-d_k)$, where $T$ is project duration and $s_k$ is the cost per day saved. Break cost ties by choosing the shortest plan. Then minimize $T$ and find the least cost at that minimum duration. The deadline of 29 days is used for the probability calculation.

### Run

Run AMPL before Python from this directory.

```bash
ampl 7_Evdokimov_5_14.run
python3 7_Evdokimov_5_14.py
```

AMPL writes the two optimized duration plans to `*_cost.txt` and `*_fast.txt`. Python reads those plans and the original `.dat` and generates `*_results.json` and `*_network.svg`.

### Results

- Maximum durations give 42 days along b1 → b4 → b7 → b10.
- The three-estimate model gives 27 expected days and $P(T\le29)\approx0.764149$. The two-estimate model gives 30.4 days and probability 0.294992.
- The 0.90 completion estimates are 30.561 and 33.730 days, respectively. The calculation uses the critical path for the expected durations.
- Minimum cost is 382 at 29 days. The shortest possible duration is 14 days, at a minimum cost of 468.

---

## Русская версия

**Тема** — Сетевое планирование, PERT и оптимизация срока и стоимости, вариант 14.

### Задание

Проект состоит из 11 работ с предшественниками, оптимистической, наиболее вероятной и пессимистической длительностями и стоимостью сокращения на день. [Файл данных](7_Evdokimov_5_14.dat) задаёт сеть, включая фиктивную работу нулевой длительности. Директивный срок — 29 дней, требуемая надёжность — 0,90, стоимость дня проекта — 10 единиц.

1. Построить сетевой график для максимальных длительностей. Найти ранние и поздние сроки событий, критический путь и полные и независимые резервы работ. Для дуг между критическими событиями сопоставить длину некритического пути $b$ с длиной замыкающего участка критического пути $a$ и рассчитать напряжённость $b/a$.
2. Использовать трёхпараметрическое среднее $(a+4m+b)/6$ и двухпараметрическое $(2a+3b)/5$ с дисперсией $((b-a)/6)^2$. Здесь $a,m,b$ — оптимистическая, наиболее вероятная и пессимистическая длительности. Для каждой модели заново найти критический путь. В нормальном приближении по этому пути оценить вероятность завершения за 29 дней, интервал трёх сигм и односторонний срок с надёжностью 0,90.
3. Выбрать длительности $d_k$ между оптимистическими и пессимистическими, соблюдая предшествование. Минимизировать $10T+\sum_k s_k(t_{\max,k}-d_k)$, где $T$ — срок проекта, $s_k$ — цена сокращения работы на день. Среди равных по стоимости планов выбрать кратчайший. Затем найти минимальный $T$ и наименьшую стоимость при этом сроке. Директивный срок 29 дней используется в вероятностном расчёте.

### Запуск

Из этого каталога сначала запустить AMPL, затем Python.

```bash
ampl 7_Evdokimov_5_14.run
python3 7_Evdokimov_5_14.py
```

AMPL создаёт планы длительностей `*_cost.txt` и `*_fast.txt`. Python читает оба плана и исходный `.dat`, затем создаёт `*_results.json` и `*_network.svg`.

### Результаты

- При максимальных длительностях срок равен 42 дням, критический путь проходит через b1 → b4 → b7 → b10.
- Трёхпараметрическая модель даёт 27 ожидаемых дней и $P(T\le29)\approx0{,}764149$. Двухпараметрическая даёт 30,4 дня и вероятность 0,294992.
- Сроки с надёжностью 0,90 равны 30,561 и 33,730 дня соответственно. Расчёт использует критический путь по ожидаемым длительностям.
- Минимальная стоимость равна 382 при 29 днях. Кратчайший срок — 14 дней при минимальной стоимости 468.
