"""Reproducible synthetic dataset; no audio, lyrics, or proprietary platform data."""
import random
from datetime import date,timedelta
from pathlib import Path
import pandas as pd
GENRES=['pop','indie','hip-hop','r&b','electronic','rock','country','jazz','latin','ambient']
MOODS=['upbeat','reflective','energetic','calm','romantic','dark','hopeful']
REGIONS=['US','CA','GB','AU','DE','MX']

def generate_dataset(out_dir='data/generated',seed=42,n_tracks=600,n_playlists=24,n_requests=240):
    rng=random.Random(seed); out=Path(out_dir); out.mkdir(parents=True,exist_ok=True)
    artists=[{'artist_id':f'ART{i+1:04d}','artist_name':f'Artist {i+1:03d}','primary_genre':rng.choice(GENRES),'market_tier':rng.choice(['emerging','mid','established'])} for i in range(90)]
    tracks=[]
    for i in range(n_tracks):
        a=rng.choice(artists); genre=a['primary_genre'] if rng.random()<.72 else rng.choice(GENRES)
        tracks.append({'track_id':f'TRK{i+1:05d}','artist_id':a['artist_id'],'artist_name':a['artist_name'],'track_title':f'Track {i+1:04d}','primary_genre':genre,'mood':rng.choice(MOODS),'release_date':(date(2017,1,1)+timedelta(days=rng.randint(0,3600))).isoformat(),'is_explicit':rng.random()<.18,'metadata_status':rng.choices(['verified','pending','conflict'],[.82,.13,.05])[0],'rights_status':rng.choices(['cleared','unknown','restricted'],[.88,.08,.04])[0],'available_regions':'|'.join(rng.sample(REGIONS,rng.randint(2,6))),'editorial_quality_score':round(rng.uniform(.45,.99),3),'recent_momentum':round(rng.random(),3),'source_provenance':'synthetic_seeded'})
    playlists=[]
    for i in range(n_playlists):
        g=rng.choice(GENRES); playlists.append({'playlist_id':f'PLY{i+1:03d}','playlist_name':f'{g.title()} Discovery {i+1:02d}','editorial_brief':f'Discover compelling {g} tracks with a {rng.choice(MOODS)} mood.','target_genre':g,'target_moods':'|'.join(rng.sample(MOODS,2)),'target_region':rng.choice(REGIONS),'explicit_policy':rng.choice(['ALLOW','CLEAN_ONLY']),'max_new_artist_share':.35,'business_priority':rng.choice(['P1','P2','P3']),'playlist_owner':f'Editorial Team {rng.randint(1,6)}'})
    requests=[]
    for i in range(n_requests):
        p=rng.choice(playlists); t=rng.choice(tracks); typ=rng.choice(['ADD_TRACK','REMOVE_TRACK','RESEQUENCE','INVESTIGATE'])
        genre=t['primary_genre']==p['target_genre']; mood=t['mood'] in p['target_moods'].split('|')
        rights=t['rights_status']=='cleared' and p['target_region'] in t['available_regions'].split('|')
        explicit=p['explicit_policy']!='CLEAN_ONLY' or not t['is_explicit']; metadata=t['metadata_status']=='verified'
        truth=(rng.random()<.80) if typ=='REMOVE_TRACK' else ((rng.random()<.50) if typ=='INVESTIGATE' else genre and (mood or rng.random()<.25) and rights and explicit and metadata)
        requests.append({'request_id':f'REQ{i+1:05d}','request_type':typ,'playlist_id':p['playlist_id'],'candidate_track_id':t['track_id'],'requester_team':rng.choice(['Editorial','Partner Ops','Artist Curation','Programming']),'request_priority':rng.choice(['P1','P2','P3']),'request_created_at':(date(2026,1,1)+timedelta(days=rng.randint(0,350))).isoformat(),'request_reason':f'{typ.lower().replace("_"," ")} request for {p["playlist_name"]}.','source_reference':f'SYNTH-{i+1:05d}','ground_truth_eligible':bool(truth)})
    frames={'artists':pd.DataFrame(artists),'tracks':pd.DataFrame(tracks),'playlists':pd.DataFrame(playlists),'requests':pd.DataFrame(requests)}
    for n,df in frames.items(): df.to_csv(out/f'{n}.csv',index=False)
    # Operational-safe requests file excludes hidden evaluation labels.
    frames['requests'].drop(columns=['ground_truth_eligible']).to_csv(out/'requests_operational.csv',index=False)
    return frames
if __name__=='__main__': generate_dataset()
