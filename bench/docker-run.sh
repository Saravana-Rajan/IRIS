#!/bin/sh
# Build the Iris VisionBench image and run it, writing outputs to ./out (from the repo root or anywhere).
#   bench/docker-run.sh                          # offline demo: seeds 0:2, stand-in model -> ./out/demo/report.html
#   bench/docker-run.sh pytest -q tests/bench    # any other command, e.g. the bench tests
# Extra env passes through: SEEDS, MODEL, RUN, MAX_USD, GEMINI_API_KEY, GOOGLE_CLOUD_PROJECT, GOOGLE_CLOUD_LOCATION.
set -e
cd "$(dirname "$0")/.." && mkdir -p out
docker build -f bench/Dockerfile -t iris-visionbench . && exec docker run --rm --user "$(id -u):$(id -g)" -v "$PWD/out:/out" -e SEEDS -e MODEL -e RUN -e MAX_USD -e GEMINI_API_KEY -e GOOGLE_CLOUD_PROJECT -e GOOGLE_CLOUD_LOCATION iris-visionbench "$@"
