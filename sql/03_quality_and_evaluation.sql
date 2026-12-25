-- A. Unresolved request references (expected zero rows after validation).
SELECT r.request_id FROM `PROJECT_ID.DATASET_ID.requests` r
LEFT JOIN `PROJECT_ID.DATASET_ID.tracks` t USING(candidate_track_id)
LEFT JOIN `PROJECT_ID.DATASET_ID.playlists` p USING(playlist_id)
WHERE t.track_id IS NULL OR p.playlist_id IS NULL;

-- B. Hard-stop leakage into Tier 1 (expected zero rows).
SELECT request_id,decision_tier,risk_flags
FROM `PROJECT_ID.DATASET_ID.decision_ledger`
WHERE decision_tier='TIER_1' AND NULLIF(risk_flags,'') IS NOT NULL;

-- C. Open review queue aging.
SELECT CASE WHEN age_hours<4 THEN '<4h' WHEN age_hours<24 THEN '4-24h'
 WHEN age_hours<72 THEN '1-3d' ELSE '72h+' END age_bucket,decision_tier,COUNT(*) open_requests
FROM `PROJECT_ID.DATASET_ID.vw_open_review_queue` GROUP BY 1,2 ORDER BY 1,2;

-- D. Missing evidence.
SELECT request_id FROM `PROJECT_ID.DATASET_ID.decision_ledger`
WHERE evidence_json IS NULL OR evidence_json='[]';

-- E. Disagreements requiring adjudication.
SELECT request_id,COUNT(DISTINCT decision) distinct_decisions
FROM `PROJECT_ID.DATASET_ID.review_events` WHERE event_type='DECISION_SUBMITTED'
GROUP BY request_id HAVING COUNT(DISTINCT decision)>1;

-- F. Optional offline evaluation label table. Never join into operational pipeline.
-- CREATE TABLE `PROJECT_ID.DATASET_ID.evaluation_labels`
-- (request_id STRING, eligible_for_recommendation BOOL, label_source STRING,
-- adjudicated BOOL, labeled_at TIMESTAMP);
