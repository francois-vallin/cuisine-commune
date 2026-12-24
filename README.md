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

Migration progressive : les recettes existantes restent disponibles jusqu’à validation de leur génération.
