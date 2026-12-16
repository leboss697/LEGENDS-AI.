#!/usr/bin/env python3
"""LEGENDS AI Mini V0.1 — démonstrateur local à base d'associations.

Ce prototype n'est pas un modèle neuronal comparable au cerveau humain.
Il démontre une mémoire persistante, des associations pondérées et un
apprentissage explicite à partir des informations fournies par l'utilisateur.
Il utilise uniquement la bibliothèque standard de Python.
"""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path
from typing import Iterable

DB_PATH = Path(__file__).with_name("legends_memory.sqlite3")


def normalize(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s'-]", " ", text, flags=re.UNICODE)
    return re.sub(r"\s+", " ", text).strip()


def words(text: str) -> set[str]:
    return {word for word in normalize(text).split() if len(word) > 1}


class LegendsBrain:
    """Petit moteur associatif avec stockage SQLite."""

    def __init__(self, database: Path = DB_PATH):
        self.database = database
        self.db = sqlite3.connect(database)
        self.db.execute("PRAGMA foreign_keys = ON")
        self._create_tables()

    def _create_tables(self) -> None:
        with self.db:
            self.db.executescript(
                """
                CREATE TABLE IF NOT EXISTS facts (
                    id INTEGER PRIMARY KEY,
                    subject TEXT NOT NULL,
                    predicate TEXT NOT NULL,
                    object TEXT NOT NULL,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(subject, predicate, object)
                );
                CREATE TABLE IF NOT EXISTS associations (
                    id INTEGER PRIMARY KEY,
                    source TEXT NOT NULL,
                    target TEXT NOT NULL,
                    weight REAL NOT NULL DEFAULT 1.0,
                    UNIQUE(source, target)
                );
                CREATE TABLE IF NOT EXISTS answers (
                    id INTEGER PRIMARY KEY,
                    question TEXT NOT NULL UNIQUE,
                    answer TEXT NOT NULL
                );
                """
            )

    def remember(self, subject: str, predicate: str, obj: str) -> None:
        subject, predicate, obj = (part.strip() for part in (subject, predicate, obj))
        if not all((subject, predicate, obj)):
            raise ValueError("Les trois éléments doivent être renseignés.")
        with self.db:
            self.db.execute(
                "INSERT OR IGNORE INTO facts(subject, predicate, object) VALUES (?, ?, ?)",
                (subject, predicate, obj),
            )
        # Les mots d'une même information deviennent reliés.
        terms = sorted(words(f"{subject} {predicate} {obj}"))
        for left, right in zip(terms, terms[1:]):
            self.associate(left, right)

    def associate(self, source: str, target: str) -> float:
        source, target = normalize(source), normalize(target)
        if not source or not target:
            raise ValueError("Les deux éléments de l'association sont nécessaires.")
        with self.db:
            row = self.db.execute(
                "SELECT weight FROM associations WHERE source=? AND target=?",
                (source, target),
            ).fetchone()
            if row:
                weight = min(float(row[0]) + 0.25, 10.0)
                self.db.execute(
                    "UPDATE associations SET weight=? WHERE source=? AND target=?",
                    (weight, source, target),
                )
            else:
                weight = 1.0
                self.db.execute(
                    "INSERT INTO associations(source, target, weight) VALUES (?, ?, ?)",
                    (source, target, weight),
                )
        return weight

    def teach_answer(self, question: str, answer: str) -> None:
        question, answer = question.strip(), answer.strip()
        if not question or not answer:
            raise ValueError("La question et la réponse sont nécessaires.")
        with self.db:
            self.db.execute(
                """INSERT INTO answers(question, answer) VALUES (?, ?)
                   ON CONFLICT(question) DO UPDATE SET answer=excluded.answer""",
                (normalize(question), answer),
            )

    def recall(self, query: str) -> list[str]:
        query_words = words(query)
        if not query_words:
            return []
        rows = self.db.execute(
            "SELECT subject, predicate, object FROM facts"
        ).fetchall()
        scored: list[tuple[int, str]] = []
        for subject, predicate, obj in rows:
            fact_words = words(f"{subject} {predicate} {obj}")
            score = len(query_words & fact_words)
            if score:
                scored.append((score, f"{subject} {predicate} {obj}"))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [fact for _, fact in scored[:3]]

    def respond(self, message: str) -> str:
        question = normalize(message)
        exact = self.db.execute(
            "SELECT answer FROM answers WHERE question=?", (question,)
        ).fetchone()
        if exact:
            return exact[0]

        related = self.db.execute(
            """SELECT target, weight FROM associations
               WHERE source=? ORDER BY weight DESC LIMIT 3""",
            (question,),
        ).fetchall()
        if related:
            terms = ", ".join(f"{target} (force {weight:.2f})" for target, weight in related)
            return f"Voici les associations que j'ai apprises : {terms}."

        memories = self.recall(message)
        if memories:
            return "J'ai retrouvé dans ma mémoire : " + " ; ".join(memories) + "."

        return (
            "Je n'ai pas encore assez d'informations pour répondre. "
            "Tu peux m'apprendre une information avec /remember ou une réponse avec /teach."
        )

    def summary(self) -> tuple[int, int, int]:
        facts = self.db.execute("SELECT COUNT(*) FROM facts").fetchone()[0]
        links = self.db.execute("SELECT COUNT(*) FROM associations").fetchone()[0]
        answers = self.db.execute("SELECT COUNT(*) FROM answers").fetchone()[0]
        return facts, links, answers

    def close(self) -> None:
        self.db.close()


HELP = """
Commandes disponibles :
  /remember sujet | relation | information
      Exemple : /remember Paris | est la capitale de | la France
  /associate élément A | élément B
      Exemple : /associate Paris | France
  /teach question | réponse
      Exemple : /teach Quelle est la capitale de la France ? | Paris.
  /memory       Affiche le nombre d'éléments mémorisés
  /help         Affiche cette aide
  /quit         Ferme LEGENDS AI
"""


def split_command(raw: str, count: int) -> list[str]:
    parts = [part.strip() for part in raw.split("|", count - 1)]
    if len(parts) != count or not all(parts):
        raise ValueError("Format incorrect. Sépare les éléments avec |.")
    return parts


def run() -> None:
    brain = LegendsBrain()
    print("\n" + "=" * 54)
    print("  LEGENDS AI MINI V0.1 — DÉMONSTRATEUR")
    print("  Mémoire associative locale • aucune API • aucun modèle pré-entraîné")
    print("=" * 54)
    print("Cette version est une expérience limitée, pas une IA générale.")
    print("Écris /help pour voir les commandes. /quit pour quitter.\n")
    try:
        while True:
            try:
                message = input("Toi > ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nLEGENDS AI > Session terminée.")
                break
            if not message:
                continue
            command = message.lower()
            try:
                if command in ("/quit", "/exit"):
                    print("LEGENDS AI > À bientôt.")
                    break
                if command == "/help":
                    print(HELP)
                elif command == "/memory":
                    facts, links, answers = brain.summary()
                    print(f"LEGENDS AI > Mémoire : {facts} faits, {links} associations, {answers} réponses apprises.")
                elif command.startswith("/remember "):
                    subject, predicate, obj = split_command(message[10:], 3)
                    brain.remember(subject, predicate, obj)
                    print("LEGENDS AI > Information enregistrée et reliée à ma mémoire.")
                elif command.startswith("/associate "):
                    source, target = split_command(message[11:], 2)
                    weight = brain.associate(source, target)
                    print(f"LEGENDS AI > Association enregistrée. Force actuelle : {weight:.2f}.")
                elif command.startswith("/teach "):
                    question, answer = split_command(message[7:], 2)
                    brain.teach_answer(question, answer)
                    print("LEGENDS AI > Réponse apprise et enregistrée.")
                else:
                    print("LEGENDS AI >", brain.respond(message))
            except ValueError as error:
                print("LEGENDS AI >", error)
    finally:
        brain.close()


if __name__ == "__main__":
    run()
