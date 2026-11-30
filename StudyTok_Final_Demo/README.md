# StudyTok Explorer — presentation build

## Launch on Mac
Unzip the folder, open Terminal, then run:
```
cd ~/Downloads/StudyTok_Final_Demo
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```
Open http://localhost:8501. The classified dataset and exploratory model outputs are already included. No need to train again before launching.

## Dataset and provenance
307 unique post IDs, 200 existing unverified axial labels, 107 model predictions. Four records (ST222, ST223, ST303, ST304) share links in two pairs; all are preserved and flagged in duplicate_link_review.csv. Duplicate-link groups are excluded from training/testing. Review and correct these against the original videos. The four new rule-based facets are imported exactly from the source export. Their large unclear/mixed groups reflect rule limitations, not verified cultural findings. The browser shows provenance and permits filtering on these exploratory labels. No human ground-truth judgments are supplied by this package.

## Classifier
Run `python3 classify.py` or open StudyTok_Classification.ipynb. The default run uses existing unverified labels, stratified 80/20 split, seed 202, TF-IDF unigrams/bigrams and balanced logistic regression. Inputs are recorded overlay text, caption/hashtags and visual descriptions, not labels or codes. Outputs include heldout_predictions.csv, classification_errors.csv, classification_metrics.csv, confusion_matrix.png and studytok_classified.csv. The included metrics are exploratory. For independent evaluation create independent_labels.csv using the blank template, independently label a stratified sample of at least 200 items according to your course requirements, and rerun. Resolve duplicate links first if needed and document sampling/provenance. Do not treat prior AI-assisted coding as independent manual labels.

## BM25 retrieval
Six candidate queries are included in queries.csv. relevance_judgments.csv contains the current top ten results for each, ranked over the 307 records using the same descriptive fields as the browser. Review queries and independently enter 1 or 0 in Relevant (0/1). Save as CSV, then run `python3 evaluate.py score`. Precision@5 and @10 require complete judgments at the cutoff. Pool AP@10 is conditional on the retrieved pool, not full-corpus MAP. To regenerate after data/query changes, rename the old judgments file first and run `python3 evaluate.py prepare`. Compare browsing and search using the same information needs and record your observations independently.

## Presentation
Use the working browser and actual post examples. Treat current classifier/facet results as preliminary until validated. The final report and grounded coding must be your own work. Attend both poster sessions. Final submission due December 14.

## Integrated presentation pages
Open About the project, Classification results, Retrieval evaluation, and Browsing vs. searching from the sidebar. Completed retrieval judgments were AI-assisted and are not independent human judgments. The app calculates metrics directly from the included judgment CSV. The comparison displays actual overlap and counts, not facet precision. Existing browse, search, and collection insights remain available.
