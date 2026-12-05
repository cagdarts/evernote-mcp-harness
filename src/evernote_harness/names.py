"""Project names, plus the pre-rename EverWrap names still accepted from existing installs.

Settings are read under the EVERNOTE_HARNESS_ prefix first, then the legacy
EVERWRAP_ prefix. When both are set, the new name wins.
"""

import os
from pathlib import Path

DISPLAY_NAME = "Local Harness for Evernote MCP"
ENV_PREFIX = "EVERNOTE_HARNESS_"
LEGACY_ENV_PREFIX = "EVERWRAP_"
POLICY_FILE = ".evernote-harness-local.json"
LEGACY_POLICY_FILE = ".everwrap-local.json"
KEYCHAIN_SERVICE = "EvernoteHarness:official-evernote-mcp"
LEGACY_KEYCHAIN_SERVICE = "EverWrap:official-evernote-mcp"
ROOT = Path(__file__).resolve().parents[2]


def env(name: str, default: str | None = None) -> str | None:
    value = os.environ.get(ENV_PREFIX + name)
    if value is None:
        value = os.environ.get(LEGACY_ENV_PREFIX + name)
    return default if value is None else value


def env_name(name: str) -> str:
    return ENV_PREFIX + name


def default_policy_path(root: Path = ROOT) -> Path:
    """The policy beside the checkout; a legacy-named file is used until it is renamed."""
    path, legacy = root / POLICY_FILE, root / LEGACY_POLICY_FILE
    return legacy if not path.exists() and legacy.exists() else path
