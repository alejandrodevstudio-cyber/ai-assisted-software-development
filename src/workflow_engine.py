"""Deterministic workflow progress tracking; evidence is not independently verified."""


def workflow_progress(workflow, completed):
    """Return ordered pending steps and completion ratio from supplied step indices."""
    steps = workflow["steps"]
    done = set(completed)
    if any(type(i) is not int or not 1 <= i <= len(steps) for i in done):
        raise ValueError("Invalid step index")
    return {"completed": len(done), "total": len(steps),
            "pending": [s["title"] for i, s in enumerate(steps, 1) if i not in done],
            "ready_for_review": bool(steps) and len(done) == len(steps)}


def search_workflows(catalog, query=""):
    """Case-insensitive title and trigger search."""
    term = query.strip().casefold()
    return [w for w in catalog if term in (w["title"] + " " + w["trigger"]).casefold()]


def render_template(template, values):
    """Render headings, preserving placeholders for missing information."""
    return "# " + template["title"] + "\n\n" + "\n\n".join(
        "## " + section + "\n\n" + (str(values.get(section, "")).strip() or "[Not provided]")
        for section in template["sections"]) + "\n"
