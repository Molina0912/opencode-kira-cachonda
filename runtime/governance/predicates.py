"""Built-in rule predicates.

Each predicate receives the evaluation context and returns ``RuleOutcome``.
Predicates are referenced from ``*.rule.json`` via dotted refs, e.g.
``runtime.governance.predicates:no_hardcoded_secrets``.

Predicates MUST be pure and side-effect free.
"""

from __future__ import annotations

import re
from typing import Any

from runtime.governance.rule_engine import RuleOutcome

_SECRET_PATTERNS = (
    re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*=\s*['\"][A-Za-z0-9/_+\-]{12,}['\"]"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
)

_FORBIDDEN_NAMES = {
    "utils",
    "helpers",
    "manager",
    "handler",
    "functions",
    "lib",
    "core",
    "main",
    "utilities",
    "misc",
    "shared",
    "common",
}


def no_hardcoded_secrets(ctx: dict[str, Any]) -> RuleOutcome:
    text: str = ctx.get("content", "") or ""
    for pat in _SECRET_PATTERNS:
        m = pat.search(text)
        if m:
            return RuleOutcome(False, f"possible secret matched pattern: {pat.pattern[:30]}")
    return RuleOutcome(True)


def file_size_limit(ctx: dict[str, Any]) -> RuleOutcome:
    content: str = ctx.get("content", "") or ""
    lines = content.count("\n") + 1 if content else 0
    if lines > 150:
        return RuleOutcome(False, f"file has {lines} lines (>150)")
    return RuleOutcome(True)


def forbidden_filename(ctx: dict[str, Any]) -> RuleOutcome:
    path: str = ctx.get("path", "") or ""
    stem = path.rsplit("/", 1)[-1].split(".")[0]
    if stem in _FORBIDDEN_NAMES:
        return RuleOutcome(False, f"forbidden generic name: {stem}")
    return RuleOutcome(True)


def shell_no_destructive(ctx: dict[str, Any]) -> RuleOutcome:
    cmd: str = ctx.get("command", "") or ""
    blacklist = ("rm -rf /", "mkfs", ":(){:|:&};:", "dd if=/dev/zero of=/dev/sda")
    if any(b in cmd for b in blacklist):
        return RuleOutcome(False, f"destructive command blocked: {cmd[:60]}")
    return RuleOutcome(True)


def network_allowlist(ctx: dict[str, Any]) -> RuleOutcome:
    url: str = ctx.get("url", "") or ""
    allowlist: tuple[str, ...] = ctx.get("allowlist", ()) or ()
    if not allowlist:
        return RuleOutcome(True)  # no allowlist configured => permit
    if any(url.startswith(a) for a in allowlist):
        return RuleOutcome(True)
    return RuleOutcome(False, f"network target not in allowlist: {url}")


def import_count_limit(ctx: dict[str, Any]) -> RuleOutcome:
    content: str = ctx.get("content", "") or ""
    count = sum(
        1 for ln in content.splitlines() if ln.startswith(("import ", "from ")) or " require(" in ln
    )
    if count > 10:
        return RuleOutcome(False, f"{count} imports (>10)")
    return RuleOutcome(True)


def validate_javascript_exports(ctx: dict[str, Any]) -> RuleOutcome:
    """Validate JavaScript/TypeScript exports exist and are used correctly."""
    content: str = ctx.get("content", "") or ""
    path: str = ctx.get("path", "") or ""

    if not any(path.endswith(ext) for ext in (".js", ".ts", ".jsx", ".tsx", ".mjs")):
        return RuleOutcome(True)

    errors = []

    # Check for common JS errors FIRST: unclosed brackets, missing semicolons
    # This runs regardless of whether there are exports
    open_braces = content.count("{")
    close_braces = content.count("}")
    open_parens = content.count("(")
    close_parens = content.count(")")
    open_brackets = content.count("[")
    close_brackets = content.count("]")

    if open_braces != close_braces:
        errors.append(f"mismatched braces: {open_braces} open, {close_braces} close")
    if open_parens != close_parens:
        errors.append(f"mismatched parentheses: {open_parens} open, {close_parens} close")
    if open_brackets != close_brackets:
        errors.append(f"mismatched brackets: {open_brackets} open, {close_brackets} close")

    if errors:
        return RuleOutcome(False, "; ".join(errors[:3]))

    # Check for export statements
    export_patterns = [
        r"^export\s+(const|let|var|function|class|type|interface)\s+(\w+)",
        r"^export\s*\{\s*(\w+)",
        r"^export\s+default\s+",
    ]

    exports = set()
    for line in content.splitlines():
        for pattern in export_patterns:
            match = re.match(pattern, line.strip())
            if match:
                if len(match.groups()) >= 2:
                    exports.add(match.group(2))
                elif match.group(0).startswith("export {"):
                    # export { foo, bar }
                    inside = re.findall(r"(\w+)", line[line.index("{") + 1 : line.index("}")])
                    exports.update(inside)
                elif "export default" in match.group(0):
                    exports.add("default")
                else:
                    exports.add(match.group(1))

    # Check for undefined variable usage patterns (common errors)
    undefined_patterns = [
        (r"\{\s*(\w+)[,\s}]\s*=\s*[^=]", "possible destructuring without declaration"),
        (r"(\w+)\s*\?\?\s*=", "nullish assignment"),
    ]

    for pattern, desc in undefined_patterns:
        for match in re.finditer(pattern, content):
            var_name = match.group(1) if match.groups() else None
            if var_name and var_name not in exports and not var_name[0].isupper():
                # Skip class names (PascalCase) and common built-ins
                if var_name not in ("undefined", "null", "true", "false", "NaN", "Infinity"):
                    errors.append(f"possible undefined variable: {var_name}")

    if errors:
        return RuleOutcome(False, "; ".join(errors[:3]))
    return RuleOutcome(True)
