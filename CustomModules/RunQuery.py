from typing import Any

def run_query(cur, query) -> list[Any]:
    cur.execute(query)
    return cur.fetchall()