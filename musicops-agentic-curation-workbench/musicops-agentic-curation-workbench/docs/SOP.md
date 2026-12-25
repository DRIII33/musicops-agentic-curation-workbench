# Standard Operating Procedure

## 1. Purpose
Standardize intake, evidence review, recommendation assessment, risk escalation, and decision recording.

## 2. Roles
- Intake coordinator: validates request completeness and source reference.
- Editorial reviewer: assesses playlist intent, relevance, sequencing, and exceptions.
- Rights/policy reviewer: investigates rights, territory, explicit-policy, and sensitive-entity flags.
- Workflow owner: monitors backlog, routing quality, and release gates.
- Data/engineering owner: maintains data contracts, ruleset versions, pipeline reliability, and audit logs.

## 3. Request lifecycle
1. Receive request and assign request_id.
2. Validate request type, playlist, candidate track, requester, reason, and source reference.
3. Resolve track and playlist references.
4. Gather catalog, editorial brief, availability, and policy evidence.
5. Run specialist assessments.
6. Route: Tier 1 prepared recommendation plus sample audit; Tier 2 editorial review; Tier 3 specialist escalation or incomplete-context resolution.
7. Reviewer records APPROVE, REJECT, NEEDS_INFO, or ESCALATE with rationale.
8. Monitor aging, rework, disagreement, and quality.
9. Change rules only through version control and evaluation.

## 4. Hard-stop conditions
Restricted/unverified rights; unavailable territory; explicit-policy conflict; metadata conflict; missing references; sensitive-entity flag requiring specialist review. Hard stops cannot be overridden by recommendation score.

## 5. Review standards
Review original request, playlist brief, candidate evidence, risk flags, and supporting sources. Do not infer missing rights or approvals. Record reason code and concise rationale. Escalate ambiguous rights questions; do not make legal determinations.

## 6. Service-level monitoring
Track open queue volume, age, priority, reviewer throughput, approval/rejection shares, escalation reasons, and reopened cases. SLA targets require stakeholder agreement; this prototype does not invent production commitments.

## 7. Quality assurance
Audit a random Tier 1 sample; review all Tier 3 escalations; conduct blind double-review samples; adjudicate disagreements; regression-test changes against a frozen holdout set.

## 8. Incident handling
For risk leakage, evidence corruption, unexpected routing, or data-contract failure: pause Tier 1 preparation, preserve logs, route affected requests to human review, notify workflow owner, investigate, and document remediation.

## 9. Records
Retain request ID, evidence, agent outputs, score components, flags, ruleset/prompt versions, reviewer identity, decision, rationale, timestamps, and adjudication history per approved retention policy.
