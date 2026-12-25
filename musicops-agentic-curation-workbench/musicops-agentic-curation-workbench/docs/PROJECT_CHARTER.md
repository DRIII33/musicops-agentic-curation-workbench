# Project Charter — MusicOps Agentic Curation & Decision Workbench

## Purpose
Demonstrate how a music-content organization could redesign selected editorial and catalog-curation workflows using coordinated AI-assisted decision support, explicit risk controls, human review, measurable service levels, and auditable outcomes.

## Business problem
Content operations reconcile requests, catalog context, playlist intent, availability, policy constraints, priorities, and editorial judgment. The workbench models an approach that reduces repetitive evidence gathering while keeping consequential decisions accountable to people.

## Scope
- Intake and classify simulated editorial requests.
- Retrieve structured catalog and playlist context from governed local data.
- Assess editorial fit using transparent, inspectable signals.
- Evaluate rights, territory, explicit-policy, and metadata risks.
- Route requests into preparation, human-review, or escalation queues.
- Record evidence, ruleset version, rationale, and review lifecycle.
- Measure workload, queue aging, reviewer throughput, and offline recommendation quality.

## Out of scope
Publishing a real playlist; accessing Apple/Spotify private systems; using copyrighted audio, lyrics, listening histories, or personal data; automated legal/rights determinations; claiming synthetic evaluation represents production performance.

## Stakeholders
Editorial curators, Artist Curation, Partner Operations, Content Operations, Data Science, Engineering, Product, Analytics, and leadership.

## Success criteria
1. Every request receives a traceable route and evidence record.
2. No request with configured hard-stop risk is Tier 1.
3. Tier 2 and Tier 3 enter an OPEN review queue.
4. Hidden evaluation labels are excluded from operational agent inputs.
5. Quality, backlog, throughput, and risk metrics are queryable in SQL.
6. Documentation distinguishes implemented functionality from future production work.

## Governance
Independent portfolio prototype, synthetic data, no Apple affiliation. Tier 1 means recommendation preparation subject to audit, never autonomous editorial publication.
