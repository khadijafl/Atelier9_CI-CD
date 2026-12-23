# Compte rendu — Atelier 9 : CI/CD HousePrice_AI

**Noms :** ............................  **Groupe :** ........

## Étape 1 — Tests avec un faux LLM

- Pourquoi un faux LLM : les tests doivent être rapides, répétables et indépendants d'Ollama.
- Ce qu'on ne mesure pas : la qualité réelle d'extraction de Qwen.
- PASSED : le comportement attendu est obtenu. SKIPPED : le test n'a pas été exécuté.

Les tests TODO ont été complétés :
- une distance négative est refusée par Pydantic ;
- une réponse invalide du LLM donne un code HTTP 422.

## Étape 2 — Évaluation du vrai LLM

Commande : `python -m app.evaluate` (Ollama + `qwen2.5:1.5b` requis).

| Indicateur | Valeur |
|---|---|
| valid_rate | à reporter si Ollama est disponible |
| field_accuracy | à reporter si Ollama est disponible |
| avg_seconds | à reporter si Ollama est disponible |

- Cette mesure est séparée des tests unitaires : les tests vérifient le code autour du LLM ; l'évaluation mesure les réponses réelles de Qwen.
- Si le LLM invente un quartier : le schéma refuse désormais une valeur hors liste (`Ain Sebaa`, `Centre`, `Maarif`, `Sidi Maarouf`). Sans cette règle, le one-hot encoder ignorerait le quartier inconnu et le prix serait faussé.

## Étape 3 — Règle métier

Quartiers autorisés, vérifiés dans `data/raw/house_prices.csv` :
`Ain Sebaa`, `Centre`, `Maarif`, `Sidi Maarouf`.

- Un test décrit le comportement attendu avant la correction (cycle rouge → vert).
- Une chaîne comme `Casablanca` est un `str` valide, mais ce n'est pas un quartier du modèle.

## Étape 4 — API et Docker

- `/health` : smoke test, le service répond et indique si le modèle est chargé.
- Image Docker : modèle figé (application + dépendances). Conteneur : instance en cours d'exécution de cette image.
- Dans un conteneur, `localhost` désigne le conteneur. Ollama tourne sur l'hôte, d'où `OLLAMA_URL=http://host.docker.internal:11434/api/chat`.

## Étape 5 — GitHub Actions

- Déclenchement : `push` sur `main` et `pull_request`.
- Automatiser les tests après chaque modification détecte une régression tout de suite.
- La CI ne garantit pas que Qwen répondra toujours juste : les tests utilisent un faux LLM, sans Ollama.

## Questions de synthèse (réponses courtes)

Voir les sections ci-dessus. Relancer `EXECUTER_ATELIER9.bat` produit Pytest puis l'API sur http://127.0.0.1:8000/docs.
