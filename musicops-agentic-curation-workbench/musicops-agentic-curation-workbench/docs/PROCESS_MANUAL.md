# Process Manual — End-to-End Operation

## A. Intake
Validate request fields and source reference. Missing fields or unresolved IDs go to Tier 3.

## B. Context retrieval
Join request to track and playlist. Capture genre, mood, release date, editorial-quality proxy, momentum proxy, rights status, territory, explicit status, and metadata status. Signals require named provenance.

## C. Specialist assessments
1. Intake Agent validates request contract.
2. Research Agent compiles catalog and availability evidence.
3. Curation Analysis Agent scores genre/mood fit plus quality and momentum proxies.
4. Risk & Policy Agent evaluates configured hard-stop conditions.

The core specialists use deterministic Python logic. An optional Gemini component summarizes evidence for reviewers, but it does not control routing. This is orchestrated decision support, not an autonomous editorial agent.

## D. Orchestration
Combine specialist outputs. Score = 35% research readiness + 65% editorial-fit proxy. Any risk flag or evidence gap prevents Tier 1. Tier 1 requires score >=0.82 and zero risk. Other non-hard-stop cases are Tier 2; hard-stop/incomplete cases are Tier 3.

## E. Human review
Tier 2 and Tier 3 enter OPEN queue. Reviewers independently decide and record outcome. The package creates the queue schema; it is not a deployed authenticated review application.

## F. Evaluation
Hidden synthetic eligibility labels join only after pipeline execution. Evaluation measures Tier 1 routing agreement for ADD_TRACK and RESEQUENCE. It is not editorial-quality truth.

## G. Analytics
Load operational CSVs into BigQuery. Use SQL views for daily operations, queue aging, risk distribution, reviewer activity, and outcomes. Connect Looker Studio to views.

## H. Change management
Increment ruleset version for every change. Preserve baseline evaluation, compare results, inspect false recommendations and risk escapes, obtain human sign-off, and retain rollback path.

## I. Optional LLM evidence summary
An optional Gemini adapter can summarize the structured evidence for a human reviewer. Enable with `GEMINI_API_KEY` and `python -m musicops.run_pipeline --llm-summary --llm-limit 5`. It is deliberately excluded from scoring and routing: it cannot clear rights, override risk flags, approve a playlist change, or publish content. API calls can incur charges and are subject to provider quotas. The current integration is Gemini-specific; Claude/OpenAI can be added behind the same adapter contract after separate testing.
