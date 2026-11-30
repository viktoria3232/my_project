.PHONY: db test calc
db:
	psql -d wholesale_db -f sql/01_schema.sql -f sql/02_seed.sql
calc:
	python3 src/power_calc.py
