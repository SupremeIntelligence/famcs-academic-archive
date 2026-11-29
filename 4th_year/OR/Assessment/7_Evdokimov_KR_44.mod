set FOODS;
set VITAMINS;
param content {VITAMINS, FOODS} >= 0;
param need {VITAMINS} > 0;
param cholesterol {FOODS} >= 0;
param price {FOODS} >= 0;

var x {FOODS} >= 0;
var shortage {VITAMINS} >= 0;
var surplus {VITAMINS} >= 0;
var cholesterol_over >= 0;
var cost_over >= 0;

subject to VitaminGoal {v in VITAMINS}:
    sum {f in FOODS} content[v,f]*x[f]
    + shortage[v] - surplus[v] = need[v];

subject to CholesterolGoal:
    sum {f in FOODS} cholesterol[f]*x[f] - cholesterol_over = 0;
subject to CostGoal:
    sum {f in FOODS} price[f]*x[f] - cost_over = 0;

minimize Vitamins: sum {v in VITAMINS} shortage[v]/need[v];
minimize Cholesterol: cholesterol_over;
minimize Cost: cost_over;

param best_deficit default 0;
param best_cholesterol default 0;
subject to KeepVitamins:
    sum {v in VITAMINS} shortage[v]/need[v] = best_deficit;
subject to KeepCholesterol: cholesterol_over = best_cholesterol;
