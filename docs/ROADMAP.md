# Feuille de route de LEGENDS AI

> Cette feuille de route décrit les étapes envisagées. Les cases ne seront cochées qu'une fois le travail réalisé et vérifiable.

## Phase 0 — Cadrage du projet

- [ ] Définir les fonctions prioritaires du premier prototype.
- [ ] Définir ce que le projet ne cherchera pas à faire au départ.
- [ ] Mesurer les caractéristiques réelles de la machine cible.
- [ ] Définir les contraintes de stockage et de fonctionnement hors ligne.
- [ ] Choisir une première pile technique et expliquer ce choix.

**Livrable :** cahier des charges court et vérifiable.

## Phase 1 — Architecture logicielle

- [ ] Définir les responsabilités de chaque module.
- [ ] Définir les formats d'échange entre modules.
- [ ] Définir l'organisation des fichiers et des configurations.
- [ ] Définir la stratégie de journalisation et de gestion des erreurs.

**Livrable :** architecture technique validée.

## Phase 2 — Premier moteur minimal

- [ ] Créer le squelette du programme.
- [ ] Mettre en place une boucle d'entrée et de sortie simple.
- [ ] Séparer le moteur de l'interface.
- [ ] Ajouter des tests de base.
- [ ] Documenter comment lancer le prototype.

**Livrable :** premier programme local testable. Il ne sera pas encore présenté comme une IA complète.

## Phase 3 — Expérimentation neuronale

- [ ] Étudier des architectures adaptées à une petite expérience.
- [ ] Choisir des données autorisées et documentées.
- [ ] Créer un protocole d'entraînement reproductible.
- [ ] Mesurer le temps, la mémoire et les résultats.
- [ ] Publier les limites observées.

**Livrable :** expérience documentée avec résultats mesurés.

## Phase 4 — Mémoire locale

- [ ] Définir les catégories de mémoire.
- [ ] Choisir un format de stockage local.
- [ ] Implémenter l'ajout et la lecture.
- [ ] Implémenter la recherche et la mise à jour.
- [ ] Implémenter la suppression et la sauvegarde.
- [ ] Tester la persistance après redémarrage.

**Livrable :** module mémoire local avec tests.

## Phase 5 — Interface

- [ ] Définir une interface minimale.
- [ ] Connecter l'interface au moteur.
- [ ] Afficher les erreurs clairement.
- [ ] Permettre de consulter et gérer la mémoire.

**Livrable :** démonstration d'interaction locale.

## Phase 6 — Apprentissage contrôlé

- [ ] Définir ce que signifie « apprendre » dans le cadre du projet.
- [ ] Séparer les changements de mémoire des changements de paramètres du modèle.
- [ ] Définir un jeu de tests de référence.
- [ ] Comparer les résultats avant et après une expérience.
- [ ] Prévoir un retour à une version précédente.

**Livrable :** expérience d'apprentissage évaluée.

## Phase 7 — Validation hors ligne

- [ ] Installer les dépendances nécessaires.
- [ ] Vérifier le démarrage sans connexion.
- [ ] Vérifier les fonctions principales sans réseau.
- [ ] Contrôler les communications réseau éventuelles.
- [ ] Documenter les limites et la procédure de test.

**Livrable :** rapport de validation hors ligne.

## Règles de progression

- Une fonctionnalité annoncée comme terminée doit être testable.
- Les performances doivent être mesurées sur le matériel indiqué.
- Les données d'entraînement doivent être documentées.
- Les limites doivent être publiées, même lorsqu'un test échoue.
- La feuille de route peut changer si les expériences le justifient.
