# MusicOps Agentic Curation & Decision Workbench

**Independent portfolio prototype | Music Content Operations | AI/ML Program Leadership**

A decision-support workbench modeling how a music streaming content-operations organization could coordinate specialist agents to assess editorial requests, gather catalog evidence, evaluate curation fit, identify policy risks, and route work to humans with an auditable decision trail.

> **Important:** Independent portfolio project. Not affiliated with or endorsed by Apple and not built using Apple systems or data. All catalog, playlist, request, rights, momentum, and quality data are synthetic. Tier 1 means recommendation preparation subject to audit; it never publishes or changes a playlist.

## Why this project
Content teams reconcile incoming editorial requests with catalog context, playlist intent, availability, policy constraints, and editorial judgment. The workbench explores how to reduce repetitive evidence gathering while preserving editorial decisions and human accountability.

## Workflow
1. Intake Agent validates request completeness.
2. Research Agent assembles catalog and availability evidence.
3. Curation Analysis Agent scores transparent genre/mood/quality/momentum proxies.
4. Risk & Policy Agent evaluates configured hard-stop conditions.
5. Orchestrator aggregates evidence and routes Tier 1 / Tier 2 / Tier 3.
6. Tier 2 and Tier 3 enter an OPEN human-review queue.
7. Decision ledger and SQL views support operations analytics and evaluation.

## Architecture and alignment
See `docs/ARCHITECTURE.md`, `docs/WORKFLOW_MAPPING.md`, and `docs/PROJECT_CHARTER.md`.

## Quick start
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
python -m musicops.run_pipeline --out data/generated
python -m unittest discover -s tests -v
```

Outputs: artists, tracks, playlists, requests, operational-safe requests, decision ledger, human review queue, and evaluation report under `data/generated/`.

## Tool stack
- Python + pandas: data generation and specialist workflow.
- SQL + BigQuery: analytical tables, queue and quality views.
- Looker Studio: operations dashboard.
- GitHub: version control, tests, docs, reproducibility.
- Google Sheets: reviewer annotation exercise.
- Google Docs: SOP, process manual, charter.
- Gemini / Claude / ChatGPT / NotebookLM: optional drafting, critique, and future bounded LLM experiments. Current core workflow requires no live model API.

## Evaluation
Hidden synthetic eligibility labels join only after workflow execution. Evaluation compares Tier 1 recommendation routing with a simplified synthetic label for ADD_TRACK and RESEQUENCE requests. This is not editorial-quality ground truth, model calibration, or production performance. Current agents are deterministic Python components, not deployed ML models or live autonomous LLM agents.

## Job-description alignment
Operational-to-technical requirements translation; workflow decomposition and orchestration; editorial decision support; human-in-the-loop controls; risk-aware routing; evaluation gates; operational analytics; leadership-ready documentation. See `docs/WORKFLOW_MAPPING.md` for line-by-line mapping.

## Data source and licensing
Included data is synthetic and reproducible. MusicBrainz core metadata is a potential enrichment source: core data is CC0, while supplementary data has different terms. Review current licensing before collecting or redistributing. API usage is rate-limited to one request per second and requires a meaningful User-Agent. No MusicBrainz data is bundled here.

## Repository guide
- `src/musicops/`: Python implementation.
- `tests/`: automated tests.
- `sql/`: BigQuery schema, views, and QA queries.
- `docs/`: charter, workflow map, SOP, process manual, architecture, runbook, data dictionary, dashboard spec.
- `notebooks/`: Colab entry-point guidance.
- `dashboard/`: dashboard guidance.
- `data/generated/`: generated sample data and outputs.

## Limitations and next steps
1. Replace synthetic proxy signals with governed, licensed, documented data.
2. Add a real LLM adapter only for bounded evidence summarization; preserve deterministic hard stops.
3. Build a reviewer interface with authentication and event-level audit logging.
4. Conduct independent blind reviewer studies.
5. Validate SQL in a real BigQuery dataset and connect Looker Studio.
6. Establish production SLA, privacy, security, monitoring, and rollback requirements with stakeholders.

## Author
Daniel Rodriguez III

### Optional bounded Gemini summarization
The optional `src/musicops/llm_summary.py` adapter summarizes already-produced evidence for reviewer convenience. It does not determine scores, routing, rights, or editorial outcomes. Set `GEMINI_API_KEY` and run `python -m musicops.run_pipeline --llm-summary --llm-limit 5`. API use may incur charges. The default pipeline makes no external model calls.

### Optional real catalog metadata sample
Use `scripts/fetch_musicbrainz_sample.py --query 'artist:Radiohead' --limit 50 --contact 'you@example.com'` after replacing the example email with your contact. The script obeys the one-request-per-second guidance. Check the applicable license for the fields you retain and redistribute. Real MusicBrainz metadata is not merged automatically into synthetic playlist or rights labels.
