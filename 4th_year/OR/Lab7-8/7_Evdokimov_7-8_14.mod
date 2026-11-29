set CROPS;
set WEATHER;
param profit {CROPS, WEATHER};

var share {CROPS} >= 0;
var v;

maximize GuaranteedProfit: v;

subject to AllLand:
    sum {i in CROPS} share[i] = 1;

subject to Guarantee {j in WEATHER}:
    v <= sum {i in CROPS} profit[i,j] * share[i];
