Build a Mini SQL Database Engine in Python

A small, in-memory SQL query engine implemented in Python.
It loads CSV files into memory, parses a small subset of SQL, executes queries (projection, filtering, simple aggregation), and exposes a command-line REPL for interactive use.

Features

Load CSV files into memory as list[dict] (each row is a dictionary).

Parser for a small SQL subset: SELECT, FROM, optional WHERE.

Supported comparison operators in WHERE: =, !=, >, <, >=, <=.

Projection: SELECT * and SELECT col1, col2, ....

Aggregation functions: COUNT(), SUM(), AVG(), MIN(), MAX().

Supports COUNT(*) and COUNT(column).

Case-insensitive table and column names (you can type upper/lower/mixed case).

Simple REPL CLI with commands:

	LOAD <file> — load a CSV into memory

	SHOW TABLES

	DESCRIBE

	HELP

	EXIT / QUIT

Friendly error messages for syntax errors, missing files, missing columns, and type problems.

Modular code organization: parser.py, engine.py, utils.py, cli.py, main.py.

Project layout
simple_sql_engine/
│
├── parser.py        # SQL parsing utilities
├── engine.py        # Query execution and aggregation
├── utils.py         # CSV loading and comparison helpers
├── cli.py           # REPL and pretty-printing
├── main.py          # Entry point (run this)
├── README.md
├── students.csv     # sample dataset (100 rows)
└── products.csv     # sample dataset (150 rows)


If you followed earlier steps, main.py is the file you run — it imports the rest of the modules automatically.

Quick start — run the CLI

Clone the repo (or place the files in a folder):

1.	git clone <your-repo-url>
   cd simple_sql_engine

2. Run the CLI:

python main.py


(Optional) Start with a CSV pre-loaded:

python main.py students.csv

When running python main.py you will see:

Simple SQL REPL. Type 'EXIT' or 'QUIT' to quit. Type HELP for commands.
sql>

REPL commands & usage

LOAD <filename> — load filename (e.g., LOAD students.csv). .csv is optional.

SHOW TABLES — list loaded tables.

DESCRIBE — show table names, columns and row counts.

SQL queries (must end in newline; semicolon optional). Examples:

SELECT * FROM students;

SELECT name, marks FROM students WHERE department = 'CS';

SELECT COUNT(*) FROM students;

SELECT COUNT(marks) FROM students WHERE age > 20;

SELECT SUM(marks) FROM students WHERE department = 'AI';

SELECT AVG(marks) FROM students WHERE age >= 21;

SELECT MAX(marks) FROM students;

SELECT MIN(age) FROM students;

HELP — show available commands

EXIT / QUIT — leave the REPL

Supported SQL grammar (precise)

Query structure:

SELECT <select_list> FROM <table_name> [WHERE <condition>]


<select_list> can be:

   * — select all columns

   comma-separated column names: col1, col2, col3

   one aggregate: COUNT(*), COUNT(col), SUM(col), AVG(col), MIN(col), MAX(col)

<table_name> is either filename or filename.csv. Table names are case-insensitive and the engine stores tables normalized to lowercase.

<condition> supports a single comparison of the form:

  <column> <op> <value>


Where <op> is one of: =, !=, >, <, >=, <=.

<value> can be:

a string literal 'text' or "text" (quotes required for strings with spaces)

a number (e.g., 42 or 3.14)

Note: Only a single condition is supported (no AND/OR in this version).

Examples

Assuming students.csv is loaded:

List everything:

SELECT * FROM students;


Projection:

SELECT name, marks FROM students;


Filtering:

SELECT name FROM students WHERE department = 'CS';


Counting:

SELECT COUNT(*) FROM students;
SELECT COUNT(marks) FROM students WHERE department = 'AI';


Aggregates:

SELECT SUM(marks) FROM students WHERE department = 'CS';
SELECT AVG(marks) FROM students WHERE age > 20;
SELECT MAX(marks) FROM students;
SELECT MIN(age) FROM students;

Output format

Aggregation results print the function name and value (e.g., AVG: 78.5).

Projection results are printed in a simple ASCII table with column headers and row counts.

If no rows match a filter, the engine prints No rows returned.

Error handling & common pitfalls

File not found: CSV file not found: <filename>

Invalid SQL: Invalid SQL. Expected: SELECT <cols> FROM <table> [WHERE <cond>]

Invalid WHERE: Invalid WHERE clause. Expected format: column operator value

Unknown column: Unknown column 'xyz' in table

Type error comparing values: indicates incompatible types in comparison

Empty/Non-numeric input for numeric aggregates: AVG, SUM, MIN, MAX return None if no numeric rows are found for the specified column

Sample CSVs included

students.csv — 100 rows (id, name, age, department, marks). Good for testing COUNT, AVG, MIN, MAX.

products.csv — 150 rows (product_id, product_name, category, price, stock). Good for SUM, AVG and filtering.

Place your own CSVs in the same directory and LOAD <file> in the REPL.

Code organization & important files

parser.py — parse SQL strings into structured objects

engine.py — evaluate parsed queries against in-memory tables

utils.py — load_csv, value conversion and comparison helpers, SQLError class

cli.py — REPL loop and pretty printing

main.py — project entry point

All modules were designed to be small and focused for clarity and maintainability.

Testing checklist (for evaluators)

When assessing the project, please try:

Load a provided CSV:

LOAD students.csv

SHOW TABLES

DESCRIBE

Core queries:

SELECT * FROM students;

SELECT name, marks FROM students;

SELECT COUNT(*) FROM students;

SELECT COUNT(marks) FROM students WHERE department = 'CS';

SELECT AVG(marks) FROM students WHERE age > 20;

Error tests:

SELECT foo FROM students; (unknown column)

SELECT * FROM nonexist.csv; (table not loaded)

malformed SQL like SELCT * FROM students (syntax error)

Numeric edge cases:

SELECT SUM(marks) FROM students WHERE department = 'NonExistentDept'; (should return SUM: None or COUNT: 0 semantics per function)

Limitations & possible improvements (future work)

Currently supports a single WHERE condition — add AND/OR and parentheses for complex boolean logic.

No GROUP BY — add grouping to allow aggregate per key.

No ORDER BY or LIMIT — handy for result slicing.

No JOINs — as requested; can be implemented later.

CSV values are treated as strings unless parsed during comparison; we could add type inference at load time.

Performance: this is an in-memory, single-threaded implementation — not optimized for very large datasets.