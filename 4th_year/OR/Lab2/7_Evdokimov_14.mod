# Лабораторная работа 2. Группа 7, Евдокимов, вариант 14.
param T integer >= 1;
set MONTHS := 1..T;
param month {MONTHS} symbolic;
param demand {MONTHS} integer >= 0;
param price {MONTHS} >= 0;
param holding_cost >= 0;

var buy {MONTHS} integer >= 0;
var inventory {0..T} integer >= 0;

minimize TotalCost:
    sum {t in MONTHS} price[t] * buy[t]
    + holding_cost * sum {t in 1..T-1} inventory[t];

subject to InitialStock:
    inventory[0] = 0;

subject to FinalStock:
    inventory[T] = 0;

subject to Balance {t in MONTHS}:
    inventory[t-1] + buy[t] = demand[t] + inventory[t];
