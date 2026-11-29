set PRODUCTS;
set WOODS;
param profit {PRODUCTS} >= 0;
param stock {WOODS} >= 0;
param consumption {WOODS, PRODUCTS} >= 0;
param minimum {PRODUCTS} >= 0 default 0;

var x {p in PRODUCTS} integer >= minimum[p];

maximize TotalProfit:
    sum {p in PRODUCTS} profit[p] * x[p];

subject to WoodLimit {w in WOODS}:
    sum {p in PRODUCTS} consumption[w,p] * x[p] <= stock[w];
