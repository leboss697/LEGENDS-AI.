# LEGENDS AI Mini V0.1 — démonstrateur

> **Une première démonstration expérimentale du projet LEGENDS AI.**
>
> Cette version montre une petite mémoire persistante et un mécanisme d'associations apprises explicitement. Elle sert à présenter une direction de recherche inspirée de certains mécanismes du cerveau humain. Ce n'est pas encore une intelligence artificielle générale, ni une reproduction du cerveau, ni un grand réseau neuronal.

## Ce que cette démonstration sait faire

- discuter dans un terminal avec des réponses simples ;
- mémoriser des faits fournis par l'utilisateur ;
- créer des associations entre des éléments ;
- renforcer progressivement une association lorsqu'elle est enseignée plusieurs fois ;
- apprendre une réponse à une question précise ;
- retrouver des faits proches d'un message ;
- conserver la mémoire entre les redémarrages grâce à SQLite.

## Ce qu'elle ne sait pas encore faire

- comprendre le langage comme un humain ;
- raisonner de manière générale ;
- apprendre seule à partir de toutes les conversations ;
- modifier un grand réseau neuronal ;
- reproduire les mécanismes biologiques du cerveau.

Les associations et les réponses sont enregistrées explicitement. Cette limite est volontaire : elle rend la démonstration compréhensible, testable et contrôlable.

## Installation

Prérequis : Python 3.10 ou plus récent. Aucune dépendance externe n'est nécessaire.

Depuis le dossier du dépôt :

```bash
cd demo
python legends_ai_mini.py
```

Sous Windows, si la commande `python` n'est pas reconnue, essayer :

```powershell
py legends_ai_mini.py
```

## Essai rapide

Dans la conversation, saisir :

```text
/remember Paris | est la capitale de | la France
/associate Paris | France
/teach Quelle est la capitale de la France ? | Paris est la capitale de la France.
/memory
Quelle est la capitale de la France ?
```

Fermer puis relancer le programme : les informations sont toujours présentes.

## Où est stockée la mémoire ?

Le programme crée automatiquement le fichier `legends_memory.sqlite3` dans le dossier `demo`. Ce fichier contient les faits, associations et réponses enseignés. Il reste sur l'ordinateur.

Pour réinitialiser la démonstration, fermer le programme puis supprimer ce fichier.

## Architecture simplifiée

```text
Utilisateur
    |
    v
Conversation dans le terminal
    |
    v
Moteur associatif Python
    |             |
    v             v
Mémoire SQLite   Associations pondérées
    |
    v
Rappel de faits et réponses apprises
```

## Pourquoi cette première version ?

Le but est de disposer d'un prototype réellement exécutable avant de développer des composants plus complexes : représentation neuronale, apprentissage expérimental, attention, consolidation et mécanismes de rappel.

Cette démonstration utilise uniquement Python et SQLite. **Elle ne prétend pas déjà posséder un cerveau artificiel.**

---

**LEGENDS AI — Comprendre. Apprendre. Évoluer.**
