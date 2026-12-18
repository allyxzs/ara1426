# ARA 1426 Space Station Life (Python, stdlib only)
.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1426 demo
grafico:
	./bin/ara1426 grafico assets/grafico.svg
serve:
	./bin/ara1426 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1426 grafico /tmp/ara1426-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1426-grafico-check.svg
	./bin/ara1426 demo > /dev/null
	./bin/ara1426 plan exemplo/station.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
