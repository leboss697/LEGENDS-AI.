# Architecture envisagée de LEGENDS AI

> **Statut : document de conception.** Cette architecture décrit une direction de travail. Elle n'est pas encore implémentée et pourra évoluer après les premiers prototypes.

## 1. Objectif

Concevoir un système local composé de modules clairement séparés : une interface, un moteur central, un modèle neuronal expérimental, une mémoire persistante, des outils internes et une couche d'évaluation.

La séparation des composants doit faciliter les tests, le remplacement d'un module et la compréhension du fonctionnement global.

## 2. Vue d'ensemble

```mermaid
flowchart TD
    A[Entrée utilisateur] --> B[Interface]
    B --> C[Validation et préparation]
    C --> D[Moteur central]
    D <--> E[Module neuronal]
    D <--> F[Module mémoire]
    D <--> G[Outils internes]
    D --> H[Réponse]
    H --> B
    D --> I[Journal technique]
    E --> J[Évaluation]
    F --> J
    G --> J
```

## 3. Modules

### Interface

Responsabilités envisagées :
- recevoir les messages ;
- afficher les réponses et les erreurs ;
- présenter les paramètres utiles ;
- permettre de consulter et gérer les données mémorisées.

L'interface ne doit pas contenir toute la logique du système. Elle communiquera avec le moteur par une frontière clairement définie.

### Moteur central

Le moteur central coordonnera les modules. Il devra notamment :
- recevoir une demande structurée ;
- décider quels composants appeler ;
- gérer les erreurs et les délais ;
- contrôler les échanges avec la mémoire ;
- produire une réponse à transmettre à l'interface.

Il devra rester testable indépendamment de l'interface graphique.

### Modèle neuronal expérimental

Le modèle neuronal est un axe de recherche majeur. Sa forme, sa taille, ses données et sa méthode d'entraînement ne sont pas encore déterminées.

Les premières expériences devront rester petites et mesurables. Il faudra documenter :
- l'architecture testée ;
- les données utilisées et leur provenance ;
- les paramètres d'entraînement ;
- les ressources nécessaires ;
- les résultats et limites observés.

Aucune performance n'est promise à ce stade.

### Mémoire locale

La mémoire devra séparer au minimum :
- le contexte temporaire d'une session ;
- les informations persistantes explicitement gérées ;
- les journaux techniques utiles au diagnostic.

Les opérations de base seront l'ajout, la lecture, la recherche, la mise à jour, la suppression et la sauvegarde. Les données devront avoir un format documenté.

### Apprentissage et évaluation

L'apprentissage ne devra pas modifier silencieusement le système sans possibilité de contrôle. Les expériences devront être versionnées et comparées à une référence.

Une évaluation minimale devra mesurer la qualité des sorties sur un jeu de tests fixe, la stabilité et les ressources consommées.

### Stockage et configuration

Les fichiers de configuration, paramètres du modèle, données de mémoire et journaux devront être séparés. Les chemins et formats seront définis avant l'implémentation.

## 4. Fonctionnement hors ligne

Le mode hors ligne devra être vérifié, pas seulement annoncé. Une procédure de test devra :
1. préparer l'installation et les dépendances ;
2. couper l'accès réseau ;
3. démarrer le système ;
4. effectuer des opérations représentatives ;
5. vérifier qu'aucune requête distante n'est nécessaire ;
6. documenter les éventuelles limites.

## 5. Contraintes et risques

| Sujet | Risque | Réponse envisagée |
|---|---|---|
| Ressources de calcul | Entraînement trop lourd | Commencer avec de petits prototypes |
| Données | Données insuffisantes ou inadaptées | Documenter les sources et les droits d'utilisation |
| Mémoire | Accumulation d'informations inutiles | Définir des règles de gestion et de suppression |
| Apprentissage | Régression après une mise à jour | Tests de référence et possibilité de retour arrière |
| Hors ligne | Dépendance réseau cachée | Tests sans réseau et inspection des communications |
| Complexité | Architecture trop ambitieuse | Construire un module à la fois |

## 6. Décisions encore ouvertes

- Langage principal ;
- bibliothèque de calcul neuronal ;
- architecture du premier modèle ;
- format de stockage ;
- protocole interne entre les modules ;
- interface initiale ;
- méthode d'évaluation.

Ces décisions seront prises à partir de prototypes et de mesures, pas de suppositions.

## 7. Critères de qualité

Un module pourra être considéré comme prêt lorsque :
- son rôle et ses entrées/sorties sont documentés ;
- il possède des tests reproductibles ;
- ses erreurs sont compréhensibles ;
- ses besoins en ressources sont mesurés ;
- ses limites sont clairement indiquées.
