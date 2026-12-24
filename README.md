# Gestion d'une université

Un petit logiciel en Python pour gérer une université : ses facultés, ses départements, ses années, ses étudiants et leurs notes.

![L'interface, avec les étudiants de L1 et leur moyenne](images/interface.png)

C'est mon premier projet en programmation objet. Je l'ai écrit en juillet 2024 comme projet final d'un cours de Python, avec une première interface graphique. Je l'ai repris en 2026 pour séparer les classes de l'affichage et refaire l'interface.

## Ce qu'il fait

- Ajouter des facultés, des départements, des années et des étudiants
- Noter les étudiants, avec des coefficients, et calculer leur moyenne
- Classer une année de la meilleure moyenne à la moins bonne
- Faire passer un étudiant dans l'année suivante

| Fichier | Rôle |
| --- | --- |
| `universite.py` | les classes : université, faculté, département, année, étudiant, note |
| `interface.py` | la fenêtre, avec PyQt5 |
| `tests/` | 6 tests sur les moyennes, le classement et les passages |
| `version-2024/` | la première version, telle que je l'avais rendue |

## Lancer le projet

```bash
pip install -r requirements.txt
python interface.py
python -m pytest
```
