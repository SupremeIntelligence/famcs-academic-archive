set LEFT;
set RIGHT;
set EDGES within {LEFT, RIGHT};

var match {EDGES} binary;
maximize MatchingSize: sum {(i,j) in EDGES} match[i,j];
subject to LeftOnce {i in LEFT}:
    sum {(i,j) in EDGES} match[i,j] <= 1;
subject to RightOnce {j in RIGHT}:
    sum {(i,j) in EDGES} match[i,j] <= 1;

var cover_left {LEFT} binary;
var cover_right {RIGHT} binary;
minimize CoverSize:
    sum {i in LEFT} cover_left[i]
    + sum {j in RIGHT} cover_right[j];
subject to CoverEdge {(i,j) in EDGES}:
    cover_left[i] + cover_right[j] >= 1;

set WORKERS;
set JOBS;
param cost {WORKERS, JOBS} >= 0;
var assign {WORKERS, JOBS} binary;
minimize TotalCost:
    sum {i in WORKERS, j in JOBS} cost[i,j]*assign[i,j];
subject to OneJob {i in WORKERS}:
    sum {j in JOBS} assign[i,j] = 1;
subject to OneWorker {j in JOBS}:
    sum {i in WORKERS} assign[i,j] = 1;

problem MatchingProblem: match, MatchingSize, LeftOnce, RightOnce;
problem CoverProblem: cover_left, cover_right, CoverSize, CoverEdge;
problem AssignmentProblem: assign, TotalCost, OneJob, OneWorker;
