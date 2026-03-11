'''
This file simply runs input through the spaCy AI to pull out tokens and 
their associations
'''

import spacy

nlp = spacy.load("en_core_web_sm")

def parse_input(userIn):
    doc = nlp(userIn)   
    return doc