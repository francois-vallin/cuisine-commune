# Cuisine commune

Bibliothèque des cinq recettes traditionnelles de François Vallin.

## Recettes

- [boeuf-bourguignon](https://github.com/francois-vallin/boeuf-bourguignon)
- [pot-au-feu](https://github.com/francois-vallin/pot-au-feu)
- [coq-au-vin](https://github.com/francois-vallin/coq-au-vin)
- [civet-de-sanglier](https://github.com/francois-vallin/civet-de-sanglier)
- [civet-de-chevreuil](https://github.com/francois-vallin/civet-de-chevreuil)

## Fonctionnement

Les sources Markdown utilisent `{{ include:chemin.md }}`. Le moteur `scripts/build.py` développe les inclusions depuis la bibliothèque locale et produit un document autonome. Les chemins sont relatifs à la bibliothèque. La bibliothèque suit la branche main ; le commit effectivement utilisé est enregistré dans cuisine-commune.lock. Ne pas modifier directement les documents générés.

## Maintenance

- Modifier `ingredients.md` et `instructions.md` dans chaque dépôt de recette.
- `sources/recette.md` assemble les fichiers locaux via `{{ include:local:ingredients.md }}` et les techniques communes via `{{ include:techniques/mijotage.md }}`.
- `recette.yml` définit les chemins `source` et `sortie` (configuration YAML plate, valeurs textuelles simples).
- Le workflow central génère `recette-complete.md` et enregistre le commit de la bibliothèque dans `cuisine-commune.lock`.
- Actualisation lors des modifications locales et chaque lundi à 05 h 23 UTC, ou manuellement via Actions.
- Les README historiques restent conservés ; la recette complète générée est la référence de lecture actualisée.


## État stable

Les cinq recettes ont été générées avec succès et contrôlées le 24 décembre 2026. Les quantités restent dans les ingrédients Markdown. Les licences existantes sont conservées ; aucune nouvelle licence n’est attribuée sans décision du propriétaire.

## Paramètres culinaires

Les directives `{{ var:nom }}` utilisent les valeurs textuelles de `recette.yml`, y compris dans les modules communs. Les paramètres absents provoquent une erreur de génération. Les portions et durées sont centralisées ; les quantités des ingrédients ne sont pas recalculées automatiquement.

## Référentiel de cuisson

La matrice `appareils/compatibilites.yml` documente les appareils, énergies et 15 configurations de mijotage retenues. `cuisson/mijotage.md` présente ces configurations et inclut les procédures de cuisinière, four, cheminée à bois et sécurité. La matrice exécutable est `appareils/compatibilites.json` ; le YAML reste une présentation documentaire. Le script `scripts/variants.py` génère les quinze variantes et leur index dans chaque dépôt.
