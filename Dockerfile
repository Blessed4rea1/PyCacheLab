# syntax=docker/dockerfile:1

# ---- Stage 1: compile the C cache simulator ----
FROM gcc:14 AS c-build
WORKDIR /build
COPY c_src/ c_src/
RUN gcc -std=c11 -O2 -Wall -Wextra -Werror \
        -o c_src/cache_sim.exe c_src/set_associative_cache.c

# ---- Stage 2: slim Python runtime ----
FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MPLBACKEND=Agg

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ src/
COPY benchmarks/ benchmarks/
COPY tests/ tests/
COPY c_tests/ c_tests/
COPY --from=c-build /build/c_src/cache_sim.exe c_src/cache_sim.exe

# Run as an unprivileged user
RUN useradd --create-home --uid 1000 pycachelab \
    && chown -R pycachelab:pycachelab /app
USER pycachelab

# Default: run the full test suite (Python unit tests + Python/C equivalence).
# Override to run anything else, e.g.:
#   docker run --rm pycachelab python -m benchmarks.run_benchmarks
CMD ["sh", "-c", "python -m unittest discover -s tests -v && python -m unittest c_tests.test_python_c_equivalence -v"]
