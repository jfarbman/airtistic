#!/bin/bash
# Wrapper script to run pytest with proper library paths for native libraries

# Set library paths for macOS
if [[ "$OSTYPE" == "darwin"* ]]; then
    # Detect Homebrew prefix
    if [ -d "/opt/homebrew" ]; then
        export DYLD_FALLBACK_LIBRARY_PATH="/opt/homebrew/lib:${DYLD_FALLBACK_LIBRARY_PATH:-}"
        # Also set DYLD_LIBRARY_PATH (may be restricted by SIP but worth trying)
        export DYLD_LIBRARY_PATH="/opt/homebrew/lib:${DYLD_LIBRARY_PATH:-}"
    elif [ -d "/usr/local" ]; then
        export DYLD_FALLBACK_LIBRARY_PATH="/usr/local/lib:${DYLD_FALLBACK_LIBRARY_PATH:-}"
        export DYLD_LIBRARY_PATH="/usr/local/lib:${DYLD_LIBRARY_PATH:-}"
    fi
fi

# Set library paths for Linux
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    export LD_LIBRARY_PATH="/usr/lib:/usr/local/lib:${LD_LIBRARY_PATH:-}"
fi

# Debug: Print library paths (can be removed later)
if [[ "${DEBUG:-}" == "1" ]]; then
    echo "DYLD_FALLBACK_LIBRARY_PATH: ${DYLD_FALLBACK_LIBRARY_PATH:-not set}"
    echo "DYLD_LIBRARY_PATH: ${DYLD_LIBRARY_PATH:-not set}"
    echo "LD_LIBRARY_PATH: ${LD_LIBRARY_PATH:-not set}"
fi

# On macOS, also ensure the library is accessible via install_name_tool if needed
# But first, let's try running with the environment variables set
# Run pytest with all arguments passed to this script
# Use uv run to ensure we're using the correct virtual environment
# The exported environment variables should be inherited by the subprocess

# For macOS, System Integrity Protection may restrict DYLD_* variables
# The best solution is to ensure the hid package was installed AFTER the system libraries
# If you're still getting errors, try: uv pip install --force-reinstall --no-deps hid

# Run pytest with environment variables explicitly passed
# This ensures they're available to the Python process
if [[ "$OSTYPE" == "darwin"* ]]; then
    # On macOS, use env to explicitly pass the variables to the subprocess
    exec env DYLD_FALLBACK_LIBRARY_PATH="${DYLD_FALLBACK_LIBRARY_PATH:-}" \
             DYLD_LIBRARY_PATH="${DYLD_LIBRARY_PATH:-}" \
             uv run pytest "$@"
else
    # On Linux, use LD_LIBRARY_PATH
    exec env LD_LIBRARY_PATH="${LD_LIBRARY_PATH:-}" uv run pytest "$@"
fi
