# Looker Studio Dashboard Specification

Connect to BigQuery views after loading the data.

## Page 1 — Executive Operations Overview
KPI cards: total requests, Tier 1 share, open review backlog, Tier 3 escalation share. Trend: daily processed requests. Stacked bar: tier distribution by request type. Filters: date, type, requester team, priority.

## Page 2 — Editorial Review Operations
Open queue table with request ID, age, priority, tier, and risk flags. Backlog by age bucket and priority. Reviewer throughput and NEEDS_INFO/ESCALATE outcomes.

## Page 3 — Risk and Quality
Risk flag distribution, Tier 1 hard-stop leakage query (target zero rows), offline evaluation metrics with synthetic-data disclaimer, false recommendation count/rate.

## Page 4 — Program Delivery
Workstream status, pilot milestones, decision log, unresolved dependencies. Separate assumptions from measured values. Do not display hidden evaluation labels on operational dashboards.
