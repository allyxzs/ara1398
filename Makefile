.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1398 demo
grafico:
	./bin/ara1398 grafico assets/grafico.svg
serve:
	./bin/ara1398 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1398 grafico .grafico-check.svg; diff assets/grafico.svg .grafico-check.svg; s=$$?; rm -f .grafico-check.svg; exit $$s
	./bin/ara1398 demo > /dev/null
	./bin/ara1398 explore exemplo/memoria.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
