"""Inspectable specialist decision-support agents; no live LLM inference."""
from dataclasses import dataclass,asdict
import pandas as pd
@dataclass
class AgentResult:
    agent_name:str; score:float; status:str; rationale:str; evidence:list; risk_flags:list
    def to_dict(self): return asdict(self)
class IntakeAgent:
    def run(self,r):
        req=['request_id','request_type','playlist_id','candidate_track_id','request_reason']; missing=[x for x in req if pd.isna(r.get(x))]
        return AgentResult('intake',0.0 if missing else 1.0,'INCOMPLETE' if missing else 'READY',f'Missing: {missing}' if missing else 'Required request fields present.',[f"request_type={r.get('request_type')}"],['MISSING_REQUIRED_CONTEXT'] if missing else [])
class ResearchAgent:
    def run(self,t,p):
        flags=[]
        if t.metadata_status!='verified': flags.append('METADATA_NOT_VERIFIED')
        if t.rights_status=='unknown': flags.append('RIGHTS_STATUS_UNKNOWN')
        if p.target_region not in str(t.available_regions).split('|'): flags.append('REGION_NOT_AVAILABLE')
        score=max(0.,1-.30*len(flags)); ev=[f'track_genre={t.primary_genre}',f'track_mood={t.mood}',f'metadata_status={t.metadata_status}',f'rights_status={t.rights_status}',f'target_region={p.target_region}',f'region_available={p.target_region in str(t.available_regions).split("|")}']
        return AgentResult('research',score,'EVIDENCE_GAP' if flags else 'EVIDENCE_READY','Catalog and availability evidence assembled.',ev,flags)
class CurationAnalysisAgent:
    def run(self,t,p,typ):
        if typ in ('REMOVE_TRACK','INVESTIGATE'): return AgentResult('curation_analysis',.65,'EDITORIAL_JUDGMENT','Removal and investigation require playlist context and editorial intent.',['human editorial assessment required'],[])
        gm=t.primary_genre==p.target_genre; mm=t.mood in str(p.target_moods).split('|'); q=float(t.editorial_quality_score); m=float(t.recent_momentum)
        score=.45*gm+.20*mm+.20*q+.15*m
        return AgentResult('curation_analysis',round(score,4),'ASSESSED','Genre/mood and proxy signals assessed.',[f'genre_match={gm}',f'mood_match={mm}',f'quality_proxy={q:.3f}',f'momentum_proxy={m:.3f}'],[])
class RiskPolicyAgent:
    def run(self,t,p):
        f=[]
        if t.rights_status=='restricted': f.append('RIGHTS_RESTRICTED')
        elif t.rights_status=='unknown': f.append('RIGHTS_UNVERIFIED')
        if p.target_region not in str(t.available_regions).split('|'): f.append('TERRITORY_UNAVAILABLE')
        if p.explicit_policy=='CLEAN_ONLY' and bool(t.is_explicit): f.append('EXPLICIT_POLICY_CONFLICT')
        if t.metadata_status=='conflict': f.append('METADATA_CONFLICT')
        return AgentResult('risk_policy',min(1.,.35*len(f)),'FLAGGED' if f else 'NO_FLAGS','Configured risk controls evaluated.',[f'rights={t.rights_status}',f'explicit_policy={p.explicit_policy}',f'is_explicit={bool(t.is_explicit)}'],f)
