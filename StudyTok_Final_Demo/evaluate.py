"""Prepare a top-10 BM25 judgment pool and score independently supplied judgments."""
import argparse
from pathlib import Path
import pandas as pd
from search import BM25,FIELDS
ROOT=Path(__file__).resolve().parent
J=ROOT/'relevance_judgments.csv'
Q=ROOT/'queries.csv'
def prepare():
    if J.exists(): raise SystemExit('Judgment file already exists; rename it before regenerating to avoid overwriting work.')
    df=pd.read_csv(ROOT/'studytok_classified.csv',dtype=str).fillna(''); ix=BM25(df[FIELDS].agg(' '.join,axis=1)); queries=pd.read_csv(Q,dtype=str).fillna(''); rows=[]
    for _,q in queries.iterrows():
        ranked=sorted(enumerate(ix.scores(q['Query'])),key=lambda x:-x[1])[:10]
        for rank,(i,s) in enumerate(ranked,1):
            r=df.iloc[i]; rows.append({'Query ID':q['Query ID'],'Query':q['Query'],'Rank':rank,'Post ID':r['Post ID'],'BM25 score':s,**{c:r[c] for c in ['TikTok Link',*FIELDS]},'Relevant (0/1)':''})
    pd.DataFrame(rows).to_csv(J,index=False); print(f'Created {len(rows)} rows in {J.name}. Fill each judgment yourself.')
def score():
    d=pd.read_csv(J,dtype=str).fillna(''); rows=[]
    for q,g in d.groupby('Query ID',sort=False):
        g=g.assign(Rank=g.Rank.astype(int)).sort_values('Rank'); y=g['Relevant (0/1)'].tolist(); out={'Query ID':q,'Query':g.Query.iloc[0]}
        for k in [5,10]: out[f'P@{k}']=sum(int(a) for a in y[:k])/k if len(y)>=k and all(a in ['0','1'] for a in y[:k]) else None
        out['Judged'] = sum(a in ['0','1'] for a in y)
        # Conditional AP among the judged top 10; not full-corpus AP.
        if len(y)==10 and all(a in ['0','1'] for a in y):
            ys=list(map(int,y)); out['Pool AP@10']=sum(sum(ys[:i+1])/(i+1)*a for i,a in enumerate(ys))/sum(ys) if sum(ys) else 0.0
        else: out['Pool AP@10']=None
        rows.append(out)
    result=pd.DataFrame(rows); result.to_csv(ROOT/'retrieval_metrics.csv',index=False); print(result.to_string(index=False)); print('\nMeans over completed queries only:\n',result[['P@5','P@10','Pool AP@10']].mean()); print('Pool AP is conditional on the top 10, not full-corpus MAP.')
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('action',choices=['prepare','score']); a=p.parse_args(); (prepare if a.action=='prepare' else score)()
