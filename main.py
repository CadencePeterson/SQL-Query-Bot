from load_DB_schema import load_schema
from parser import parse_input
from intent_extraction import extract_intent
from ambiguity_check import check_ambiguity
from sql_builder import generate_sql

def main():
    start = "Hello! Welcome to the SQL Query Bot." \
        " Please (dont) type the name of your database schema file to begin. "\
            " Type QUIT to end. "
            
    userIn = ""
    print(start)
    schema = load_schema("localhost", "root", "CpSql808970!!", "sakila")
    
    while userIn.upper() != "QUIT":
        userIn = input(":> ")
        
        if userIn.upper() == "QUIT":
            break
        
        docOut = parse_input(userIn)
        
        intent = extract_intent(docOut)
        
        checkedIntent = check_ambiguity(intent, schema)
        
        sql = generate_sql(checkedIntent, schema)
        
        print("Try this: ", sql)
        
        
        
if __name__ == "__main__":
    main()