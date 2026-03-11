'''
Functions:
extract_intent(doc, vocab)
similarity(a, b)
match_schema_word(word, vocab)
detect_tables(doc, vocab)
update_intent(intent, doc, vocab, schema)

This file contains all related function for accurate intent extraction.
It utilizes not only the information given after the user input is tokenized, 
but also lemmas, table/schema information, and word types (Noun, Adjective)
to determine what should be placed into the intent structure. 
'''

from intentObj import Intent
from difflib import SequenceMatcher

# synonyms for the saikla database because the model couldn't understand movies
SYNONYMS = {
    "movie": "film",
    "movies": "film"
    }

'''
This is the main intent extraction function
'''
def extract_intent(doc, vocab):

    intent = Intent()

    tables = detect_tables(doc, vocab)  # pulls all the words from the input that match a table

    if tables:
        intent.set_entity(tables[0])    # if we find an exact word match it is likely our entity (SELECT entity)
        
    for token in doc:       # for each word we will look through for numbers, and number related key words

        if token.like_num:
            intent.set_limit(int(token.text))   # For example this would place in an int 5 if we types "show me the top 5"

        if token.lemma_ in ["count", "total"]:      # total is an extremely common count call
            intent.action = "COUNT"

    for ent in doc.ents:        # this is to find any time based constraints that may have been inputed
        if ent.label_ in ["DATE", "TIME"]:
            intent.set_time_filter(ent.text)
            
    for token in doc:           # the information needs to be set to descend if we specifically want to see the "top" or "best"
        if token.lemma_.lower() in ["top", "best", "highest", "most"]:
            intent.sort = "DESC"


    #print("\n\n INTENT: \n")   #debugging print
    #print(intent)
    return intent


def similarity(a, b):
    # uses the imported function to generate a number from 0-1
    # based on how closely related the two given words are
    return SequenceMatcher(None, a, b).ratio()


'''
This function attempts to match a given word from the user
to a word in the database schema
'''
def match_schema_word(word, vocab):

    best = None
    best_score = 0
    word = word.lower()
    
    # synonyms for pain management
    if word in SYNONYMS:
        word = SYNONYMS[word]

    # go through each word in the simplified schema list (vocab)
    for key in vocab:

        score = similarity(word, key)

        if score > best_score:
            best_score = score
            best = key

    # a high score means the match is close enough to include in the intent
    if best_score > 0.75:
        return vocab[best]

    # we would do better clarifying than guessing
    return None

'''
To detect tables close to what we were trying to ask for 
'''
def detect_tables(doc, vocab):
    candidates = {}

    for token in doc:
        lemma = token.lemma_.lower()

        # synonym normalization
        if lemma in SYNONYMS:
            lemma = SYNONYMS[lemma]

        for key in vocab:
            score = similarity(lemma, key)

            if score > 0.5:  # include weaker matches as candidates
                match = vocab[key]

                if match[0] in ["table", "column"]:
                    candidates[match[1]] = max(candidates.get(match[1], 0), score)

    # sort by score descending
    sorted_tables = sorted(candidates.items(), key=lambda x: x[1], reverse=True)

    # this will let us see what tables the user may have been trying to use
    return [t[0] for t in sorted_tables]


'''
Updates the intent storage only if the needed pieces have not yet been added
'''
def update_intent(intent, doc, vocab, schema):

    # only update entity if it hasn't been set yet
    if intent.entity is None:
        tables = detect_tables(doc, vocab)
        if tables:
            intent.set_entity(tables[0])
            
    # update limit only if missing
    if intent.limit is None:
        for token in doc:
            if token.like_num:
                intent.set_limit(int(token.text))
                break

    # update action if still default
    if intent.action == "SELECT":
        for token in doc:
            if token.lemma_ in ["count", "total"]:
                intent.action = "COUNT"
                break

    # update time filter if missing
    if intent.time_filter is None:
        for ent in doc.ents:
            if ent.label_ in ["DATE", "TIME"]:
                intent.set_time_filter(ent.text)
                break

    # update sort if missing
    if intent.sort is None:
        for token in doc:
            if token.lemma_.lower() in ["top", "best", "highest", "most"]:
                intent.sort = "DESC"
                break

    return intent