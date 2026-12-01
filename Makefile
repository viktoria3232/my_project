.PHONY: db test calc
db:
	psql -d wholesale_db -f sql/01_schema.sql -f sql/02_seed.sql
test:
	python3 -m pytest -q
calc:
	python3 src/power_calc.py
