-- BigQuery Standard SQL. Replace PROJECT_ID and DATASET_ID.
CREATE SCHEMA IF NOT EXISTS `PROJECT_ID.DATASET_ID` OPTIONS(location='US');
CREATE TABLE IF NOT EXISTS `PROJECT_ID.DATASET_ID.tracks` (
 track_id STRING NOT NULL, artist_id STRING, artist_name STRING, track_title STRING,
 primary_genre STRING, mood STRING, release_date DATE, is_explicit BOOL,
 metadata_status STRING, rights_status STRING, available_regions STRING,
 editorial_quality_score FLOAT64, recent_momentum FLOAT64, source_provenance STRING
) PARTITION BY release_date CLUSTER BY artist_id,primary_genre;
CREATE TABLE IF NOT EXISTS `PROJECT_ID.DATASET_ID.playlists` (
 playlist_id STRING NOT NULL, playlist_name STRING, editorial_brief STRING,
 target_genre STRING, target_moods STRING, target_region STRING, explicit_policy STRING,
 max_new_artist_share FLOAT64, business_priority STRING, playlist_owner STRING
) CLUSTER BY target_genre,business_priority;
CREATE TABLE IF NOT EXISTS `PROJECT_ID.DATASET_ID.requests` (
 request_id STRING NOT NULL, request_type STRING, playlist_id STRING, candidate_track_id STRING,
 requester_team STRING, request_priority STRING, request_created_at DATE,
 request_reason STRING, source_reference STRING
) PARTITION BY request_created_at CLUSTER BY request_type,playlist_id;
CREATE TABLE IF NOT EXISTS `PROJECT_ID.DATASET_ID.decision_ledger` (
 request_id STRING NOT NULL, request_type STRING, playlist_id STRING, candidate_track_id STRING,
 request_priority STRING, requester_team STRING, request_created_at DATE, request_reason STRING,
 decision_tier STRING, routing_reason STRING, recommendation_score FLOAT64, risk_score FLOAT64,
 risk_flags STRING, evidence_json STRING, llm_summary STRING, review_status STRING, reviewer_decision STRING,
 reviewer_id STRING, reviewed_at TIMESTAMP, ruleset_version STRING, prompt_version STRING,
 processed_at TIMESTAMP
) PARTITION BY DATE(processed_at) CLUSTER BY decision_tier,review_status,playlist_id;
CREATE TABLE IF NOT EXISTS `PROJECT_ID.DATASET_ID.review_events` (
 event_id STRING, request_id STRING, reviewer_id STRING, event_type STRING,
 decision STRING, notes STRING, event_timestamp TIMESTAMP
) PARTITION BY DATE(event_timestamp) CLUSTER BY request_id,reviewer_id;
