#syntax=docker/dockerfile:1
# Alpine linux with Python-UV installed
FROM ghcr.io/astral-sh/uv:python3.14-alpine

# Create a group and user
# -S creates a system group/user
# -G specifies the group
# -u specifies the UID
# -D doesn't assign a password (for adduser)
RUN addgroup -g 8617 nonroot && \
    adduser -S -u 7168 -G nonroot -D nonroot

# Install the project into `/app`
WORKDIR /app

# Enable bytecode compilation
ENV UV_COMPILE_BYTECODE=1

# Copy from the cache instead of linking since it's a mounted volume
ENV UV_LINK_MODE=copy

# Omit development dependencies
ENV UV_NO_DEV=1

# Ensure installed tools can be executed out of the box
ENV UV_TOOL_BIN_DIR=/usr/local/bin

# Installing separately from its dependencies allows optimal layer caching
COPY --chown=nonroot:nonroot . /app
RUN uv sync --locked

# Place executables in the environment at the front of the path
ENV PATH="/app/.venv/bin:$PATH"

# Reset the entrypoint, don't invoke `uv`
ENTRYPOINT []

# Use the non-root user to run our application
USER nonroot

# Run the FastAPI application by default
# Uses `uv run` to sync dependencies on startup, respecting UV_NO_DEV
# Uses `fastapi dev` to enable hot-reloading when the `watch` sync occurs
# Uses `--host 0.0.0.0` to allow access from outside the container
# Note in production, you should use `fastapi run` instead
CMD ["streamlit", "run", "src/ai_front/main.py"]
