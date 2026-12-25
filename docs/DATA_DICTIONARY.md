# Data Dictionary

## tracks.csv
- `track_id`, `artist_id`, `artist_name`: synthetic identifiers.
- `track_title`: synthetic title, not a real recording title.
- `primary_genre`, `mood`: synthetic categories.
- `release_date`: synthetic date.
- `is_explicit`: synthetic content flag.
- `metadata_status`: verified, pending, conflict.
- `rights_status`: cleared, unknown, restricted (simulated, not legal evidence).
- `available_regions`: pipe-delimited simulated territory list.
- `editorial_quality_score`, `recent_momentum`: synthetic proxy signals, not real audience metrics.
- `source_provenance`: synthetic_seeded.

## playlists.csv
Synthetic playlist identity, editorial brief, target genre/moods/region, explicit policy, illustrative new-artist share, priority, and synthetic owner.

## requests.csv
Request ID, type (ADD_TRACK, REMOVE_TRACK, RESEQUENCE, INVESTIGATE), playlist and candidate references, requester, priority, date, reason, source reference, and `ground_truth_eligible` hidden label.

## Important label separation
`ground_truth_eligible` exists only for offline evaluation. The operational-safe file `requests_operational.csv` excludes it. Never load the label into the production decision pipeline.

## decision_ledger.csv
Agent evidence and routing outcome. `evidence_json` contains each specialist's result, rationale, evidence, and risk flags. `review_status` is OPEN or PENDING_AUDIT until a human review exercise populates it.

All records are synthetic. Scores are not actual editorial judgments, popularity, rights determinations, or platform metrics.
