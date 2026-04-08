import spacy
from collections import Counter, defaultdict

nlp = spacy.load("en_core_web_sm")

def analyze_document(text: str) -> dict:
    doc = nlp(text)

    #token
    tokens = [
        {
            "text": t.text,
            "lemma": t.lemma_,
            "pos": t.pos_,
            "is_stop": t.is_stop
        }
        for t in doc if not t.is_punct and not t.is_space
    ]

    # entities
    entities = defaultdict(list)
    for ent in doc.ents:
        entities[ent.label_].append(ent.text)

    # noun chunks(key phrases)
    noun_chunks = [chunk.text for chunk in doc.noun_chunks]

    # keywords (non-stop nouns + verbs) 
    keywords = [
        t.lemma_.lower() for t in doc 
        if t.pos_ in ("NOUN", "VERB", "PROPN")
        and not t.is_stop and t.is_alpha
    ]
    keyword_freq = Counter(keywords).most_common(10)

    #sentence count
    sentences = [s.text.strip() for s in doc.sents]

    return {
        "num_tokens" : len(tokens),
        "tokens" : tokens,
        "entities" : dict(entities),
        "noun_chunks" : noun_chunks,
        "top_keywords" : keyword_freq,
        "num_sentences" : len(sentences),
        "sentences" : sentences,
    }


