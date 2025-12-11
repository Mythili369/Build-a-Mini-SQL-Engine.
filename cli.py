from parser import parse_query
from engine import execute_query
from utils import load_csv, SQLError

def print_table(result: dict):
    cols = result['cols']
    rows = result['rows']
    if not rows:
        print("No rows returned")
        return
    widths = [max(len(str(c)), max((len(str(r.get(c,''))) for r in rows), default=0)) for c in cols]
    sep = '+'.join('-' * (w + 2) for w in widths)
    print('+' + sep + '+')
    header = '|'.join(' ' + str(c).ljust(w) + ' ' for c, w in zip(cols, widths))
    print('|' + header + '|')
    print('+' + sep + '+')
    for r in rows:
        line = '|'.join(' ' + str(r.get(c, '')).ljust(w) + ' ' for c, w in zip(cols, widths))
        print('|' + line + '|')
    print('+' + sep + '+')
    print(f"{len(rows)} rows returned")

def repl(initial_tables: dict):
    tables = initial_tables
    print("Simple SQL REPL. Type 'EXIT' or 'QUIT' to quit. Type HELP for commands.")
    while True:
        try:
            line = input('sql> ').strip()
            if not line:
                continue
            cmd = line.strip()
            if cmd.lower() in ('exit', 'quit'):
                print('Bye')
                return
            if cmd.lower().startswith('load '):
                _, fname = cmd.split(None, 1)
                rows, cols = load_csv(fname)
                key = fname.lower()
                tables[key] = {'rows': rows, 'cols': cols}
                print(f"Loaded table '{key}' with {len(rows)} rows and columns: {', '.join(cols)}")
                continue
            if cmd.lower() == 'show tables':
                if not tables:
                    print('No tables loaded')
                else:
                    for t in tables:
                        print('-', t)
                continue
            if cmd.lower() == 'describe':
                if not tables:
                    print('No table loaded')
                else:
                    for t_name, meta in tables.items():
                        print(f"Table: {t_name} Columns: {', '.join(meta['cols'])} Rows: {len(meta['rows'])}")
                continue
            if cmd.lower() == 'help':
                print("Commands: LOAD <file>, SHOW TABLES, DESCRIBE, EXIT/QUIT. Or run a SELECT query with COUNT, SUM, AVG, MIN, MAX.")
                continue

            parsed = parse_query(cmd)
            res = execute_query(parsed, tables)
            if isinstance(res, dict) and any(k in res for k in ('count','SUM','AVG','MIN','MAX')):
                for k,v in res.items():
                    print(f"{k}: {v}")
            else:
                print_table(res)
        except SQLError as e:
            print(f"SQL ERROR: {e}")
        except KeyboardInterrupt:
            print('\nInterrupted. Type EXIT to quit.')
        except Exception as e:
            print(f"Error: {e}")
