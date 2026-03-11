'''
Loads the database into a useable schema along with our vocab (simplified list)
and the graph for connecting tables via keys

NEEDS COMMENTING
'''

import mysql.connector

def load_schema(host, user, password, database):
    connection = mysql.connector.connect(
        host=host, user=user, password=password, database=database
    )
    
    cursor = connection.cursor()
    
    schema = {}
    
    cursor.execute("SHOW TABLES;")
    tables = [t[0] for t in cursor.fetchall()]
    
    for tab in tables:
        cursor.execute(f"DESCRIBE {tab};")
        column_info = cursor.fetchall()
        schema[tab] = {
            "columns": [col[0].lower() for col in column_info],
            "types": {col[0].lower(): col[1] for col in column_info}
        }
        
    #connection.close()
    
    print("loading db: \n")    
    return schema, connection, cursor

def schema_tokenize(schema):
    tokens = []
    for table, data in schema.items():
        table_lower = table.lower()
        tokens.append(table_lower)
        for col in data["columns"]:
            tokens.append(f"{table_lower}.{col.lower()}")
            tokens.append(col.lower())      #for extra catching
            
    return tokens

def build_schema_vocab(schema):

    vocab = {}

    for table, data in schema.items():

        table_name = table.lower()
        vocab[table_name] = ("table", table_name)

        for column in data["columns"]:
            col = column.lower()

            vocab[col] = ("column", table_name, col)

            # also allow table.column form
            vocab[f"{table_name}.{col}"] = ("column", table_name, col)

    return vocab


def build_join_graph(cursor):

    graph = {}

    cursor.execute("""
        SELECT
            TABLE_NAME,
            COLUMN_NAME,
            REFERENCED_TABLE_NAME,
            REFERENCED_COLUMN_NAME
        FROM information_schema.KEY_COLUMN_USAGE
        WHERE REFERENCED_TABLE_NAME IS NOT NULL
    """)

    for table, column, ref_table, ref_column in cursor.fetchall():

        graph.setdefault(table, []).append((ref_table, column, ref_column))
        graph.setdefault(ref_table, []).append((table, ref_column, column))

    return graph