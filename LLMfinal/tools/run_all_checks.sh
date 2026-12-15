#!/usr/bin/env bash
# 저장소 루트(LLMfinal)에서 실행: bash tools/run_all_checks.sh
set -e
cd "$(dirname "$0")/.."
python tools/export_facts.py
python tests/verify_data_source.py      | tee results/verify_data_source_log.txt
python tests/test_core.py               > results/test_log.txt 2>&1; tail -1 results/test_log.txt
python tests/verify_independent.py      > results/verify_independent_log.txt 2>&1; tail -1 results/verify_independent_log.txt
