#!/bin/bash
set -e

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "This script is for macOS only. Please install hidapi manually for your OS."
    exit 1
fi

# Check if Homebrew is installed
if ! command -v brew &> /dev/null; then
    echo "Homebrew is not installed. Please install it first: https://brew.sh"
    exit 1
fi

# Check if hidapi is already installed
if brew list hidapi &> /dev/null; then
    echo "hidapi is already installed."
else
    echo "Installing hidapi..."
    brew install hidapi
fi

# Install Python dependencies
echo "Installing Python dependencies..."
uv sync --all-extras

# Reinstall hid package to ensure it can find the native libraries
echo "Reinstalling hid package to link with native libraries..."
uv pip install --force-reinstall --no-deps hid

echo "Setup complete!"
