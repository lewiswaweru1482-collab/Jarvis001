# Jarvis001 Project Structure

Version: 1.0

Status: Architecture Design

---

# 1. Purpose

This document defines the physical organization of the Jarvis001 codebase.

Every directory and file in the project has a specific responsibility. The structure is designed to maximize readability, maintainability, and scalability while minimizing coupling between modules.

No source file should exist without a clear purpose. New files and directories should be added only when they fit naturally within this structure.

---

# 2. Root Directory

```text
Jarvis001/
```

The project root contains all source code, documentation, assets, configuration, data, tests, logs, and development resources.

---

# 3. Root-Level Structure

```text
Jarvis001/
│
├── src/
├── assets/
├── data/
├── database/
├── docs/
├── tests/
├── plugins/
├── scripts/
├── logs/
├── temp/
├── backups/
├── .github/
├── .vscode/
│
├── main.py
├── requirements.txt
├── pyproject.toml
├── README.md
├── LICENSE
└── .gitignore
```

---

# 4. Source Code Directory

```text
src/
```

This directory contains every Python module that forms the application.

No project logic should exist outside `src/`, except for `main.py`, which serves as the application entry point.

---

# 5. Source Layout

```text
src/
│
├── ui/
├── brain/
├── automation/
├── speech/
├── ai/
├── memory/
├── database/
├── security/
├── system/
├── config/
├── plugins/
├── utils/
├── core/
└── vision/
```

Each directory represents one subsystem.

---

# 6. Directory Specifications

## 6.1 ui/

Purpose:

Contains all graphical user interface components.

Typical files:

```text
ui/
│
├── __init__.py
├── main_window.py
├── settings_window.py
├── splash_screen.py
├── widgets.py
├── dialogs.py
├── theme.py
└── status_bar.py
```

Responsibilities:

- Create windows
- Display information
- Collect user input
- Show notifications
- Manage themes

Must NOT:

- Execute automation
- Perform AI reasoning
- Access databases directly

---

## 6.2 brain/

Purpose:

Acts as the decision-making center of Jarvis001.

Example structure:

```text
brain/
│
├── __init__.py
├── router.py
├── planner.py
├── intent.py
├── context.py
├── conversation.py
├── response.py
├── session.py
└── dispatcher.py
```

Responsibilities:

- Receive every request
- Detect intent
- Maintain context
- Plan execution
- Select subsystems
- Combine results

The Brain is the central coordinator of the application.

---

## 6.3 automation/

Purpose:

Contains modules that interact with the Windows operating system.

Example files:

```text
automation/
│
├── __init__.py
├── apps.py
├── browser.py
├── windows.py
├── keyboard.py
├── mouse.py
├── files.py
├── clipboard.py
├── system.py
└── scheduler.py
```

Responsibilities:

- Launch applications
- Manipulate files
- Control windows
- Simulate input
- Execute system operations

---

## 6.4 speech/

Purpose:

Provides speech capabilities.

Files:

```text
speech/
│
├── __init__.py
├── speech_to_text.py
├── text_to_speech.py
├── microphone.py
├── wake_word.py
├── audio.py
└── noise_filter.py
```

Responsibilities:

- Capture audio
- Convert speech to text
- Generate spoken responses
- Manage microphones
- Process audio streams

---

## 6.5 ai/

Purpose:

Contains AI-specific functionality.

Files:

```text
ai/
│
├── __init__.py
├── ai_engine.py
├── prompt_manager.py
├── model_manager.py
├── providers.py
├── embeddings.py
├── rag.py
└── tokenizer.py
```

Responsibilities:

- AI model selection
- Prompt preparation
- Response generation
- Embedding management
- Retrieval-augmented generation

---

## 6.6 memory/

Purpose:

Stores conversational and long-term information.

Files:

```text
memory/
│
├── __init__.py
├── short_term.py
├── long_term.py
├── conversation_memory.py
├── preferences.py
└── knowledge.py
```

Responsibilities:

- Temporary memory
- Persistent memory
- User preferences
- Knowledge storage

---

## 6.7 database/

Purpose:

Database abstraction layer.

Files:

```text
database/
│
├── __init__.py
├── database.py
├── models.py
├── migrations.py
├── repository.py
└── backup.py
```

Responsibilities:

- SQLite connection
- CRUD operations
- Schema management
- Database backup

---

## 6.8 security/

Purpose:

Protects application resources.

Example files:

```text
security/
│
├── __init__.py
├── authentication.py
├── encryption.py
├── permissions.py
├── validation.py
└── secrets.py
```

Responsibilities:

- Encryption
- Validation
- Credential management
- Access control

---

## 6.9 system/

Purpose:

Provides information about the host computer.

Files:

```text
system/
│
├── __init__.py
├── cpu.py
├── memory.py
├── storage.py
├── battery.py
├── network.py
├── processes.py
└── monitor.py
```

Responsibilities:

- Monitor system resources
- Report hardware information
- Observe running processes
- Provide system health data

---

## 6.10 config/

Purpose:

Application configuration.

Files:

```text
config/
│
├── __init__.py
├── settings.py
├── defaults.py
├── paths.py
└── environment.py
```

Responsibilities:

- Configuration loading
- Default values
- File paths
- Environment-specific settings

---

## 6.11 plugins/

Purpose:

Provides an extension mechanism.

Example files:

```text
plugins/
│
├── __init__.py
├── calculator.py
├── notes.py
├── timer.py
└── plugin_manager.py
```

Responsibilities:

- Discover plugins
- Load plugins
- Validate plugins
- Execute plugins

---

## 6.12 utils/

Purpose:

Shared helper utilities.

Example files:

```text
utils/
│
├── __init__.py
├── logger.py
├── constants.py
├── helpers.py
├── validators.py
├── decorators.py
└── exceptions.py
```

Responsibilities:

- Logging
- Shared utilities
- Validation
- Common exceptions
- Reusable helpers

---

## 6.13 core/

Purpose:

Application lifecycle management.

Files:

```text
core/
│
├── __init__.py
├── startup.py
├── shutdown.py
├── initializer.py
└── lifecycle.py
```

Responsibilities:

- Startup sequence
- Shutdown sequence
- Dependency initialization
- Health checks

---

## 6.14 vision/

Purpose:

Computer vision subsystem.

Files:

```text
vision/
│
├── __init__.py
├── camera.py
├── ocr.py
├── screenshots.py
├── face_detection.py
└── object_detection.py
```

Responsibilities:

- Camera access
- OCR
- Screen capture
- Visual recognition

---

# 7. Root-Level Resources

Outside `src/`, the remaining directories support the project lifecycle:

- `assets/` – icons, sounds, images, themes.
- `data/` – AI models, embeddings, cache, exported data.
- `docs/` – architecture and technical documentation.
- `tests/` – unit, integration, performance, and security tests.
- `scripts/` – developer automation scripts.
- `logs/` – runtime log files.
- `temp/` – temporary working files.
- `backups/` – database and configuration backups.
- `.github/` – GitHub workflows and automation.
- `.vscode/` – workspace settings.

---

# 8. Structural Rules

The following rules apply throughout the project:

1. Every package must include `__init__.py`.
2. Each module should have one primary responsibility.
3. Circular dependencies are prohibited.
4. Business logic must not be implemented in the UI.
5. Automation must execute only through the Brain's coordination.
6. Shared functionality belongs in `utils/`.
7. New subsystems require corresponding documentation updates.

---

# 9. Summary

The Jarvis001 project structure organizes the application into well-defined, loosely coupled subsystems. This layout supports long-term maintainability, enables incremental feature growth, and provides a consistent foundation for development without requiring frequent structural changes.