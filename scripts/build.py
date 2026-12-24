import argparse
import re
import json
from pathlib import Path

PATTERN = re.compile(r"\{\{\s*include:\s*([^{}]+?)\s*\}\}")

def render(text, root, stack=(), local=None):
    def include(match):
        name = match.group(1).strip()
        base = local if name.startswith("local:") else root
        if base is None:
            raise ValueError("Inclusion locale sans racine")
        path = (base / name.removeprefix("local:")).resolve()
        if not path.is_relative_to(base) or path.suffix != ".md":
            raise ValueError(f"Inclusion interdite : {path}")
        if path in stack:
            raise ValueError(f"Inclusion circulaire : {path}")
        return render(path.read_text(encoding="utf-8").rstrip(), root, (*stack, path), local)
    result = PATTERN.sub(include, text)
    if "{{ include:" in result:
        raise ValueError("Inclusion non résolue")
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path, nargs="?")
    parser.add_argument("output", type=Path, nargs="?")
    parser.add_argument("--config", type=Path)
    parser.add_argument("--variant-output", type=Path)
    parser.add_argument("--appareil", choices=["cuisiniere", "four", "cheminee"])
    parser.add_argument("--energie", choices=["bois", "charbon-mineral", "gaz", "electricite"])
    parser.add_argument("--materiau", choices=["fonte", "inox"])
    parser.add_argument("--library", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    local = Path.cwd().resolve()
    config = {}
    if args.config:
        local = args.config.resolve().parent
        config = {}
        for line in args.config.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.lstrip().startswith("#"):
                key, value = line.split(":", 1)
                config[key.strip()] = value.strip()
        args.source = (local / config["source"]).resolve()
        args.output = (local / config["sortie"]).resolve()
    if args.variant_output:
        args.output = (local / args.variant_output).resolve()
    if not args.source or not args.output:
        parser.error("Source et sortie requises")
    if not args.source.resolve().is_relative_to(local) or not args.output.resolve().is_relative_to(local):
        raise ValueError("Chemin hors dépôt")
    source = args.source.read_text(encoding="utf-8")
    selection = (args.appareil, args.energie, args.materiau)
    if any(selection):
        if not all(selection):
            parser.error("Préciser appareil, énergie et matériau ensemble")
        appareil, energie, materiau = selection
        allowed = json.loads((args.library / "appareils/compatibilites.json").read_text(encoding="utf-8"))["mijotage"]
        if energie not in allowed[materiau].get(appareil, set()):
            parser.error("Configuration non retenue dans le référentiel")
        module = "appareils/cheminee/bois.md" if appareil == "cheminee" else f"appareils/{appareil}/{energie}.md"
        source = source.replace("{{ include:cuisson/mijotage.md }}", "## Mode de cuisson choisi\n\n" + f"{appareil.capitalize()} · {energie} · {materiau}\n\n" + "{{ include:" + module + " }}\n\n{{ include:securite/combustibles.md }}")
    result = render(source, args.library.resolve(), local=local)
    if all(selection):
        result = result.replace("(variantes/README.md)", "(README.md)")
        result = result.replace("Cocotte en fonte ou récipient inox avec couvercle, selon le mode de cuisson.", "Cocotte en fonte avec couvercle adaptée à l'appareil." if materiau == "fonte" else "Récipient inox avec couvercle adapté à l'appareil.")
        labels = {"cheminee": "Cheminée", "cuisiniere": "Cuisinière", "four": "Four", "charbon-mineral": "charbon minéral", "electricite": "électricité"}
        result = result.replace(f"{appareil.capitalize()} · {energie} · {materiau}", f"{labels.get(appareil, appareil.capitalize())} · {labels.get(energie, energie)} · {materiau}")
    def variable(match):
        key = match.group(1).strip()
        if key not in config:
            raise ValueError(f"Paramètre absent : {key}")
        return config[key]
    result = re.sub(r"\{\{\s*var:\s*([^{}]+?)\s*\}\}", variable, result)
    result = re.sub(r"\n(?:[ \t]*\n){2,}", "\n\n", result)
    if "{{ var:" in result:
        raise ValueError("Paramètre non résolu")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(result.rstrip() + "\n", encoding="utf-8")
