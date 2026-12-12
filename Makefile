.PHONY: install check

install:
		uv sync

check:
		python3 -c "import ast,sys; [ast.parse(open(f).read(), f) for f in sys.argv[1:]]" indicador_almendras/*.py