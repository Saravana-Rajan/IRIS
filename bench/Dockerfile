# Iris VisionBench (Track 2, Visual Task Factory) in one container: generate -> render -> build -> run -> score ->
# verify -> report, offline by default (the stand-in model `fake:0.7`, no API calls, no keys).
#
#   docker build -f bench/Dockerfile -t iris-visionbench .          # from the repo root (BuildKit, the default)
#   docker run --rm -v "$PWD/out:/out" iris-visionbench             # offline demo -> out/demo/report.html
#   docker run --rm iris-visionbench pytest -q tests/bench          # the bench test suite
#   bench/docker-run.sh                                             # build + offline demo in one go
#
# The default command (`demo`) runs `iris-bench all --seeds $SEEDS --model $MODEL --out /out/$RUN` and then
# `iris-bench verify`. Any other command is run as given in /app/server (e.g. `iris-bench --help`, `pytest ...`).
# Real Gemini runs (paid) need credentials and a budget; see "Run in Docker" in bench/README.md.
#
# Multi-arch: every base image is multi-arch and nothing downloads an arch-specific URL (uv fetches the matching
# CPython build, Playwright the matching Chromium), so the same file builds on arm64 and amd64
# (`docker build --platform linux/amd64 ...` to force amd64).
#
# Layout mirrors the repo, because the code finds its neighbours by path: render.py runs node on
# <repo>/bench/render/render.mjs, i.e. /app/bench/render. Build-context filter: bench/Dockerfile.dockerignore.

# Debian 13 (trixie, glibc 2.41): IfcOpenShell's linux aarch64 wheel needs glibc 2.38, more than bookworm's 2.36.
FROM node:22-trixie-slim

COPY --from=ghcr.io/astral-sh/uv:0.12.18 /uv /uvx /usr/local/bin/

# libgl1 / Pango: the same native libraries the app image installs for cadquery-ocp and WeasyPrint (iris is imported
# by iris_bench). ca-certificates: uv and npm downloads.
RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates libgl1 libpango-1.0-0 libpangoft2-1.0-0 \
      libharfbuzz0b libharfbuzz-subset0 fonts-dejavu-core \
 && rm -rf /var/lib/apt/lists/*

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_INSTALL_DIR=/opt/python \
    UV_PROJECT_ENVIRONMENT=/app/server/.venv \
    PLAYWRIGHT_BROWSERS_PATH=/ms-playwright \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# ---- renderer: three.js + Playwright's headless Chromium (SwiftShader WebGL), with its system libraries ----------
WORKDIR /app/bench/render
COPY bench/render/package.json bench/render/package-lock.json ./
RUN npm ci --no-audit --no-fund \
 && npx playwright install --with-deps --only-shell chromium \
 && rm -rf /var/lib/apt/lists/* /root/.npm \
 && chmod -R a+rX /ms-playwright
COPY bench/render/ ./

# ---- Python 3.13 + the server's locked dependencies (with the dev group: pytest) --------------------------------
WORKDIR /app/server
COPY server/pyproject.toml server/uv.lock ./
RUN uv python install 3.13 \
 && uv sync --locked --python 3.13 --no-install-project --no-cache
COPY server/iris ./iris
COPY server/iris_bench ./iris_bench
COPY server/tests/conftest.py ./tests/conftest.py
COPY server/tests/bench ./tests/bench
RUN uv sync --locked --python 3.13 --no-cache

# The offline entry point: `demo` (default) runs the whole pipeline with the stand-in model and the integrity check.
RUN cat > /usr/local/bin/iris-bench-entry <<'EOF'
#!/bin/sh
set -u
if [ "$#" -eq 0 ] || [ "$1" = "demo" ]; then
  [ "$#" -gt 0 ] && shift
  out="/out/${RUN:-demo}"
  set -- --seeds "${SEEDS:-0:2}" --model "${MODEL:-fake:0.7}" --out "$out" "$@"
  [ -n "${MAX_USD:-}" ] && set -- "$@" --max-usd "$MAX_USD"
  echo "iris-bench all $*"
  iris-bench all "$@"; rc=$?
  echo "iris-bench all exited $rc (0 ok, 2 integrity check failed, 3 budget stop)"
  iris-bench verify --out "$out"; vrc=$?
  echo "iris-bench verify exited $vrc; report: $out/report.html, integrity: $out/integrity.json"
  [ "$rc" -ne 0 ] && exit "$rc"
  exit "$vrc"
fi
exec "$@"
EOF
RUN chmod 755 /usr/local/bin/iris-bench-entry \
 && mkdir -p /out && chmod 1777 /out /app/server

# Any uid may run it (bench/docker-run.sh passes the host's, so files in ./out stay the caller's).
ENV PATH="/app/server/.venv/bin:$PATH" \
    HOME=/tmp
VOLUME /out
ENTRYPOINT ["/usr/local/bin/iris-bench-entry"]
CMD ["demo"]
