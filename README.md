<!--
  LEGENDS AI — Project overview
  Keep this document honest: planned components are not implemented features.
-->

<div align="center">

# ◈ LEGENDS AI

### Explorer la création d'une intelligence artificielle indépendante, locale et hors ligne.

**Un projet expérimental pour concevoir progressivement son propre moteur, son architecture neuronale, sa mémoire et ses mécanismes d'apprentissage.**

<br/>

![Statut](https://img.shields.io/badge/statut-en%20conception-orange?style=for-the-badge)
![Fonctionnement visé](https://img.shields.io/badge/fonctionnement-100%25%20local-2563eb?style=for-the-badge)
![Langue](https://img.shields.io/badge/documentation-fran%C3%A7ais-blue?style=for-the-badge)
![Licence](https://img.shields.io/badge/licence-non%20d%C3%A9finie-lightgrey?style=for-the-badge)

</div>

---

> [!IMPORTANT]
> **LEGENDS AI est un projet expérimental en construction.** Le dépôt présente sa vision et son architecture envisagée, ainsi qu'une première démonstration limitée : **LEGENDS AI Mini V0.1**. Cette mini-version illustre une mémoire persistante et des associations apprises explicitement. Elle ne constitue pas encore le modèle neuronal complet visé par le projet.

## 🚀 Première démonstration — LEGENDS AI Mini V0.1\n\nUne première version exécutable est disponible dans [`demo/`](demo/). C'est une **introduction expérimentale** au projet : elle permet de discuter dans un terminal, d'enregistrer des faits, de créer des associations pondérées et d'apprendre des réponses simples. Elle fonctionne localement avec Python et SQLite, sans API ni modèle pré-entraîné.\n\nCette démonstration reste volontairement limitée : elle ne reproduit pas le cerveau humain et ne possède pas encore le réseau neuronal avancé envisagé pour les futures versions. Consultez le [guide de la démonstration](demo/README.md) pour l'installation et les exemples.\n\n## ✦ Présentation

LEGENDS AI est un projet personnel de recherche et de développement dont l'ambition est d'explorer la construction d'une intelligence artificielle conçue autour de composants développés spécifiquement pour le projet.

L'idée n'est pas simplement d'installer un assistant existant ou de connecter une interface à un service distant. Le projet vise à comprendre et à construire progressivement les différentes briques qui pourraient former un système intelligent :

- un **moteur de traitement** chargé de gérer les opérations et le déroulement des tâches ;
- une **architecture neuronale** conçue et expérimentée dans le cadre du projet ;
- une **mémoire locale** pour conserver des informations utiles de manière structurée ;
- des **mécanismes d'apprentissage** permettant d'étudier l'évolution du système ;
- une **interface** permettant à l'utilisateur de communiquer avec le système ;
- une **architecture locale** pensée pour fonctionner sans connexion Internet une fois les éléments nécessaires installés.

C'est un objectif ambitieux. Il sera abordé de façon progressive, avec des prototypes limités, des expériences mesurables et une documentation claire.

## 🎯 Vision et objectifs

### 1. Construire plutôt que simplement assembler

LEGENDS AI cherche à développer ses propres composants fondamentaux. Le projet veut étudier le fonctionnement interne d'un système neuronal et expérimenter une architecture qui lui soit propre.

Cela ne signifie pas que chaque bibliothèque ou outil logiciel devra être réécrit : les outils classiques de développement peuvent servir à construire le projet. En revanche, les composants qui constituent son identité — moteur, architecture du modèle, mémoire et logique d'apprentissage — devront être conçus et documentés comme des éléments du projet.

### 2. Fonctionner localement

L'objectif est de pouvoir utiliser LEGENDS AI sur une machine locale, sans envoyer les conversations ou les données vers un service d'IA distant.

Le fonctionnement hors ligne implique notamment :
- le stockage local des paramètres, données et souvenirs ;
- l'absence d'appel obligatoire à une API distante pendant l'utilisation ;
- une gestion claire des fichiers et des sauvegardes ;
- la possibilité de démarrer et d'utiliser le système sans accès à Internet, après installation des dépendances nécessaires.

### 3. Disposer d'une mémoire contrôlable

La mémoire envisagée devra être compréhensible, organisée et maîtrisable. Il faudra distinguer les informations temporaires, les informations conservées et les données utilisées pour les expériences.

La mémoire ne devra pas être présentée comme une capacité magique : elle reposera sur des mécanismes concrets de stockage, de recherche, de mise à jour et de suppression.

### 4. Étudier l'apprentissage

Le projet veut expérimenter des mécanismes permettant au système d'améliorer certains comportements à partir de données ou de retours contrôlés.

L'apprentissage devra être testé et évalué. Une modification de mémoire, une règle ajoutée ou une mise à jour de paramètres ne sera pas automatiquement considérée comme un progrès : des tests permettront de vérifier les résultats.

## 🧩 Architecture envisagée

L'architecture ci-dessous est une **proposition de conception**, pas une description d'un logiciel déjà fonctionnel.

```mermaid
flowchart TD
    U["Utilisateur"] --> I["Interface de communication"]
    I --> C["Orchestrateur / moteur central"]
    C <--> N["Modèle neuronal expérimental"]
    C <--> M["Système de mémoire locale"]
    C <--> T["Outils et modules internes"]
    N --> E["Évaluation et tests"]
    M --> E
    T --> E
    E --> L["Journalisation et amélioration contrôlée"]
    L -.-> C
```

| Composant | Rôle envisagé | État |
|---|---|---|
| Interface | Recevoir les demandes et afficher les réponses | À concevoir |
| Moteur central | Organiser les opérations et coordonner les modules | À concevoir |
| Modèle neuronal | Traiter les entrées et produire des sorties selon l'architecture retenue | À étudier |
| Mémoire locale | Enregistrer, retrouver et gérer des informations | À concevoir |
| Apprentissage | Expérimenter des mises à jour contrôlées | À étudier |
| Évaluation | Mesurer les résultats et détecter les régressions | À concevoir |
| Stockage | Conserver les données et configurations localement | À définir |

## 🖥️ Contraintes matérielles de départ

Le projet est pensé en tenant compte d'un environnement matériel modeste :

| Ressource | Base de départ |
|---|---|
| Mémoire vive du PC | 16 Go |
| Stockage externe envisagé | 500 Go |
| Connexion du stockage | USB-C |
| Appareil mobile envisagé | Xiaomi 11T Pro |

Ces informations constituent un point de départ pour les choix techniques, pas une garantie de performances. La puissance de calcul, le processeur, le GPU éventuel, la vitesse réelle du stockage et la taille des données d'entraînement devront être mesurés avant de fixer une architecture définitive.

En particulier, entraîner un grand modèle neuronal depuis zéro peut demander beaucoup de données et de ressources de calcul. Le projet commencera donc par des expériences de petite taille, adaptées au matériel réellement disponible.

## 🔒 Confidentialité et fonctionnement hors ligne

La confidentialité fait partie des objectifs de conception.

Les principes visés sont :
- conserver les données de fonctionnement sur l'appareil ;
- éviter les transmissions réseau non nécessaires ;
- documenter les éventuelles communications réseau ;
- permettre à l'utilisateur de comprendre où sont stockées les données ;
- prévoir des mécanismes de sauvegarde et de suppression ;
- ne jamais prétendre qu'un système est hors ligne sans l'avoir vérifié par des tests.

## 🛠️ Technologies

**La pile technique n'est pas encore arrêtée.** Le choix du langage, des bibliothèques de calcul, du format de stockage et de l'interface dépendra des prototypes et des contraintes mesurées.

Aucune technologie n'est annoncée comme déjà utilisée tant que son intégration n'a pas été réalisée dans le dépôt.

## 🗺️ Feuille de route

| Étape | Travail prévu | Validation attendue |
|---|---|---|
| 01 — Cadrage | Définir les objectifs, limites et besoins | Cahier des charges |
| 02 — Architecture | Décrire les modules et leurs échanges | Schéma technique documenté |
| 03 — Prototype moteur | Construire un moteur minimal | Tests reproductibles |
| 04 — Expérimentation neuronale | Étudier une petite architecture entraînable | Résultats et mesures publiés |
| 05 — Mémoire | Concevoir le stockage et la recherche locale | Tests d'ajout, recherche et suppression |
| 06 — Interface | Créer un premier moyen d'interaction | Démonstration locale |
| 07 — Apprentissage | Tester des mécanismes contrôlés | Comparaison avant / après |
| 08 — Mode hors ligne | Vérifier le fonctionnement sans réseau | Procédure de test documentée |

Les étapes pourront évoluer selon les résultats. Une étape ne sera déclarée terminée que lorsque son résultat pourra être vérifié.

## 📚 Documentation

- [Architecture envisagée](docs/ARCHITECTURE.md)
- [Feuille de route détaillée](docs/ROADMAP.md)
- [Guide de contribution](CONTRIBUTING.md)

## 🤝 Participer au projet

Les retours, idées et propositions sont les bienvenus. Avant de proposer une fonctionnalité, il est utile de préciser :
1. le problème que cette fonctionnalité cherche à résoudre ;
2. son fonctionnement attendu ;
3. ses besoins en ressources ;
4. la manière de vérifier qu'elle fonctionne.

Consulte le [guide de contribution](CONTRIBUTING.md) avant de proposer des changements.

## 📌 État du projet

- [x] Dépôt public créé
- [x] Présentation et objectifs documentés
- [ ] Cahier des charges technique
- [ ] Architecture détaillée validée
- [ ] Premier prototype logiciel
- [ ] Premiers tests automatisés
- [ ] Première démonstration hors ligne

**Version actuelle :** documentation initiale — phase de conception.

## ⚖️ Licence et utilisation

Aucune licence open source n'a encore été choisie pour ce dépôt. En attendant une décision explicite, ne considère pas le code ou les documents comme placés sous une licence libre.

---

<div align="center">

**LEGENDS AI**  
*Comprendre. Concevoir. Expérimenter. Construire.*

Projet indépendant — documentation principalement en français.

</div>
