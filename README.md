# Cuisine commune

Bibliothèque des cinq recettes traditionnelles de François Vallin.

## Recettes

- [boeuf-bourguignon](https://github.com/francois-vallin/boeuf-bourguignon)
- [pot-au-feu](https://github.com/francois-vallin/pot-au-feu)
- [coq-au-vin](https://github.com/francois-vallin/coq-au-vin)
- [civet-de-sanglier](https://github.com/francois-vallin/civet-de-sanglier)
- [civet-de-chevreuil](https://github.com/francois-vallin/civet-de-chevreuil)

## Fonctionnement

Les sources Markdown utilisent `{{ include:chemin.md }}`. Le moteur `scripts/build.py` développe les inclusions depuis la bibliothèque locale et produit un document autonome. Les chemins sont relatifs à la bibliothèque. Les dépendances doivent être épinglées à un commit Git. Ne pas modifier directement les documents générés.

## Maintenance

- Modifier `ingredients.md` et `instructions.md` dans chaque dépôt de recette.
- `sources/recette.md` assemble les fichiers locaux via `{{ include:local:ingredients.md }}` et les techniques communes via `{{ include:techniques/mijotage.md }}`.
- `recette.yml` définit les chemins `source` et `sortie` (configuration YAML plate, valeurs textuelles simples).
- Le workflow central génère `recette-complete.md` et enregistre le commit de la bibliothèque dans `cuisine-commune.lock`.
- Actualisation lors des modifications locales et chaque lundi à 05 h 23 UTC, ou manuellement via Actions.
- Les README historiques restent conservés ; la recette complète générée est la référence de lecture actualisée.

