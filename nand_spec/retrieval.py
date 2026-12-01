from collections import Counter
from math import log, sqrt
import hashlib
import re

def tokens(text):
    return re.findall(r"[a-z0-9_]+", text.lower())

def vector(text):
    return Counter(int.from_bytes(hashlib.sha256(t.encode()).digest()[:4], "big") % 512 for t in tokens(text))

def cosine(a, b):
    denominator = sqrt(sum(v*v for v in a.values()) * sum(v*v for v in b.values()))
    return sum(v*b.get(k, 0) for k,v in a.items()) / denominator if denominator else 0.0

def search(chunks, query, k=5):
    if not chunks:
        return []
    docs = [Counter(tokens(c.text)) for c in chunks]
    terms = set(tokens(query))
    avg = max(1, sum(sum(d.values()) for d in docs)/len(docs))
    qv = vector(query)
    results = []
    for c, d in zip(chunks, docs):
        score = 0.0
        for t in terms:
            df = sum(t in x for x in docs)
            idf = log(1+(len(docs)-df+0.5)/(df+0.5))
            f = d[t]
            score += idf*f*2.5/(f+1.5*(0.25+0.75*sum(d.values())/avg))
        score = 0.65*score/(1+score) + 0.35*cosine(qv, vector(c.text))
        if score > 0:
            results.append((score,c))
    return sorted(results, key=lambda x: -x[0])[:k]
