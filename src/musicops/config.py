from dataclasses import dataclass
@dataclass(frozen=True)
class Settings:
    seed:int=42; n_tracks:int=600; n_playlists:int=24; n_requests:int=240
    tier1_min_score:float=.82; tier2_min_score:float=.55
    dataset_version:str='synthetic_v1'; ruleset_version:str='curation_rules_v1.0.0'
    prompt_version:str='decision_brief_v1.0.0'
SETTINGS=Settings()
