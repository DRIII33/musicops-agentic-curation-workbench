import json
from datetime import datetime, timezone
import pandas as pd
from .agents import IntakeAgent,ResearchAgent,CurationAnalysisAgent,RiskPolicyAgent
from .config import SETTINGS

def run_workflow(requests,tracks,playlists):
    tm=tracks.set_index('track_id',drop=False); pm=playlists.set_index('playlist_id',drop=False)
    agents=[IntakeAgent(),ResearchAgent(),CurationAnalysisAgent(),RiskPolicyAgent()]; out=[]
    for _,r in requests.iterrows():
        if r.candidate_track_id not in tm.index or r.playlist_id not in pm.index:
            out.append({'request_id':r.request_id,'request_type':r.request_type,'playlist_id':r.playlist_id,'candidate_track_id':r.candidate_track_id,'request_priority':r.get('request_priority','P3'),'requester_team':r.get('requester_team',''),'request_created_at':r.get('request_created_at',''),'request_reason':r.get('request_reason',''),'decision_tier':'TIER_3','routing_reason':'REFERENCE_NOT_FOUND','recommendation_score':0.,'risk_score':1.,'risk_flags':'REFERENCE_NOT_FOUND','evidence_json':'[]','review_status':'OPEN','ruleset_version':SETTINGS.ruleset_version}); continue
        t=tm.loc[r.candidate_track_id]; p=pm.loc[r.playlist_id]
        results=[agents[0].run(r),agents[1].run(t,p),agents[2].run(t,p,str(r.request_type)),agents[3].run(t,p)]
        flags=sorted(set(results[1].risk_flags+results[3].risk_flags)); risk=max(results[3].score,.4 if results[1].risk_flags else 0.)
        score=round(.35*results[1].score+.65*results[2].score,4)
        if results[0].status!='READY': tier,reason='TIER_3','INCOMPLETE_REQUEST'
        elif flags or risk>0: tier,reason='TIER_3','RISK_OR_POLICY_ESCALATION'
        elif score>=SETTINGS.tier1_min_score: tier,reason='TIER_1','LOW_RISK_RECOMMENDATION'
        else: tier,reason='TIER_2','EDITORIAL_REVIEW_REQUIRED'
        out.append({'request_id':r.request_id,'request_type':r.request_type,'playlist_id':r.playlist_id,'candidate_track_id':r.candidate_track_id,'request_priority':r.get('request_priority','P3'),'requester_team':r.get('requester_team',''),'request_created_at':r.get('request_created_at',''),'request_reason':r.get('request_reason',''),'decision_tier':tier,'routing_reason':reason,'recommendation_score':score,'risk_score':risk,'risk_flags':'|'.join(flags),'evidence_json':json.dumps([x.to_dict() for x in results],sort_keys=True),'review_status':'PENDING_AUDIT' if tier=='TIER_1' else 'OPEN','reviewer_decision':'','reviewer_id':'','reviewed_at':'','ruleset_version':SETTINGS.ruleset_version,'prompt_version':SETTINGS.prompt_version,'processed_at':datetime.now(timezone.utc).isoformat()})
    return pd.DataFrame(out)

def build_review_queue(decisions):
    q=decisions[decisions.decision_tier.isin(['TIER_2','TIER_3'])].copy(); q['review_status']='OPEN'
    for c in ['reviewer_decision','reviewer_id','review_notes','reviewed_at']: q[c]=''
    if 'request_priority' in q.columns:
        q['_priority_order']=q.request_priority.map({'P1':0,'P2':1,'P3':2}).fillna(3)
        q=q.sort_values(['_priority_order','risk_score'],ascending=[True,False]).drop(columns=['_priority_order'])
    return q
