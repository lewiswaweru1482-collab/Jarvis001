# Jarvis001 Development Guidelines

**Version:** 1.0  
**Status:** Engineering Standard

---

# 1. Purpose

This document defines the engineering standards, development practices, coding conventions, testing requirements, documentation expectations, and version control workflow for the Jarvis001 project.

Every contributor should follow these guidelines to maintain consistency, readability, maintainability, and long-term project quality.

---

# 2. Development Philosophy

Jarvis001 is developed according to the following principles:

- Simplicity before complexity.
- Readability before cleverness.
- Modularity over monolithic design.
- Reusability over duplication.
- Security by default.
- Documentation alongside implementation.
- Testing as an integral part of development.
- Incremental improvement through small, verifiable changes.

---

# 3. Python Standards

The project targets modern Python.

Guidelines include:

- Use Python 3.12 or later.
- Follow PEP 8 style conventions.
- Use type hints for public functions.
- Prefer `pathlib` over raw path strings.
- Use `dataclasses` for structured data models unless a more specialized model is required.
- Avoid unnecessary global state.
- Use context managers for resource management.

---

# 4. Project Organization

Source code belongs under `src/`.

Supporting resources should remain in their designated directories:

- `docs/`
- `tests/`
- `assets/`
- `data/`
- `logs/