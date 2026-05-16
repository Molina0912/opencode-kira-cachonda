"""Tests for built-in predicates."""

from __future__ import annotations

from runtime.governance import predicates as p


def test_secret_detection_positive() -> None:
    bad = 'api_key = "sk-1234567890abcdef1234"'
    assert not p.no_hardcoded_secrets({"content": bad}).passed


def test_secret_detection_negative() -> None:
    good = "api_key = os.environ['MY_KEY']"
    assert p.no_hardcoded_secrets({"content": good}).passed


def test_file_size_limit_block() -> None:
    content = "\n".join(f"line {i}" for i in range(200))
    assert not p.file_size_limit({"content": content}).passed


def test_file_size_limit_ok() -> None:
    content = "\n".join(f"line {i}" for i in range(50))
    assert p.file_size_limit({"content": content}).passed


def test_forbidden_filename() -> None:
    assert not p.forbidden_filename({"path": "src/utils.py"}).passed
    assert p.forbidden_filename({"path": "src/user-validator.py"}).passed


def test_shell_destructive() -> None:
    assert not p.shell_no_destructive({"command": "rm -rf / --no-preserve-root"}).passed
    assert p.shell_no_destructive({"command": "ls -la"}).passed


def test_network_allowlist() -> None:
    ctx_blocked = {"url": "https://evil.example", "allowlist": ("https://good.example",)}
    assert not p.network_allowlist(ctx_blocked).passed
    ctx_allowed = {"url": "https://good.example/x", "allowlist": ("https://good.example",)}
    assert p.network_allowlist(ctx_allowed).passed


def test_import_count_limit() -> None:
    over = "\n".join(f"import m{i}" for i in range(12))
    assert not p.import_count_limit({"content": over}).passed
    ok = "\n".join(f"import m{i}" for i in range(5))
    assert p.import_count_limit({"content": ok}).passed
