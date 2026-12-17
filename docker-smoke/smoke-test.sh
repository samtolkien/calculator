#!/bin/bash

set -e
SCRIPT_DIR="$(cd -- "$(dirname -- "$0")" && pwd)"
OUTPUT_DIR="$SCRIPT_DIR/output"
mkdir -p "$OUTPUT_DIR"
rm -f "$OUTPUT_DIR/results.csv"
docker run --rm -v "$SCRIPT_DIR:/smoke" calculator:ci /smoke/input.csv /smoke/output/results.csv
sed -i 's/\r$//' "$OUTPUT_DIR/results.csv"
diff -u "$SCRIPT_DIR/expected.csv" "$OUTPUT_DIR/results.csv"

