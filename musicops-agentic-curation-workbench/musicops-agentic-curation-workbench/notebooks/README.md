# Google Colab

```python
!git clone https://github.com/YOUR_USERNAME/musicops-agentic-curation-workbench.git
%cd musicops-agentic-curation-workbench
!pip install -r requirements.txt
!pip install -e .
!python -m musicops.run_pipeline --out data/generated
!python -m unittest discover -s tests -v
```

Keep reusable logic in `src/musicops/`; use notebooks for exploration and visual QA, not as the only implementation.
