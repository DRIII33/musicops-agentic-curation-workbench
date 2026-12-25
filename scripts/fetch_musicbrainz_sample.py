"""Fetch a small MusicBrainz recording metadata sample with polite rate limiting.

Use only for personal/non-commercial portfolio exploration unless you have secured
appropriate commercial licensing. Core MusicBrainz data is CC0; supplementary data
has separate terms. Set a real contact address in the User-Agent before execution.
"""
import argparse, json, time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import pandas as pd

BASE='https://musicbrainz.org/ws/2/recording/'

def fetch(query,limit,contact,outfile):
    if '@' not in contact:
        raise ValueError('Provide a real contact email for the MusicBrainz User-Agent.')
    rows=[]
    for offset in range(0,limit, min(100,limit)):
        n=min(100,limit-offset)
        params=urlencode({'query':query,'fmt':'json','limit':n,'offset':offset})
        req=Request(BASE+'?'+params,headers={'User-Agent':f'MusicOpsCurationWorkbench/1.0 ({contact})','Accept':'application/json'})
        with urlopen(req,timeout=30) as response: payload=json.loads(response.read().decode('utf-8'))
        retrieved=datetime.now(timezone.utc).isoformat()
        for rec in payload.get('recordings',[]):
            credits=rec.get('artist-credit',[])
            artist_names=[]
            for item in credits:
                if isinstance(item,dict) and 'artist' in item: artist_names.append(item['artist'].get('name',''))
                elif isinstance(item,str): artist_names.append(item)
            releases=rec.get('releases',[])
            rows.append({'mbid':rec.get('id'),'recording_title':rec.get('title'),
                         'artist_names':' '.join(x for x in artist_names if x),
                         'first_release_date':rec.get('first-release-date'),
                         'length_ms':rec.get('length'),
                         'release_count':len(releases),'source':'MusicBrainz API',
                         'source_url':f"https://musicbrainz.org/recording/{rec.get('id')}",
                         'retrieved_at_utc':retrieved,'license_note':'Verify field-level license before redistribution.'})
        if offset+n < limit: time.sleep(1.1)  # <= one request per second
    df=pd.DataFrame(rows).drop_duplicates(subset=['mbid'])
    Path(outfile).parent.mkdir(parents=True,exist_ok=True); df.to_csv(outfile,index=False)
    return df

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--query',required=True,help='MusicBrainz recording search query'); p.add_argument('--limit',type=int,default=100); p.add_argument('--contact',required=True,help='Contact email included in User-Agent'); p.add_argument('--out',default='data/real_metadata/musicbrainz_recordings.csv'); a=p.parse_args()
    if a.limit<1 or a.limit>1000: p.error('--limit must be between 1 and 1000')
    print(f'Fetched {len(fetch(a.query,a.limit,a.contact,a.out))} records to {a.out}')
