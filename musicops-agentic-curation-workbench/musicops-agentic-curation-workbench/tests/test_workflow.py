import json,tempfile,unittest
from pathlib import Path
from musicops.data_generator import generate_dataset
from musicops.orchestrator import run_workflow,build_review_queue
from musicops.evaluate import evaluate
class WorkflowTests(unittest.TestCase):
 def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.d=generate_dataset(Path(self.tmp.name),seed=7,n_tracks=80,n_playlists=8,n_requests=40)
 def tearDown(self): self.tmp.cleanup()
 def test_count(self): self.assertEqual(len(self.d['requests']),40)
 def test_all_requests_routed(self):
  x=run_workflow(self.d['requests'],self.d['tracks'],self.d['playlists']); self.assertEqual(len(x),40); self.assertTrue(x.decision_tier.isin(['TIER_1','TIER_2','TIER_3']).all())
 def test_risk_never_tier1(self):
  x=run_workflow(self.d['requests'],self.d['tracks'],self.d['playlists']); self.assertFalse(((x.risk_flags.fillna('')!='')&(x.decision_tier=='TIER_1')).any())
 def test_queue_open(self):
  x=build_review_queue(run_workflow(self.d['requests'],self.d['tracks'],self.d['playlists'])); self.assertTrue((x.review_status=='OPEN').all()); self.assertTrue((x.reviewer_id=='').all())
 def test_eval_bounded(self):
  x=run_workflow(self.d['requests'],self.d['tracks'],self.d['playlists']); e=evaluate(x,self.d['requests']); self.assertTrue(0<=e['precision_tier1']<=1); self.assertIn('synthetic',e['evaluation_scope'])
 def test_evidence_json(self):
  x=run_workflow(self.d['requests'],self.d['tracks'],self.d['playlists']); self.assertTrue(all(isinstance(json.loads(v),list) for v in x.evidence_json.head(5)))
if __name__=='__main__': unittest.main()
