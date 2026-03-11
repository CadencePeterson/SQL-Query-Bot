'''
    This fileeturns a list of unresolved question types: 'entity', 'columns', 'sort_column'.
    The loop can then ask only what's missing.
'''

def check_ambiguity(intent, schema):

    questions = []

    if intent.entity is None:
        questions.append("entity")

    if intent.sort and intent.sort_column is None:
        questions.append("sort_column")

    if not intent.columns and intent.action != "COUNT":
        questions.append("columns")

    return questions