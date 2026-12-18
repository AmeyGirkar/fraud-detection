# fraud-detection Makefile

.PHONY: setup data train test all

setup:
	python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

data:
    python3 src/data/process_data.py

train:
	python3 src/models/train.py

test:
	pytest tests/

all: setup train test
