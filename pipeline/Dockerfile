from python:3.13.11-slim

# Copy uv binary from official uv image
copy --from=ghcr.io/astral-sh/uv:latest /uv /bin/

#specify working directory
workdir /code

# Add virtual environment to path
env PATH="/code/.venv/bin:$PATH"

# copy dependecies
copy pyproject.toml .python-version uv.lock ./

# install dependencies from lock file
run uv sync --locked

# # Install pandas explicitly (if not in lock file)
# run pip install pandas

# Copy application code
copy ingest_data.py .

# set entry point
entrypoint ["python", "ingest_data.py"]