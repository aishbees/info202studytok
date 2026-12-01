from pathlib import Path
import pandas as pd
import streamlit as st
from research import CATS, SHORT, read, results
ROOT=Path(__file__).resolve().parent

def render_poster(base, facets):
    h=read('heldout_predictions.csv'); h['Match']=h['Reference Category'].eq(h['Predicted Category'])
    pred=base[base['Browser Label Source'].eq('model')]
    j,m=results()
    st.markdown('''<div style="background:#e7ece2;color:#233e32;padding:24px 28px;border-radius:14px;border-left:6px solid #547960"><small>INFO 202 · RESEARCH DEMONSTRATION</small><h1 style="margin:8px 0;font-size:2.6rem!important">Beyond the hashtag</h1><p style="font-size:1.2rem;margin:0">Organizing the culture of studying on TikTok</p></div>''',unsafe_allow_html=True)
    st.markdown('**Research question:** How can faceted classification reveal distinctions in StudyTok that hashtags alone do not capture?')
    a,b,c,d=st.columns(4); a.metric('Collection',len(base)); b.metric('Reference labels',base['Axial Category'].ne('').sum()); c.metric('New model labels',len(pred)); d.metric('Held-out agreement',f"{h.Match.mean():.1%}")
    st.header('01 · From observations to an organizing system')
    st.write('The same hashtag can describe an aesthetic desk, evidence of hours worked, or a message urging students to study. The taxonomy separates these meanings.')
    for col,cat,desc in zip(st.columns(3),CATS,['Aestheticizing academic work; displaying study labor.','Making productivity measurable; constructing the disciplined student.','Motivating through pressure and aspiration.']):
        with col.container(border=True):
            st.markdown('**'+cat+'**'); st.write(desc)
    st.caption('Collection → overlay text, captions and visual descriptions → grounded codes → axial categories → four additional rule-based facets: visual focus, academic message, productivity signals and content presentation.')
    st.header('02 · Do the model and reference labels agree?')
    st.markdown('**160 training examples + 40 held-out test examples → TF-IDF (one- and two-word features) + logistic regression.** After evaluation, the model was retrained on all 200 reference labels to classify 107 additional records.')
    a,b,c=st.columns(3); a.metric('Matching labels',int(h.Match.sum())); b.metric('Disagreements',int((~h.Match).sum())); c.metric('Macro F1',f"{float(read('classification_metrics.csv').loc[lambda x:x.iloc[:,0].eq('macro avg'),'f1-score'].iloc[0]):.1%}")
    st.progress(float(h.Match.mean()),text=f'{int(h.Match.sum())} of {len(h)} predictions agree with the reference labels')
    a,b=st.columns([1,1])
    with a:
        st.image(str(ROOT/'confusion_matrix.png'),caption='Rows = reference categories; columns = model predictions. Diagonal = agreement.')
    with b:
        st.markdown('**Where categories blur**')
        st.write('Motivation and productivity can coexist: a video may display academic labor while urging viewers to work harder. This is a plausible interpretation of disagreements, not proof of what features caused them.')
        st.markdown('**New predictions (107 records)**')
        counts=pred['Predicted Category'].value_counts().reindex(CATS,fill_value=0)
        for cat,n in counts.items():
            st.caption(f'{cat} — {n}'); st.progress(float(n/len(pred)))
    st.subheader('See the actual reference label and model prediction side by side')
    opts=['Disagreements only','All 40 test posts','Matching labels only']
    choice=st.radio('Comparison subset',opts,horizontal=True,key='poster_subset')
    show=h if choice==opts[1] else h[h.Match.eq(choice==opts[2])]
    compare=show[['Post ID','Reference Category','Predicted Category']].copy(); compare['Outcome']=show.Match.map({True:'Match',False:'Disagreement'})
    st.dataframe(compare,hide_index=True,use_container_width=True)
    pid=st.selectbox('Inspect an example',show['Post ID'].tolist(),index=show['Post ID'].tolist().index('ST81') if 'ST81' in show['Post ID'].tolist() else 0,key='poster_case')
    r=show.loc[show['Post ID'].eq(pid)].iloc[0]
    a,b=st.columns(2)
    with a.container(border=True): st.caption('REFERENCE LABEL'); st.markdown('**'+r['Reference Category']+'**')
    with b.container(border=True): st.caption('MODEL PREDICTION'); st.markdown('**'+r['Predicted Category']+'**')
    st.markdown('**Recorded overlay:** '+str(r['Video Text'] or '(none recorded)'))
    st.write(r['Short Visual Description'])
    notes={'ST81':'The act of studying supports productivity; the phrase “lock in” supports motivation.','ST163':'The productivity tool and aesthetic workspace provide competing cues.','ST44':'Visible academic work and fear-based motivation coexist.','ST159':'Exam-related humor and visible study materials may suggest different categories.'}
    if pid in notes: st.info(notes[pid])
    st.download_button('Download all 40 comparisons',h.to_csv(index=False),'heldout_comparison.csv','text/csv',key='poster_download')
    with st.expander('Inspect the 107 newly classified records'):
        p=pred[['Post ID','Predicted Category','Prediction Confidence','Video Text']].copy(); p['Prediction Confidence']=pd.to_numeric(p['Prediction Confidence'],errors='coerce').map(lambda x:f'{x:.1%}')
        st.dataframe(p,hide_index=True,use_container_width=True)
        st.caption('Model probabilities are uncalibrated. These records have no reference label in this evaluation.')
    st.header('03 · Two ways to discover StudyTok')
    a,b=st.columns(2)
    with a.container(border=True):
        st.markdown('**Faceted browsing · explore by concept**'); st.write('Combine dimensions with AND across facets and OR within a facet.'); st.button('Open live faceted browser',on_click=lambda:st.session_state.update(mode='Browse'),key='poster_browse')
    with b.container(border=True):
        st.markdown('**BM25 · search by words**'); st.write('Rank descriptions by term frequency, rarity and document length.'); st.button('Open live BM25 search',on_click=lambda:st.session_state.update(mode='BM25 search'),key='poster_search')
    if not m.empty:
        a,b,c=st.columns(3); a.metric('Mean P@5',f"{m['Precision@5'].mean():.1%}"); b.metric('Mean P@10',f"{m['Precision@10'].mean():.1%}"); c.metric('Judged queries',len(m))
        st.bar_chart(m.set_index('Query')[['Precision@5','Precision@10']]); st.caption('Six queries, ten judged results each; AI-assisted relevance judgments based on recorded descriptions.')
    timer=base[base[facets[2]].eq('Duration')]; top=j[j.Query.eq('study timer')]; overlap=len(set(timer['Post ID'])&set(top['Post ID']))
    st.write(f'**Study timer:** BM25 returned ten judged-relevant results; the Duration facet returned {len(timer)} records, with {overlap} overlapping the top ten. Facet matches are not independently judged, so this is not a precision comparison.')
    st.header('04 · What the system reveals — and hides')
    a,b=st.columns(2)
    with a:
        st.markdown('**Lakoff · fuzzy boundaries**'); st.write('One post can plausibly express multiple purposes. A single-label classifier forces a choice.')
        st.markdown('**Hearst · faceted navigation**'); st.write('Multiple dimensions support exploration without needing exact keywords.')
    with b:
        st.markdown('**Glushko · purposeful organization**'); st.write('Resource descriptions are designed around the interactions the system supports.')
        st.markdown('**Bowker & Star · classification is not neutral**'); st.write('Visible study labor is not evidence of learning quality; the taxonomy may obscure burnout or unequal access.')
    st.caption('Limitations & provenance: the project author reports reviewing the 200 reference labels; the bundled evaluation uses the original label snapshot. Earlier coding and retrieval judgments received AI assistance. The four rule-based facets remain exploratory; mixed/unclear values are common. Two pairs of duplicate links are flagged. The model processes text, not raw video. If labels changed after evaluation, rerun the classifier.')
