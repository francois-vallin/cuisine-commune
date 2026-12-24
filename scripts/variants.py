import json
import subprocess
import sys
from pathlib import Path

library = Path(__file__).resolve().parents[1]
matrix = json.loads((library / "appareils/compatibilites.json").read_text())["mijotage"]
links = ["# Variantes de cuisson", ""]
for material, appliances in matrix.items():
    for appliance, energies in appliances.items():
        for energy in energies:
            name = f"{material}-{appliance}-{energy}.md"
            subprocess.run([sys.executable, str(library / "scripts/build.py"), "--config", "recette.yml", "--materiau", material, "--appareil", appliance, "--energie", energy, "--variant-output", f"variantes/{name}"], check=True)
            content = Path("variantes", name).read_text()
            assert "{{ include:" not in content and "{{ var:" not in content
            assert "## Mode de cuisson choisi" in content, name
            assert "## Conservation et réchauffage" in content, name
            assert "(variantes/README.md)" not in content, name
            assert "## Ingrédients" in content and "## Préparation" in content, name
            links.append(f"- [{material.capitalize()} · {appliance} · {energy}]({name})")
assert len(links) == 17
Path("variantes/README.md").write_text("\n".join(links) + "\n", encoding="utf-8")
