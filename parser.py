import spacy

nlp = spacy.load("en_core_web_sm")

def parse_input(userIn):
    doc = nlp(userIn)
    
    for token in doc:
        print(token.text)
        
    print("\nPART OF SPEECH\n")
    for token in doc:
        print(token.text, token.pos_)

    print("DEPENDENCIES\n")
    for token in doc:
        print(token.text, "->", token.dep_, "->", token.head.text)

    print("NAMED ENTITIES\n")
    for ent in doc.ents:
        print(ent.text, ent.label_)
    
    return doc