import argparse,json,time
from pathlib import Path
from .data_generator import generate_dataset
from .orchestrator import run_workflow,build_review_queue
from .evaluate import evaluate

def main():
 p=argparse.ArgumentParser(); p.add_argument('--out',default='data/generated'); p.add_argument('--seed',type=int,default=42); p.add_argument('--requests',type=int,default=240); p.add_argument('--llm-summary',action='store_true',help='Enable optional Gemini evidence summaries; does not affect routing'); p.add_argument('--llm-limit',type=int,default=10); a=p.parse_args(); out=Path(a.out)
 d=generate_dataset(out,seed=a.seed,n_requests=a.requests); dec=run_workflow(d['requests'],d['tracks'],d['playlists']); dec['llm_summary']=''
 if a.llm_summary:
  from .llm_summary import summarize_evidence
  if a.llm_limit<0: p.error('--llm-limit must be zero or greater')
  for idx in dec.index[:a.llm_limit]:
   try: dec.at[idx,'llm_summary']=summarize_evidence(dec.at[idx,'evidence_json']); time.sleep(4.1)
   except Exception as exc: dec.at[idx,'llm_summary']=f'LLM_SUMMARY_ERROR: {exc}'
 dec.to_csv(out/'decision_ledger.csv',index=False); build_review_queue(dec).to_csv(out/'human_review_queue.csv',index=False)
 report=evaluate(dec,d['requests']); (out/'evaluation_report.json').write_text(json.dumps(report,indent=2)); print(json.dumps(report,indent=2)); print(f'Artifacts: {out.resolve()}')
if __name__=='__main__': main()
