#!/bin/bash
source venv/bin/activate
pytest --json-report --json-report-file=results.json
cat results.json
