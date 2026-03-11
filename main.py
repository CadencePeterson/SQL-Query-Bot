from load_DB_schema import load_schema, build_schema_vocab, build_join_graph
from parser import parse_input
from intent_extraction import extract_intent, update_intent
from ambiguity_check import check_ambiguity
from sql_builder import generate_sql

def main():
    start = "Hello! Welcome to the SQL Query Bot." \
        " Please type the query you would like to execute to begin. "\
            " Type QUIT to end. "
            
    userIn = ""
    print(start)
    schema, connection, cursor = load_schema("localhost", "root", "Your-Password", "sakila")
    vocab = build_schema_vocab(schema)  # this pulls the tables and their respective columns into a simple list
    join_graph = build_join_graph(cursor)   # this builds the table key connections into a graph map for referencing

    
    while userIn.upper() != "QUIT":
        userIn = input(":> ")
        
        if userIn.upper() == "QUIT":
            break
        
        docOut = parse_input(userIn)    # utilizes the spaCy program to tokenize input
        
        intent = extract_intent(docOut, vocab, schema)  # uses keywords, tables, and other schema information to extract intent
        
        confusion = check_ambiguity(intent, schema)     # checks to see if any crucial pieces are missing from the intent extraction
        
        clarification = ""
        
        while confusion and clarification.upper() != "QUIT":
        
            unresolved = confusion.copy()       # all unresolved questions stored to stop infinite looping

            for question_type in unresolved:
            
                if question_type == "entity" and intent.entity is None:     # find main table for query
                    tables = list(schema.keys())
                    print(f"Which table are you referring to? {tables}")        # lists options for user
                    clarification = input("Clarify: ")
                    if clarification.upper() == "QUIT":     # escape loop
                        break
                    doc = parse_input(clarification)        # parse input using spaCy
                    intent = update_intent(intent, doc, vocab, schema)      # basically the same as intent extraction but makes sure not to overwrite

                elif question_type == "columns" and not intent.columns:     # helps to specify columns to output (such as title)
                    print("What information do you want to see?")
                    clarification = input("Clarify: ")
                    if clarification.upper() == "QUIT":     # escape loop
                        break
                    intent.columns = [c.strip() for c in clarification.split(",")]      # in case multiple columns specified

                elif question_type == "sort_column" and intent.sort_column is None:     # specify sort column/focus point
                    print("What should I rank the results by?")
                    clarification = input("Clarify: ")
                    if clarification.upper() == "QUIT":     # escape loop
                        break
                    intent.sort_column = clarification.strip()

                confusion = check_ambiguity(intent, schema)     # re-check for confusion
        
        sql = generate_sql(intent, schema, join_graph)      # generate SQL, print, exist the database in case there are no further prompts
        
        print("Try this: ", sql)
        connection.close()
        
        
# init function
if __name__ == "__main__":
    main()