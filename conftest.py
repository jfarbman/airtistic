"""Pytest configuration for the project root.

This file sets up environment variables for native libraries (hidapi, etc.)
so that Python can find them when running tests. It must be in the project root
to be loaded before any test modules are imported.
"""
import os
import sys
from pathlib import Path

# Set up library paths for native libraries (hidapi, etc.)
# This ensures Python can find native libraries when running tests
# These environment variables need to be set before Python imports the libraries

if sys.platform == "darwin":  # macOS
    # Try to detect Homebrew prefix
    homebrew_prefix = os.environ.get("HOMEBREW_PREFIX")
    if not homebrew_prefix:
        # Common Homebrew locations
        for prefix in ["/opt/homebrew", "/usr/local"]:
            if Path(f"{prefix}/lib/libhidapi.dylib").exists():
                homebrew_prefix = prefix
                break
    
    if homebrew_prefix:
        lib_path = f"{homebrew_prefix}/lib"
        # Set DYLD_FALLBACK_LIBRARY_PATH for macOS
        # Note: DYLD_LIBRARY_PATH is restricted by SIP, so we use FALLBACK
        current_fallback = os.environ.get("DYLD_FALLBACK_LIBRARY_PATH", "")
        if lib_path not in current_fallback:
            os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = (
                f"{lib_path}:{current_fallback}" if current_fallback else lib_path
            )
        # Also try DYLD_LIBRARY_PATH (may be restricted by SIP but worth trying)
        current_lib = os.environ.get("DYLD_LIBRARY_PATH", "")
        if lib_path not in current_lib:
            os.environ["DYLD_LIBRARY_PATH"] = (
                f"{lib_path}:{current_lib}" if current_lib else lib_path
            )

elif sys.platform.startswith("linux"):  # Linux
    # On Linux, add common library paths
    lib_paths = ["/usr/lib", "/usr/local/lib"]
    current_ld_path = os.environ.get("LD_LIBRARY_PATH", "")
    for lib_path in lib_paths:
        if Path(lib_path).exists() and lib_path not in current_ld_path:
            os.environ["LD_LIBRARY_PATH"] = (
                f"{lib_path}:{current_ld_path}" if current_ld_path else lib_path
            )
