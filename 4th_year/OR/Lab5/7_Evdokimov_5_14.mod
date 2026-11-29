# Continuous time-cost model on an activity-on-arrow network.
set EVENTS ordered;
set WORK;
param tail {WORK} in EVENTS;
param head {WORK} in EVENTS;
param tmax {WORK} >= 0;
param tlikely {WORK} >= 0;
param tmin {k in WORK} >= 0, <= tmax[k];
param rate {WORK} >= 0;
param S >= 0;
param deadline >= 0;
param reliability > 0, < 1;
param cost_limit default 1000000;
param time_limit default 1000000;
param best_cost default 0;
param fastest default 0;

var duration {k in WORK} >= tmin[k], <= tmax[k];
var event_time {EVENTS} >= 0;
var T >= 0;

minimize TotalCost:
    S*T + sum {k in WORK} rate[k]*(tmax[k]-duration[k]);
minimize ProjectTime: T;

subject to Start: event_time[first(EVENTS)] = 0;
subject to Finish: event_time[last(EVENTS)] = T;
subject to Precedence {k in WORK}:
    event_time[head[k]] >= event_time[tail[k]] + duration[k];
subject to CostBound:
    S*T + sum {k in WORK} rate[k]*(tmax[k]-duration[k])
    <= cost_limit;
subject to TimeBound: T <= time_limit;
