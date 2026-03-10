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
        
    connection.close()
    
    print("loading db! \n")
    
    return schema