# Advanced CLI Task Manager

**Advanced CLI Task Manager** est un outil en ligne de commande développé en Python pour gérer des tâches. Il permet l’ajout, l’affichage et la suppression de tâches, avec des options de configuration et de persistance.

Le projet inclut :

- des sous-commandes CLI avec `argparse`
- une persistance au format JSON
- une configuration par variable d’environnement
- un système de journalisation
- des tests unitaires

---

## Prérequis

### Exécution locale

- Python 3.10 ou supérieur
- pip
- (optionnel) environnement virtuel Python

### Exécution Docker

- Docker 20.x ou supérieur
- Docker Compose v2

---

## Installation

```bash
python -m venv .venv
source .venv/bin/activate      # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

---

## Configuration

Le chemin du fichier JSON contenant les tâches est configurable avec la variable d’environnement :

```bash
export TASKS_FILE_PATH=tasks.json
```

Si la variable n’est pas définie, le projet utilise `tasks.json` par défaut.

Cette configuration simplifie l’exécution locale et l’intégration en CI/CD.

---

## Utilisation du CLI

Le CLI s’exécute avec le module `task_manager.cli`.

Ajouter une tâche :

```bash
python -m task_manager.cli add "Buy milk" --priority high
```

Lister les tâches :

```bash
python -m task_manager.cli list
```

Supprimer une tâche :

```bash
python -m task_manager.cli delete 1
```

---

## Utilisation avec Docker

Construire l’image :

```bash
make docker-build
```

Lister les tâches :

```bash
make docker-list
```

Ajouter une tâche :

```bash
make docker-add TASK="Buy milk" PRIORITY=high
```

Supprimer une tâche :

```bash
make docker-delete ID=1
```

Les données sont persistées dans `tasks.json` et les logs sont adaptés à stdout Docker.

---

## Tests automatisés

Exécution locale :

```bash
make test
```

Exécution dans Docker :

```bash
make docker-test
```

---

## Nettoyage

Nettoyage local :

```bash
make clean
```

Supprime les fichiers compilés Python et les caches de test.

Nettoyage complet (local + Docker) :

```bash
make clean-all
```

Supprime les conteneurs Docker, les volumes et l’image du projet.

---

## Format des données (JSON)

Les tâches sont stockées dans le fichier `tasks.json` :

```json
[
  {
    "id": 1,
    "description": "Buy milk",
    "priority": "high"
  }
]
```

---

## Logging

Les actions sont enregistrées dans `logs/task_manager.log`.

Les événements incluent :

- ajout de tâche
- suppression de tâche
- erreurs métier (ID inexistant, fichier manquant, etc.)

En Docker ou en CI, les logs peuvent aussi être envoyés sur stdout.


---

## 🏁 Conclusion

Advanced CLI Task Manager est un projet pédagogique et technique démontrant :

- le développement d’un CLI Python structuré
- l’utilisation de Docker de manière propre et sécurisée
- l’orchestration via Makefile
- une approche reproductible et CI‑ready

C’est une base saine pour :

- apprendre les bonnes pratiques CLI
- servir de socle à un projet DevOps
- être étendu (CI/CD, packaging, Kubernetes, etc.)