import re
from typing import Any, Dict
from utils import parse_value_literal
from engine import SQLError

SELECT_FROM_WHERE_RE = re.compile(
    r"^\s*SELECT\s+(.+?)\s+FROM\s+([\w\.\-]+)\s*(?:WHERE\s+(.+))?$",
    re.IGNORECASE
)
WHERE_CLAUSE_RE = re.compile(r"^\s*([a-zA-Z_][\w]*)\s*(=|!=|>=|<=|>|<)\s*(.+)\s*$")

def parse_query(sql: str) -> Dict[str, Any]:
    sql = sql.strip().rstrip(';')
    m = SELECT_FROM_WHERE_RE.match(sql)
    if not m:
        raise SQLError("Invalid SQL. Expected: SELECT <cols> FROM <table> [WHERE <cond>]")
    
    select_part, table_part, where_part = m.group(1), m.group(2), m.group(3)
    select_cols = [c.strip() for c in select_part.split(',')]
    if len(select_cols) == 1 and select_cols[0] == '*':
        select_cols = ['*']

    where_clause = None
    if where_part:
        wm = WHERE_CLAUSE_RE.match(where_part)
        if not wm:
            raise SQLError("Invalid WHERE clause. Expected format: column operator value")
        col, op, raw_val = wm.group(1), wm.group(2), wm.group(3)
        val = parse_value_literal(raw_val)
        where_clause = {'col': col.lower(), 'op': op, 'val': val}

    return {'select': select_cols, 'from': table_part.lower(), 'where': where_clause}
