from clarification import clarify


def check_ambiguity(intent, schema):
    if schema != "":
        print(intent)
    else:
        clarify(intent)
    return "ambiguous"