# Display

Add your description here

## Setup

### Prerequisites

#### macOS
Install the hidapi system library using Homebrew:
```bash
brew install hidapi
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install -y libhidapi-dev
```

#### Linux (Fedora)
```bash
sudo dnf install hidapi-devel
```

### Installation

#### Quick Setup (macOS)
Run the setup script:
```bash
chmod +x setup.sh
./setup.sh
```

#### Manual Setup
Install Python dependencies:
```bash
uv sync --all-extras
```

## Development

### Running Tests

Tests use native libraries (hidapi). To ensure Python can find them, use the wrapper script:

```bash
./pytest.sh
```

Or set the library path manually before running pytest with uv:

**macOS:**
```bash
export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib:/usr/local/lib
uv run pytest
```

**Linux:**
```bash
export LD_LIBRARY_PATH=/usr/lib:/usr/local/lib
uv run pytest
```

### Running with Coverage
```bash
./pytest.sh --cov=src --cov-report=html
```

## Project Structure

```
display/
├── data/
│   └── coordinates.json
├── src/
│   ├── main.py
│   └── mouse.py
├── tests/
│   └── unit/
│       └── test_mouse.py
└── pyproject.toml
```
