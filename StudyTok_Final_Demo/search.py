"""BM25 Okapi over the original descriptive fields only."""
import re
import math
from collections import Counter

FIELDS = ['Video Text', 'Caption / Hashtags', 'Short Visual Description']

def tokenize(text):
    return re.findall(r'[^\W_]+', str(text).lower(), flags=re.UNICODE)

class BM25:
    def __init__(self, texts, k1=1.5, b=0.75):
        self.docs = [Counter(tokenize(t)) for t in texts]
        self.lengths = [sum(d.values()) for d in self.docs]
        self.avg = sum(self.lengths)/max(len(self.docs),1) or 1
        df = Counter(t for d in self.docs for t in d)
        self.idf = {t: math.log(1+(len(self.docs)-n+.5)/(n+.5)) for t,n in df.items()}
        self.k1, self.b = k1,b
    def scores(self, query):
        terms = set(tokenize(query))
        return [sum(self.idf.get(t,0)*d[t]*(self.k1+1)/(d[t]+self.k1*(1-self.b+self.b*l/self.avg)) for t in terms if d[t]) for d,l in zip(self.docs,self.lengths)]
