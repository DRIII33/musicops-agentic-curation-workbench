"""Optional Gemini evidence summarizer. It cannot change scores, flags, or routing.

Enable only with GEMINI_API_KEY and explicit --llm-summary CLI option. Keep requests
synthetic or otherwise approved. The provider response is a narrative aid only.
"""
import json, os
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

def summarize_evidence(evidence_json, model=None, timeout=25):
    key=os.getenv('GEMINI_API_KEY')
    if not key: raise RuntimeError('GEMINI_API_KEY is not set')
    model=model or os.getenv('GEMINI_MODEL','gemini-2.5-flash')
    evidence=json.loads(evidence_json)
    prompt=('Summarize only the supplied structured evidence for a human music-content '
            'operations reviewer. Do not invent facts, rights conclusions, or editorial '
            'decisions. State key evidence, unresolved issues, and why human review may '
            'be needed. Maximum 90 words. Evidence JSON:\n'+json.dumps(evidence,ensure_ascii=False))
    url=f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}'
    body={'contents':[{'role':'user','parts':[{'text':prompt}]}],
          'generationConfig':{'temperature':0.1,'maxOutputTokens':180}}
    req=Request(url,data=json.dumps(body).encode(),headers={'Content-Type':'application/json'},method='POST')
    try:
        with urlopen(req,timeout=timeout) as response: payload=json.loads(response.read().decode())
    except HTTPError as exc:
        raise RuntimeError(f'Gemini HTTP request failed with status {exc.code}; check quota, model access, and API configuration.') from None
    except (URLError,TimeoutError):
        raise RuntimeError('Gemini network request failed or timed out.') from None
    try: summary=payload['candidates'][0]['content']['parts'][0]['text'].strip()
    except (KeyError,IndexError,TypeError) as exc: raise RuntimeError('Unexpected Gemini response structure') from exc
    if not summary: raise RuntimeError('Gemini returned an empty summary')
    return summary[:1200]
