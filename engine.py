import re
from typing import List, Dict, Any
from utils import convert_value_for_comparison, compare_values, SQLError

AGG_FUNCS_RE = re.compile(r"^\s*(COUNT|SUM|AVG|MIN|MAX)\s*\(\s*(\*|[a-zA-Z_][\w]*)\s*\)\s*$", re.IGNORECASE)

def execute_query(parsed: Dict[str, Any], tables: Dict[str, Dict[str, Any]]) -> Any:
    table_name = parsed['from']
    if table_name not in tables:
        raise SQLError(f"Table not loaded: {table_name}. Use LOAD <filename>")
    
    rows = tables[table_name]['rows']
    cols = tables[table_name]['cols']

    where = parsed.get('where')
    filtered = []
    if where is None:
        filtered = rows
    else:
        for r in rows:
            raw_val = r.get(where['col'])
            left = convert_value_for_comparison(raw_val)
            right = where['val']
            if compare_values(left, where['op'], right):
                filtered.append(r)

    select = parsed['select']
    # check for aggregation
    if len(select) == 1:
        agg_match = AGG_FUNCS_RE.match(select[0])
        if agg_match:
            func, col = agg_match.group(1).upper(), agg_match.group(2).lower()
            if func == 'COUNT':
                if col == '*':
                    return {'count': len(filtered)}
                else:
                    return {'count': sum(1 for r in filtered if r.get(col) not in (None, ''))}
            elif func in ('SUM','AVG','MIN','MAX'):
                values = [float(r[col]) for r in filtered if r.get(col) not in (None, '')]
                if not values:
                    return {func: None}
                if func == 'SUM':
                    return {'SUM': sum(values)}
                if func == 'AVG':
                    return {'AVG': sum(values)/len(values)}
                if func == 'MIN':
                    return {'MIN': min(values)}
                if func == 'MAX':
                    return {'MAX': max(values)}

    if select == ['*']:
        out_cols = cols
    else:
        out_cols = [c.lower() for c in select]
        for c in out_cols:
            if c not in cols:
                raise SQLError(f"Unknown column '{c}' in table")

    result_rows = []
    for r in filtered:
        result_rows.append({c: r.get(c) for c in out_cols})

    return {'cols': out_cols, 'rows': result_rows}
