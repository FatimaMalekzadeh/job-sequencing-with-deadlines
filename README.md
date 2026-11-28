# Job Sequencing with Deadlines

A greedy Python solution that schedules jobs to maximize total profit.

## Rules
- Each job takes one time unit.
- Each job has a deadline and a profit.

## How it works
1. Sort jobs by profit (highest first).
2. Place each job in the latest empty slot before its deadline.

## Run
```bash
python job_sequencing.py
```

## Output
```
TS(1) = J2
TS(2) = J4
TS(3) = Empty
TS(4) = J3
Maximum Profit = 180
```
