"""Pre-rename EverWrap settings keep working after the rename to evernote_harness."""

import asyncio
import os
import subprocess
import sys
from pathlib import Path

from evernote_harness import names
from evernote_harness.connect import KeychainStore, credential_store, policy_path

ROOT = Path(__file__).resolve().parents[1]


def test_new_env_name_wins_over_legacy(monkeypatch):
    monkeypatch.setenv("EVERWRAP_POLICY", "/legacy.json")
    assert names.env("POLICY") == "/legacy.json"
    monkeypatch.setenv("EVERNOTE_HARNESS_POLICY", "/new.json")
    assert names.env("POLICY") == "/new.json"
    assert policy_path() == Path("/new.json")


def test_unset_env_uses_default(monkeypatch):
    monkeypatch.delenv("EVERWRAP_PORT", raising=False)
    monkeypatch.delenv("EVERNOTE_HARNESS_PORT", raising=False)
    assert names.env("PORT", "8000") == "8000"


def test_legacy_env_selects_encrypted_store(monkeypatch, tmp_path):
    for prefix in ("EVERWRAP_", "EVERNOTE_HARNESS_"):
        monkeypatch.delenv(prefix + "CREDENTIAL_KEY_FILE", raising=False)
        monkeypatch.delenv(prefix + "DATA_DIR", raising=False)
    from cryptography.fernet import Fernet
    (tmp_path / "key").write_bytes(Fernet.generate_key())
    monkeypatch.setenv("EVERWRAP_CREDENTIAL_KEY_FILE", str(tmp_path / "key"))
    monkeypatch.setenv("EVERWRAP_DATA_DIR", str(tmp_path))
    assert type(credential_store()).__name__ == "EncryptedFileStore"


def test_policy_file_falls_back_to_legacy_name(tmp_path):
    assert names.default_policy_path(tmp_path) == tmp_path / names.POLICY_FILE
    (tmp_path / names.LEGACY_POLICY_FILE).write_text("{}")
    assert names.default_policy_path(tmp_path) == tmp_path / names.LEGACY_POLICY_FILE
    (tmp_path / names.POLICY_FILE).write_text("{}")
    assert names.default_policy_path(tmp_path) == tmp_path / names.POLICY_FILE


class FakeKeyring:
    def __init__(self, entries):
        self.entries = dict(entries)

    def get_password(self, service, field):
        return self.entries.get((service, field))

    def set_password(self, service, field, value):
        self.entries[(service, field)] = value


def test_keychain_reads_legacy_entry_and_writes_new(monkeypatch):
    keyring = FakeKeyring({(names.LEGACY_KEYCHAIN_SERVICE, "client"): '{"client_id": "legacy",'
                           ' "redirect_uris": ["http://127.0.0.1:8766/callback"]}'})
    monkeypatch.setattr("evernote_harness.connect.secure_keyring", lambda: keyring)
    store = KeychainStore()
    info = asyncio.run(store.get_client_info())
    assert info.client_id == "legacy"
    asyncio.run(store.set_client_info(info))
    assert (names.KEYCHAIN_SERVICE, "client") in keyring.entries


def test_legacy_module_path_still_runs():
    result = subprocess.run([sys.executable, "-c", "import runpy, sys; sys.argv = ['x', '--help'];"
                             " runpy.run_module('everwrap.remote', run_name='__main__')"],
                            cwd=ROOT, env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
                            capture_output=True, text=True, timeout=60)
    assert result.returncode == 0 and "evernote_harness.remote" in result.stdout
