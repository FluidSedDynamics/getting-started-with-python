"""Make the student (blank) version of every completed notebook.

How it works
------------
Write and run the *completed* notebook in ``<module>/completed/``. In any code
cell whose answer students should write themselves, make the first line

    # Solution

The script copies each completed notebook to ``<module>/notebooks/`` and, in
that copy, replaces every "# Solution" cell with a blank "# Your code here"
cell. Any comment lines right after "# Solution" (hints) are kept. All outputs
are cleared.

Helper files that notebooks import or load (*.py and *.mplstyle, and anything
in a completed/fonts/ folder) are copied from completed/ to notebooks/ unchanged.

Run it from the repository root after editing a completed notebook:

    uv run python tools/make_student_versions.py

Use --check to only report student versions that are out of date (used by CI).
"""

import copy
import json
import sys
from pathlib import Path

MARKER = "# solution"
HELPER_SUFFIXES = {".py", ".mplstyle"}


def student_version(nb: dict) -> dict:
    nb = copy.deepcopy(nb)
    for cell in nb["cells"]:
        if cell["cell_type"] != "code":
            continue
        cell["outputs"] = []
        cell["execution_count"] = None
        lines = "".join(cell["source"]).splitlines()
        if lines and lines[0].strip().lower() == MARKER:
            hints = []
            for line in lines[1:]:
                if line.strip().startswith("#"):
                    hints.append(line)
                else:
                    break
            cell["source"] = "\n".join(hints + ["# Your code here", ""])
    return nb


def main() -> int:
    check = "--check" in sys.argv
    root = Path(__file__).resolve().parent.parent
    stale = []
    for done in sorted(root.glob("*/completed/*.ipynb")):
        target = done.parent.parent / "notebooks" / done.name
        original = json.loads(done.read_text(encoding="utf-8"))
        if not any("".join(c["source"]).lower().startswith(MARKER) for c in original["cells"]):
            continue  # nothing for students to fill in (e.g. check_install)
        nb = student_version(original)
        text = json.dumps(nb, indent=1, ensure_ascii=False) + "\n"
        if target.exists() and target.read_text(encoding="utf-8") == text:
            continue
        stale.append(target.relative_to(root))
        if not check:
            target.parent.mkdir(exist_ok=True)
            target.write_text(text, encoding="utf-8")
    helpers = [f for f in root.glob("*/completed/*") if f.suffix in HELPER_SUFFIXES]
    helpers += [f for f in root.glob("*/completed/fonts/*") if f.is_file()]   # fonts for paperfig.py
    for src in sorted(helpers):
        module = next(p for p in src.parents if p.name == "completed").parent
        target = module / "notebooks" / src.relative_to(module / "completed")
        if target.exists() and target.read_bytes() == src.read_bytes():
            continue
        stale.append(target.relative_to(root))
        if not check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(src.read_bytes())
    for path in stale:
        print(("out of date: " if check else "wrote: ") + str(path))
    return 1 if (check and stale) else 0


if __name__ == "__main__":
    sys.exit(main())
