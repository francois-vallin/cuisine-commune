import argparse
import re
from pathlib import Path

PATTERN = re.compile(r"\{\{\s*include:\s*([^{}]+?)\s*\}\}")

def render(text, root, stack=()):
    def include(match):
        path = (root / match.group(1).strip()).resolve()
        if not path.is_relative_to(root) or path.suffix != ".md":
            raise ValueError(f"Inclusion interdite : {path}")
        if path in stack:
            raise ValueError(f"Inclusion circulaire : {path}")
        return render(path.read_text(encoding="utf-8").rstrip(), root, (*stack, path))
    result = PATTERN.sub(include, text)
    if "{{ include:" in result:
        raise ValueError("Inclusion non résolue")
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--library", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    result = render(args.source.read_text(encoding="utf-8"), args.library.resolve())
    args.output.write_text(result.rstrip() + "\n", encoding="utf-8")
