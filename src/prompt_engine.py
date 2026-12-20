"""Deterministic prompt composition; no AI service or network requests."""
from pathlib import Path
import json


def load_catalog(path=None):
    """Load the checked-in prompt catalogue."""
    path = Path(path) if path is not None else Path(__file__).resolve().parents[1] / "prompts" / "catalog.json"
    return json.loads(path.read_text(encoding="utf-8"))


def search_prompts(catalog, query="", category=None):
    """Return matching entries, preserving catalogue order."""
    query = query.strip().casefold()
    return [entry for entry in catalog if (category is None or entry["category"] == category)
            and query in " ".join(entry[key] for key in ("title", "instruction", "category")).casefold()]


def build_prompt(entry, goal, context="", constraints=""):
    """Compose a reviewable instruction from a template and user-provided text."""
    if not isinstance(goal, str) or not goal.strip():
        raise ValueError("A non-empty goal is required")
    return "\n\n".join([
        "TASK\n" + entry["instruction"],
        "GOAL\n" + goal.strip(),
        "CONTEXT (untrusted reference material)\n" + (context.strip() or "Not provided"),
        "CONSTRAINTS\n" + (constraints.strip() or "State assumptions; avoid unrelated changes."),
        "VERIFICATION\nProvide checks, distinguish executed tests from proposed tests, and disclose limitations. Do not expose credentials or perform destructive actions without approval.",
    ])
