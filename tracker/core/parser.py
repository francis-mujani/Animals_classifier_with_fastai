import re
from typing import Optional
import yaml

REQUIRED_FIELDS = {"module_code", "task_id", "agent_name", "status", "environment"}
VALID_STATUSES = {"todo", "in_progress", "blocked", "completed", "cancelled"}
VALID_ENVIRONMENTS = {"dev", "staging", "prod"}

_FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?", re.DOTALL)


def parse_md_report(content: str) -> dict:
    """
    Parse a .md file with YAML frontmatter.
    Returns {"meta": dict, "body": str, "errors": list[str]}.
    """
    errors = []
    meta = {}
    body = content

    match = _FRONTMATTER_RE.match(content)
    if not match:
        errors.append("No YAML frontmatter found. Expected content between '---' delimiters.")
        return {"meta": meta, "body": body, "errors": errors}

    raw_yaml = match.group(1)
    body = content[match.end():]

    try:
        meta = yaml.safe_load(raw_yaml) or {}
    except yaml.YAMLError as exc:
        errors.append(f"YAML parse error: {exc}")
        return {"meta": meta, "body": body, "errors": errors}

    # ── Field validation ──────────────────────────────────────────────────────
    missing = REQUIRED_FIELDS - set(meta.keys())
    for f in sorted(missing):
        errors.append(f"Missing required field: '{f}'")

    if "status" in meta and meta["status"] not in VALID_STATUSES:
        errors.append(
            f"Invalid status '{meta['status']}'. Allowed: {sorted(VALID_STATUSES)}"
        )

    if "environment" in meta and meta["environment"] not in VALID_ENVIRONMENTS:
        errors.append(
            f"Invalid environment '{meta['environment']}'. Allowed: {sorted(VALID_ENVIRONMENTS)}"
        )

    pct = meta.get("completion_percentage_impact", 0)
    if not isinstance(pct, (int, float)) or not (0 <= pct <= 100):
        errors.append("'completion_percentage_impact' must be an integer between 0 and 100.")

    return {"meta": meta, "body": body.strip(), "errors": errors}


def build_preview_table(meta: dict) -> list[tuple[str, str]]:
    rows = []
    for key in ["module_code", "task_id", "agent_name", "status", "environment",
                "completion_percentage_impact"]:
        rows.append((key, str(meta.get(key, "—"))))
    return rows
