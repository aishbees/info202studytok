from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix, ConfusionMatrixDisplay
from search import FIELDS
ROOT=Path(__file__).resolve().parent
LABEL='Axial Category'
CATS=['Making Studying Visually Recognizable','Performing Productivity','Motivating Academic Action']
df=pd.read_csv(ROOT/'source_export.csv',skiprows=4,dtype=str).fillna('')
assert df['Post ID'].is_unique
links=df['TikTok Link'].str.split('?').str[0]
dup=links.ne('') & links.duplicated(keep=False)
df.loc[dup,['Post ID','TikTok Link',*FIELDS]].to_csv(ROOT/'duplicate_link_review.csv',index=False)
# Exclude all members of duplicate-link groups from the exploratory train/test split.
# Preserve every row in the browser; do not silently discard ambiguous records.
text=df[FIELDS].agg(' '.join,axis=1)
mask=df[LABEL].isin(CATS)&~dup&text.str.strip().ne('')
review=ROOT/'independent_labels.csv'
if review.exists():
    verified=pd.read_csv(review,dtype=str).fillna('')
    assert verified['Post ID'].is_unique and set(verified['Post ID']).issubset(set(df['Post ID']))
    assert set(verified[LABEL]).issubset(set(CATS)|{''})
    # Independently assigned labels override existing unverified labels for training.
    labels=df['Post ID'].map(verified.set_index('Post ID')[LABEL]).fillna('')
    mask=labels.isin(CATS)&~dup&text.str.strip().ne('')
    source='independent labels supplied by user'
else:
    labels=df[LABEL].copy();source='existing unverified labels — exploratory only'
assert mask.sum()>=15 and labels[mask].value_counts().min()>=5, 'Need adequate independently labeled examples per category.'
train,test=train_test_split(df.index[mask],test_size=.2,stratify=labels[mask],random_state=202)
def model():return make_pipeline(TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True),LogisticRegression(max_iter=2000,class_weight='balanced',random_state=202))
m=model();m.fit(text.loc[train],labels.loc[train]);pred=m.predict(text.loc[test]);report=classification_report(labels.loc[test],pred,labels=CATS,output_dict=True,zero_division=0)
pd.DataFrame(report).T.to_csv(ROOT/'classification_metrics.csv')
held=df.loc[test,['Post ID',*FIELDS]].copy();held['Reference Category']=labels.loc[test];held['Predicted Category']=pred;held['Reference Source']=source;held.to_csv(ROOT/'heldout_predictions.csv',index=False);held[held['Reference Category']!=held['Predicted Category']].to_csv(ROOT/'classification_errors.csv',index=False)
fig,ax=plt.subplots(figsize=(7,5));ConfusionMatrixDisplay(confusion_matrix(labels.loc[test],pred,labels=CATS),display_labels=['Visual','Productivity','Motivation']).plot(ax=ax,cmap='Greens',colorbar=False);ax.set_title('Exploratory confusion matrix' if not review.exists() else 'Independent-label confusion matrix');fig.tight_layout();fig.savefig(ROOT/'confusion_matrix.png',dpi=180);plt.close(fig)
m=model();m.fit(text[mask],labels[mask]);df['Browser Category']=df[LABEL];df['Browser Label Source']='existing unverified';
if review.exists():
    df.loc[labels.ne(''),'Browser Category']=labels[labels.ne('')];df.loc[labels.ne(''),'Browser Label Source']='user supplied independent label'
missing=df['Browser Category'].eq('');df['Prediction Confidence']='';df['Predicted Category']='';df.loc[missing,'Predicted Category']=m.predict(text[missing]);df.loc[missing,'Browser Category']=df.loc[missing,'Predicted Category'];df.loc[missing,'Browser Label Source']='model';df.loc[missing,'Prediction Confidence']=m.predict_proba(text[missing]).max(axis=1).astype(str);df['Duplicate link flag']=dup.map({True:'Review duplicate link',False:''});df.to_csv(ROOT/'studytok_classified.csv',index=False)
print(f'{len(df)} posts | {mask.sum()} eligible reference labels | train {len(train)} | test {len(test)} | accuracy {accuracy_score(labels.loc[test],pred):.3f} | macro F1 {report["macro avg"]["f1-score"]:.3f} | {source}')
