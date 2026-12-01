from pathlib import Path
import re
import pandas as pd
import streamlit as st
from search import BM25, FIELDS
from research import render
from poster import render_poster
from retro import style, titlebar, chart, folder_panel, display_source
FACETS = ["Visual Focus (rule-based)", "Academic Message (rule-based)", "Productivity Signals (rule-based)", "Content Presentation (rule-based)"]
ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title='StudyTok Explorer',layout='wide',initial_sidebar_state='expanded')
style()
@st.cache_data
def load():
    d=pd.read_csv(ROOT/'studytok_classified.csv',dtype=str).fillna('')
    assert d['Post ID'].is_unique
    d['Search text']=d[FIELDS].agg(' '.join,axis=1)
    d['Hashtags']=d['Caption / Hashtags'].map(lambda s:sorted(set(re.findall(r'#[\w]+',s.lower()))))
    d['Post medium']=d['TikTok Link'].map(lambda s:'Photo post' if '/photo/' in s else 'Video' if '/video/' in s else 'Unknown')
    return d
base=load(); df=base.copy()
titlebar()
MODES=['Presentation overview','About the project','Browse','BM25 search','Collection insights','Classification results','Retrieval evaluation','Browsing vs. searching','Evaluation guide']
MENU=dict(zip(MODES,['File · Overview','Project','Browse','Search','Collection','Classify','Evaluate','Compare','Help']))
if 'mode' not in st.session_state or st.session_state.mode not in MODES:
    st.session_state.mode=MODES[0]
mode=st.session_state.mode
folder_panel(MODES,mode)
with st.container(key='frontpage_menu'):
    menu_cols=st.columns([1.6,1,1,1,1.2,1.05,1.05,1.05,.7],gap='small')
    for col,target in zip(menu_cols,MODES):
        col.button(dict(zip(MODES,['Overview','Project','Browse','Search','Collection','Classify','Evaluate','Compare','Help']))[target],key='menu_'+target,type='primary' if target==mode else 'secondary',use_container_width=True,on_click=lambda t=target:st.session_state.update(mode=t))
st.html('<div class="retro-status"><b>View:</b> &nbsp; '+mode+' <span>307 records</span></div>')
filters={}; tags=[]
if mode in ['Browse','BM25 search','Collection insights']:
  with st.expander('Filters — open to narrow the collection',expanded=mode=='Browse'):
    if st.button('Reset all filters'):
        for k in list(st.session_state):
            if k.startswith(('filter_','query','page_')): del st.session_state[k]
        st.rerun()
    st.caption('OR within a facet · AND across facets')
    filters={}
    st.caption('Filters apply to Browse, BM25 search and Collection insights only.')
    for col,label in [('Browser Category','Primary purpose'),('Post medium','Post medium'),('Browser Label Source','Classification Method')]:
        counts=df[col].value_counts(); filters[col]=st.multiselect(label,sorted(counts.index),format_func=lambda x,c=counts,col=col:f'{display_source(x) if col == "Browser Label Source" else x} ({c[x]})',key='filter_'+col)
    tags=st.multiselect('Hashtags',sorted({t for row in df.Hashtags for t in row}),key='filter_tags')
    with st.expander('Research facets · exploratory rules'):
        for col in FACETS:
            df[col]=df[col].replace('','Unreviewed'); counts=df[col].value_counts(); filters[col]=st.multiselect(col,sorted(counts.index),format_func=lambda x,c=counts,col=col:f'{display_source(x) if col == "Browser Label Source" else x} ({c[x]})',key='filter_'+col)
        st.caption('Keyword-based exploratory labels; mixed and unclear are not validated categories.')
if mode=='Presentation overview':
    render_poster(base,FACETS)
    st.stop()
if mode in ['About the project','Classification results','Retrieval evaluation','Browsing vs. searching']:
    render(mode,base,FACETS)
    st.stop()
view=df.copy()
for col,sel in filters.items():
    if sel: view=view[view[col].isin(sel)]
if tags: view=view[view.Hashtags.map(lambda x:bool(set(x)&set(tags)))]
if mode=='Collection insights':
    st.subheader('Category distributions'); st.caption(f'{len(view)} matching posts; counts describe this collection, not all of TikTok.')
    chart('Primary purpose',view['Browser Category'].value_counts()); st.dataframe(pd.crosstab(view['Browser Category'],view['Browser Label Source'].map(display_source)))
    st.caption('Gray bars identify residual labels, not evidence of absence.')
    for i in range(0,len(FACETS),2):
        columns=st.columns(2)
        for pane,col in zip(columns,FACETS[i:i+2]):
            with pane: chart(col,view[col].value_counts())
    st.stop()
if mode=='Evaluation guide':
    st.subheader('Evaluate ranked retrieval')
    st.write('Run python evaluate.py prepare to produce top-10 results for each candidate query. Review the queries and independently judge the results in relevance_judgments.csv (0 = not relevant, 1 = relevant). Run python evaluate.py score after completing judgments. Precision@5 and @10 are computed only for fully judged cutoffs. AP@10 uses a truncated, judged-result denominator; full-corpus MAP requires exhaustive judgments.')
    st.write('For classification error analysis, open classification_errors.csv from your notebook and use Post ID to inspect actual posts. Record your own explanations.')
    st.stop()
query=st.text_input('Search by words or phrases',placeholder='exam stress, study timer, library',key='query') if mode=='BM25 search' else ''
if query.strip():
    view['BM25 score']=pd.Series(BM25(df['Search text']).scores(query),index=df.index).loc[view.index]
    view=view[view['BM25 score']>0].sort_values('BM25 score',ascending=False,kind='stable')
st.subheader(f'{len(view)} matching posts')
st.caption('Ranked by BM25' if query.strip() else 'Browse in collection order')
if not len(view): st.info('No matching posts. Try changing your filters or query.'); st.stop()
import hashlib
key=hashlib.sha1(('|'.join(view['Post ID'])+query).encode()).hexdigest()[:12]
page=st.number_input('Page',1,(len(view)+11)//12,1,key='page_'+key)
st.caption(f'Showing {(page-1)*12+1}–{min(page*12,len(view))} of {len(view)}')
cols=st.columns(2)
for i,(_,r) in enumerate(view.iloc[(page-1)*12:page*12].iterrows()):
    with cols[i%2].container(border=True):
        st.caption(f"{r['Post ID']}  ·  {r['Post medium']}")
        st.markdown('**'+r['Browser Category']+'**')
        st.write(r['Video Text'] or 'No recorded overlay text')
        st.caption(r['Caption / Hashtags'] or 'No recorded caption')
        st.write(r['Short Visual Description'])
        st.caption('Classification method: '+display_source(r['Browser Label Source']))
        if r['Duplicate link flag']: st.caption(r['Duplicate link flag'])
        if r['Prediction Confidence']: st.caption(f"Model probability: {float(r['Prediction Confidence']):.1%} (uncalibrated)")
        if query.strip(): st.caption(f"BM25 score: {r['BM25 score']:.2f}")
        with st.expander('Research facets'):
            for col in FACETS: st.write(f'{col}: {r[col]}')
        if r['TikTok Link'].startswith(('https://www.tiktok.com/','https://tiktok.com/','https://vm.tiktok.com/')): st.link_button('Open original post',r['TikTok Link'])
        else: st.caption('Original link unavailable')
st.download_button('Export matching posts',view.drop(columns=['Hashtags','Search text']).assign(**{'Browser Label Source':view['Browser Label Source'].map(display_source)}).to_csv(index=False),'studytok_results.csv','text/csv')
st.caption('The project author reports reviewing reference labels; evaluation uses the bundled label snapshot. Rule-based facets and model predictions are exploratory, not ground truth. Search indexes descriptive text only. Four records have duplicate links requiring review.')
