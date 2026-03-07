import spacy

# load the small english model
nlp = spacy.load("en_core_web_sm")

text = "Show me the top 5 customers last month"

doc = nlp(text)

print("TOKENS")
for token in doc:
    print(token.text)

print("\nPART OF SPEECH")
for token in doc:
    print(token.text, token.pos_)

print("\nDEPENDENCIES")
for token in doc:
    print(token.text, "->", token.dep_, "->", token.head.text)

print("\nNAMED ENTITIES")
for ent in doc.ents:
    print(ent.text, ent.label_)