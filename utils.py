import csv
from typing import List, Dict, Any, Tuple, Optional

class SQLError(Exception):
    pass

def parse_value_literal(lit: str) -> Any:
    lit = lit.strip()
    if (lit.startswith("'") and lit.endswith("'")) or (lit.startswith('"') and lit.endswith('"')):
        return lit[1:-1]
    try:
        if '.' in lit:
            return float(lit)
        else:
            return int(lit)
    except ValueError:
        return lit

def load_csv(filename: str) -> Tuple[List[Dict[str, Any]], List[str]]:
    if not filename.lower().endswith('.csv'):
        filename = filename + '.csv'
    try:
        with open(filename, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            rows = []
            for r in reader:
                rows.append({k.lower(): v for k, v in r.items()})
            cols = [c.lower() for c in reader.fieldnames]
            return rows, cols
    except FileNotFoundError:
        raise SQLError(f"CSV file not found: {filename}")

def convert_value_for_comparison(raw: str) -> Optional[Any]:
    if raw is None:
        return None
    raw = raw.strip()
    if raw == '':
        return None
    try:
        if '.' in raw:
            return float(raw)
        else:
            return int(raw)
    except ValueError:
        return raw

def compare_values(left: Any, op: str, right: Any) -> bool:
    if left is None:
        if op == '=':
            return left == right
        if op == '!=':
            return left != right
        return False
    left_conv = left
    if isinstance(right, (int, float)) and isinstance(left, str):
        try:
            left_conv = float(left) if '.' in left else int(left)
        except Exception:
            pass
    try:
        if op == '=':
            return left_conv == right
        elif op == '!=':
            return left_conv != right
        elif op == '>':
            return left_conv > right
        elif op == '<':
            return left_conv < right
        elif op == '>=':
            return left_conv >= right
        elif op == '<=':
            return left_conv <= right
    except TypeError:
        raise SQLError(f"Type error comparing values: {left!r} {op} {right!r}")
    return False
