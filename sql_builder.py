'''
This is a very long file to try to generate the SQL
I would like to take a different approach than what is here,
but this is a baseline model just to get something functioning
'''

from datetime import datetime
from collections import deque

def generate_sql(intent, schema, join_graph):
    table = intent.entity
    if table is None:
        return "-- ERROR: No table selected"

    # Determine columns to select
    if intent.columns:
        valid_cols = [c for c in intent.columns if c in schema[table]["columns"]]
        if not valid_cols:
            cols_str = "*"
        else:
            cols_str = ", ".join([f"{table}.{c}" for c in valid_cols])
    else:
        cols_str = "*"

    # split up clauses for later separation
    select_clause = f"SELECT {cols_str}"
    from_clause = f"FROM {table}"
    join_clauses = []
    where_clause = ""
    group_clause = ""
    order_clause = ""
    limit_clause = ""

    # specific handling for "top rented"
    agg_column = None
    if intent.sort_column and "rent" in intent.sort_column.lower():
        agg_column = "rental.rental_id"
        select_clause = f"SELECT {cols_str}, COUNT({agg_column}) as rental_count"

        # find join path from film to rental
        # needs non-table specific support
        join_path = find_join_path(join_graph, table, "rental")
        if join_path:
            for t1, t2, col, ref in join_path:
                join_clauses.append(f"JOIN {t2} ON {t1}.{col} = {t2}.{ref}")

        group_clause = f"GROUP BY {table}.film_id"
        direction = intent.sort if intent.sort else "DESC"
        order_clause = f"ORDER BY rental_count {direction}"

    # time filter
    if intent.time_filter:
        # naive last year 
        datetime_cols = [c for c, t in schema[table]["types"].items() if "date" in t or "timestamp" in t or "year" in t]
        if datetime_cols:
            col = datetime_cols[0]
            now = datetime.now()
            last_year = now.year - 1
            where_clause = f"WHERE {col} >= '{last_year}-01-01' AND {col} <= '{last_year}-12-31'"

    # limit
    if intent.limit:
        limit_clause = f"LIMIT {intent.limit}"

    # combine in correct SQL order
    sql = " ".join(
        part
        for part in [
            select_clause,
            from_clause,
            " ".join(join_clauses),
            where_clause,
            group_clause,
            order_clause,
            limit_clause,
        ]
        if part
    )

    return sql + ";"


def find_join_path(graph, start, end):

    queue = deque([(start, [])])
    visited = set()

    while queue:

        table, path = queue.popleft()

        if table == end:
            return path

        visited.add(table)

        for neighbor, col, ref in graph.get(table, []):

            if neighbor not in visited:
                queue.append((neighbor, path + [(table, neighbor, col, ref)]))

    return None