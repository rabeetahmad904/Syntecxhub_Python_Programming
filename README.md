# SyntecxHub CLI Application Suite

A production-ready, menu-driven command-line utility suite built with clean Python architecture. This project consolidates three core features into a unified, modular ecosystem following strict Agile development methodologies and industry-standard design patterns.

## 🚀 Features

### 1. Recursive Calculator (Project 1)
- Supports addition, subtraction, multiplication, and division.
- **State Preservation:** Features an active memory buffer allowing users to execute chained operations on previous results.
- **Defensive Error Isolation:** Catch-blocks trap division-by-zero operations and formatting inputs safely without terminating the application execution loop.

### 2. High-Score Tracked Number Guessing Game (Project 2)
- Built-in difficulty matrix mapping configurations (Easy: 1-10, Medium: 1-50, Hard: 1-100).
- Dynamic loop states providing interactive higher/lower hints.
- **Session Record Memory:** tracks and caches the historical best (lowest attempts) score across replay matches until returning to the dashboard.

### 3. Data-Persisted To-Do List Manager (Project 3)
- Fully decoupled Data Storage, Presentation, and Processing layers.
- **I/O Storage Persistence:** Task vectors are serialized and saved safely to a structured local database file (`data/tasks.json`).
- Supports extra-credit categorization tags and dynamic state toggling (Complete/Pending).

---

## 🛠️ Architectural Blueprint & Design Patterns

The architecture enforces a strict **Separation of Concerns (SoC)** and follows the **DRY (Don't Repeat Yourself)** principle:

```text
Syntecxhub_CLI_Suite/
│
├── src/
│   ├── __init__.py      # Package identifier flag
│   ├── calculator.py  # Standalone Math Processing Unit
│   ├── game.py        # Isolated Game State Controller
│   ├── todo.py        # Storage Operations & Business Logic Layer
│   └── utils.py       # Cross-cutting concerns (Shared inputs & UI helpers)
│
├── data/
│   └── tasks.json     # Local serialized persistence ledger
│
├── main.py            # Main Application Router & Entrypoint
└── .gitignore         # Dependency isolation config