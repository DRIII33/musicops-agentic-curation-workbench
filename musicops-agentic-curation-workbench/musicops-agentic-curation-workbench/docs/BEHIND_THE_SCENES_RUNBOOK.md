# Behind-the-Scenes Runbook (Operator Only)

This is implementation guidance, not recruiter-facing copy.

## 1. Environment
Python 3.10+ (3.11 recommended). Create a virtual environment and install requirements. In Colab, clone the repository and run the same commands from its root.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
python -m musicops.run_pipeline --out data/generated
python -m unittest discover -s tests -v
```

## 2. Phase-by-phase execution
### Phase 0 — Scope and governance
Read charter, workflow map, and data dictionary. Confirm decision-support only, no auto-publishing. Keep hidden labels out of operational inputs. Commit documentation first.

### Phase 1 — Generate data
Run `python -m musicops.data_generator`. Inspect row counts, unique IDs, nulls, and reference integrity. Record seed and dataset version. Keep one reproducible snapshot; do not commit every regenerated output unnecessarily.

### Phase 2 — Run specialist workflow
Run pipeline. Inspect evidence JSON across all three tiers. Verify risk flags never route Tier 1. Verify queue is OPEN and contains no fabricated reviewer decisions.

### Phase 3 — Evaluate
Inspect evaluation report. Explain scope: ADD_TRACK/RESEQUENCE only, synthetic eligibility labels. Manually inspect false Tier 1 recommendations. Never call labels editorial ground truth.

### Phase 4 — BigQuery
Create GCP project and dataset. Replace `PROJECT_ID.DATASET_ID` in SQL. Execute `sql/01_schema.sql`. Upload operational-safe CSVs (exclude hidden label) to tables with explicit schema. Execute `sql/02_views.sql`, then `sql/03_quality_and_evaluation.sql`. Validate row counts and zero-row hard-stop leakage query. Note: SQL has not been executed against your GCP project; test it in your dataset before claiming deployment.

### Phase 5 — Looker Studio
Connect views per dashboard spec. Display synthetic-data notice and data freshness. Reconcile each chart to direct SQL counts.

### Phase 6 — Human-review exercise
Export `human_review_queue.csv` to Google Sheets. Use validation for APPROVE, REJECT, NEEDS_INFO, ESCALATE. Record reviewer ID, rationale, and timestamp. Do not fabricate outcomes. A solo review is a usability exercise, not inter-rater agreement. For agreement, recruit a second independent reviewer and blind both to each other's decisions.

### Phase 7 — Portfolio packaging
Publish README, Executive Summary, architecture, workflow map, SOP, and dashboard screenshots. Label synthetic data and simulated signals. Do not claim Apple affiliation, production deployment, real rights verification, or live model integration.

## 3. Google Sheets and Docs
Sheets: review worksheet and annotation template; use data validation, protect ID/formula columns, version history, and approved CSV exports. Docs: SOP, process manual, charter, and decision log.

## 4. AI assistants
Gemini, Claude, ChatGPT, and NotebookLM can help draft documentation, critique workflow design, and brainstorm test cases. They are not sources of truth. Preserve citations, prompt versions, human decisions, and evidence. Do not upload proprietary or sensitive data.

## 5. Suggested Git commits
1. `docs: define project charter, scope, and governance`
2. `docs: map operating workflow to target role responsibilities`
3. `feat: add reproducible synthetic music operations dataset`
4. `feat: implement modular specialist decision agents`
5. `feat: add evidence-based orchestration and three-tier routing`
6. `feat: add open human review queue and offline evaluation`
7. `test: validate routing, evidence, and risk invariants`
8. `sql: add BigQuery schema and operational views`
9. `docs: add SOP, process manual, architecture, and dashboard specification`
10. `docs: publish executive summary and portfolio README`

## 6. Pre-demo checklist
Fresh clone installs; pipeline runs; tests pass; no keys or personal data; examples of all three tiers; demonstrate risk override; explain Tier 1 is prepared recommendation, not publication; distinguish synthetic, simulated, and unimplemented elements.
