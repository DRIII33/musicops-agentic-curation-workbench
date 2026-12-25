CREATE OR REPLACE VIEW `PROJECT_ID.DATASET_ID.vw_daily_operations` AS
SELECT DATE(processed_at) process_date,decision_tier,review_status,COUNT(*) request_count,
 AVG(recommendation_score) avg_recommendation_score,AVG(risk_score) avg_risk_score
FROM `PROJECT_ID.DATASET_ID.decision_ledger` GROUP BY 1,2,3;

CREATE OR REPLACE VIEW `PROJECT_ID.DATASET_ID.vw_open_review_queue` AS
SELECT d.request_id,r.request_priority,r.requester_team,r.request_type,d.decision_tier,
 d.routing_reason,d.risk_flags,TIMESTAMP_DIFF(CURRENT_TIMESTAMP(),d.processed_at,HOUR) age_hours
FROM `PROJECT_ID.DATASET_ID.decision_ledger` d JOIN `PROJECT_ID.DATASET_ID.requests` r USING(request_id)
WHERE d.review_status IN ('OPEN','IN_PROGRESS');

CREATE OR REPLACE VIEW `PROJECT_ID.DATASET_ID.vw_risk_distribution` AS
SELECT decision_tier,COALESCE(NULLIF(risk_flags,''),'NO_FLAG') risk_flag_group,COUNT(*) request_count
FROM `PROJECT_ID.DATASET_ID.decision_ledger` GROUP BY 1,2;

CREATE OR REPLACE VIEW `PROJECT_ID.DATASET_ID.vw_reviewer_performance` AS
SELECT reviewer_id,COUNTIF(event_type='DECISION_SUBMITTED') decisions_submitted,
 COUNT(DISTINCT request_id) requests_touched,COUNTIF(decision='APPROVE') approvals,
 COUNTIF(decision='REJECT') rejections
FROM `PROJECT_ID.DATASET_ID.review_events` WHERE reviewer_id IS NOT NULL GROUP BY reviewer_id;

CREATE OR REPLACE VIEW `PROJECT_ID.DATASET_ID.vw_workflow_outcomes` AS
SELECT request_type,decision_tier,COUNT(*) request_count,
 COUNTIF(review_status='APPROVED') approved_count,COUNTIF(review_status='REJECTED') rejected_count,
 SAFE_DIVIDE(COUNTIF(review_status='APPROVED'),COUNTIF(review_status IN ('APPROVED','REJECTED'))) approval_share
FROM `PROJECT_ID.DATASET_ID.decision_ledger` GROUP BY 1,2;
