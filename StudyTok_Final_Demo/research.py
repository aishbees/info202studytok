from pathlib import Path
import pandas as pd
import streamlit as st
from retro import chart, readable_table
ROOT=Path(__file__).resolve().parent
CATS=['Making Studying Visually Recognizable','Performing Productivity','Motivating Academic Action']
SHORT=dict(zip(CATS,['Visual recognition','Productivity','Motivation']))
def read(name):
    return pd.read_csv(ROOT/name).fillna('')
def post_detail(base, pid):
    r=base.loc[base['Post ID'].eq(pid)].iloc[0]
    st.caption(pid)
    st.write(r['Video Text'] or 'No recorded overlay text')
    st.write(r['Short Visual Description'])
    st.caption(r['Caption / Hashtags'])
    if r['TikTok Link'].startswith(('https://www.tiktok.com/','https://tiktok.com/','https://vm.tiktok.com/')):
        st.link_button('Original TikTok',r['TikTok Link'])
def results():
    j=read('relevance_judgments.csv'); j['Rank']=j['Rank'].astype(int)
    j['Relevant (0/1)']=pd.to_numeric(j['Relevant (0/1)'],errors='coerce')
    metrics=[]
    for q,g in j.groupby('Query',sort=False):
        y=g.sort_values('Rank')['Relevant (0/1)'].tolist()
        if len(y)!=10 or any(v not in (0,1) for v in y): continue
        n=sum(y); ap=sum(sum(y[:i+1])/(i+1) for i,v in enumerate(y) if v)/n if n else 0
        metrics.append({'Query':q,'Precision@5':sum(y[:5])/5,'Precision@10':n/10,'Pool AP@10':ap,'Relevant':int(n)})
    return j,pd.DataFrame(metrics)
def render(mode,base,facets):
    if mode=='About the project':
        st.subheader('Beyond the hashtag')
        st.markdown('**Research question:** How can a faceted organizing system support exploration of StudyTok beyond hashtags, and what distinctions become visible or obscured?')
        st.write('This collection records TikTok overlay text, captions and hashtags, and short visual descriptions. It explores academic aesthetics, displayed productivity and motivational messaging.')
        a,b,c=st.columns(3); a.metric('Records',len(base)); b.metric('Manually classified',base['Axial Category'].ne('').sum()); c.metric('Model-predicted',base['Browser Label Source'].eq('model').sum())
        st.subheader('Organization and methods')
        for cat in CATS: st.markdown('**'+cat+'**')
        st.write('Four additional facets: '+', '.join(x.replace(' (rule-based)','') for x in facets)+'. The rules detect descriptive cues; multiple matches or missing cues frequently yield residual values.')
        st.markdown('**Pipeline:** Collection → descriptive metadata → taxonomy → TF-IDF + logistic regression / rule-based facets → faceted browser and BM25 → evaluation.')
        st.subheader('INFO 202 discussion prompts')
        st.table(pd.DataFrame([['Glushko','What purpose does the organizing system serve?'],['Hearst','How do independent facets support exploration?'],['Lakoff','Where do categories have overlapping characteristics?'],['Bowker & Star','What meanings disappear when a post receives one primary category?']],columns=['Concept','Question']))
        st.subheader('Research Limitations')
        st.write('Convenience collection; not a representative sample of all StudyTok. Four records share links in two pairs. The 200 reference labels were reviewed by the project author. The evaluation uses the saved label set. Earlier coding received AI assistance. Additional facets are unvalidated keyword rules. Retrieval judgments were AI-assisted using recorded content, not original-video inspection. All reported evaluations are exploratory. Check course AI policy and disclose actual use.')
    elif mode=='Classification results':
        h=read('heldout_predictions.csv'); e=h[h['Reference Category']!=h['Predicted Category']]; m=read('classification_metrics.csv'); macro=float(m.loc[m.iloc[:,0].eq('macro avg'),'f1-score'].iloc[0]); a,b,c=st.columns(3); a.metric('Agreement',f'{1-len(e)/len(h):.1%}'); b.metric('Macro F1',f'{macro:.1%}'); c.metric('Disagreements',len(e))
        st.caption('Held-out evaluation against saved, author-reviewed reference labels (160 train / 40 test). TF-IDF unigrams and bigrams; balanced logistic regression.')
        a,b=st.columns(2); a.image(str(ROOT/'confusion_matrix.png'),caption='Rows: reference labels; columns: predictions.'); b.dataframe(m,hide_index=True,use_container_width=True)
        st.subheader('Inspect classification disagreements'); pid=st.selectbox('Post ID',e['Post ID'].tolist()); r=e[e['Post ID'].eq(pid)].iloc[0]; st.write('Reference: **'+r['Reference Category']+'**'); st.write('Prediction: **'+r['Predicted Category']+'**'); post_detail(base,pid)
        st.info('Discussion: Which cues support each category? Does the disagreement reflect ambiguity, missing context, or a model error? These explanations require investigation.')
        display=e.copy()
        if 'Reference Source' in display.columns:
            display['Reference Source']=display['Reference Source'].replace('existing unverified labels — exploratory only','Manually Reviewed Classification')
        display=display.rename(columns={'Reference Source':'Classification Source','Reference Category':'Manual Category','Predicted Category':'Model-Predicted Category'})
        st.dataframe(display,hide_index=True,use_container_width=True)
    elif mode=='Retrieval evaluation':
        j,m=results(); st.subheader('BM25 retrieval performance')
        if m.empty: st.warning('No fully judged queries.'); return
        a,b,c=st.columns(3); a.metric('Mean P@5',f"{m['Precision@5'].mean():.1%}"); b.metric('Mean P@10',f"{m['Precision@10'].mean():.1%}"); c.metric('Mean pool AP@10',f"{m['Pool AP@10'].mean():.1%}")
        st.caption('AI-assisted binary judgments based on recorded text, captions and descriptions. Pool AP@10 is conditional on the retrieved ten, not full-corpus MAP.')
        a,b=st.columns(2)
        with a: chart('Precision@5',m.set_index('Query')['Precision@5']*100,percent=True)
        with b: chart('Precision@10',m.set_index('Query')['Precision@10']*100,percent=True)
        readable_table(m.assign(**{c:m[c].map(lambda v:f'{v:.1%}') for c in ['Precision@5','Precision@10','Pool AP@10']}))
        q=st.selectbox('Inspect a query',j.Query.unique()); g=j[j.Query.eq(q)].sort_values('Rank'); st.dataframe(g[['Rank','Post ID','BM25 score','Relevant (0/1)','Video Text','Short Visual Description']],hide_index=True,use_container_width=True)
        st.download_button('Download relevance judgments',j.to_csv(index=False),'relevance_judgments.csv','text/csv')
    elif mode=='Browsing vs. searching':
        j,m=results(); st.subheader('Two ways to discover StudyTok')
        cases=[('study timer',facets[2],'Duration'),('aesthetic desk',facets[0],'Study Workspace'),('academic pressure',facets[1],'Fear of Failure'),('grades motivation',facets[2],'Academic Performance')]
        table=[]
        for q,col,val in cases:
            g=j[j.Query.eq(q)]; f=base[base[col].eq(val)]; p=m[m.Query.eq(q)]; table.append({'Query':q,'Facet value':val,'BM25 P@10':float(p['Precision@10'].iloc[0]) if len(p) else None,'Facet matches':len(f),'Overlap with top 10':len(set(g['Post ID'])&set(f['Post ID']))})
        readable_table(pd.DataFrame(table)); st.caption('Facet counts and overlap are not precision. Filters are not equivalent to query intent (especially fear of failure vs. academic pressure).')
        q=st.selectbox('Compare information needs',[x[0] for x in cases]); _,col,val=next(x for x in cases if x[0]==q); g=j[j.Query.eq(q)].sort_values('Rank'); f=base[base[col].eq(val)]; a,b=st.columns(2)
        with a:
            st.markdown('**Ranked search — top 10**'); readable_table(g[['Rank','Post ID','Relevant (0/1)','Video Text']])
        with b:
            st.markdown('**Facet — '+val+'**'); readable_table(f[['Post ID','Video Text']])
        ids=list(dict.fromkeys(list(g['Post ID'])+list(f['Post ID']))); pid=st.selectbox('Inspect a result',ids); post_detail(base,pid)
        st.info('Compare what appears in one result set but not the other. The facet results have not been independently judged, so this is a discovery comparison, not a comparative precision test.')
