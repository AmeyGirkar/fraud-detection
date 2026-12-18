# fraud-detection Makefile

.PHONY: setup data train test all

setup:
	python3 -m venv .venv 
	uv pip sync --python .venv/bin/python requirements.txt

data:
	python3 src/data/process_data.py

train: data
	python3 src/models/train.py

test: train
	pytest tests/

all: setup data train test
