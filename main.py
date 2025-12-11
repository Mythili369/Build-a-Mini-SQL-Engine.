from cli import repl
from utils import load_csv, SQLError
import sys

def main():
    tables = {}
    if len(sys.argv) > 1:
        fname = sys.argv[1]
        try:
            rows, cols = load_csv(fname)
            key = fname.lower()
            tables[key] = {'rows': rows, 'cols': cols}
            print(f"Loaded table '{key}' with {len(rows)} rows and columns: {', '.join(cols)}")
        except SQLError as e:
            print(f"Error loading file: {e}")
            return
    repl(tables)

if __name__ == '__main__':
    main()
