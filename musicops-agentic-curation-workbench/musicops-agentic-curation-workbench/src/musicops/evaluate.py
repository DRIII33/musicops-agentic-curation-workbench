"""Offline-only evaluation; hidden labels join after operational pipeline execution."""
import pandas as pd
from sklearn.metrics import precision_score,recall_score,f1_score,confusion_matrix

def evaluate(decisions,requests):
    j=decisions.merge(requests[['request_id','ground_truth_eligible']],on='request_id',how='inner')
    s=j[j.request_type.isin(['ADD_TRACK','RESEQUENCE'])].copy(); y=s.ground_truth_eligible.astype(int); pred=s.decision_tier.eq('TIER_1').astype(int)
    fp=int(((y==0)&(pred==1)).sum()); n=int(pred.sum())
    return {'evaluation_scope':'synthetic ADD_TRACK and RESEQUENCE requests only','n_evaluated':int(len(s)),'precision_tier1':round(float(precision_score(y,pred,zero_division=0)),4),'recall_tier1':round(float(recall_score(y,pred,zero_division=0)),4),'f1_tier1':round(float(f1_score(y,pred,zero_division=0)),4),'false_auto_recommendations':fp,'tier1_recommendation_count':n,'false_recommendation_rate_among_tier1':round(fp/n,4) if n else 0.,'confusion_matrix_tn_fp_fn_tp':confusion_matrix(y,pred,labels=[0,1]).tolist(),'limitations':['Synthetic labels encode simplified eligibility, not editorial-quality truth.','Tier 1 means recommendation prepared for audit, never publication.','Metrics are not production performance or model calibration.']}
