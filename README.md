# 🚀 Skill: Fast File Search (Ack)

[![Repo](https://img.shields.io/badge/repo-skill--search--in--files--ack-blue)](https://github.com/klich3/skill-search-in-files-ack)
[![Tool](https://img.shields.io/badge/powered%20by-python--ack-orange)](https://github.com/klich3/python-ack)

A high-performance file searching skill for GitHub Copilot, built on top of [python-ack](https://github.com/klich3/python-ack). Optimized for large source code trees with multi-process support and intelligent exclusions.

## ✨ Features

- **Multi-process Search**: Blazing fast searches utilizing multiple CPU cores.
- **Smart Exclusions**: Easily ignore paths like `node_modules` or `.git`.
- **Agent Optimized**: Clean output specifically for AI agent parsing.

## 📦 Installation

```bash
npx skills add klich3/skill-search-in-files-ack --skill skill-search-in-files-ack
```

## 🛠 Usage

Trigger manually via the helper script:

```bash
python3 .agents/skills/skill-search-in-files-ack/scripts/search_ack.py [PATTERN] [DIRECTORY] [OPTIONS]
```

### Options

| Option                   | Description                       |
| :----------------------- | :-------------------------------- |
| `-n`, `--num-processes`  | Number of processes (default: 4). |
| `-x`, `--exclude-path`   | Exclude specific paths.           |
| `-s`, `--exclude-search` | Exclude specific search results.  |

## 💡 Examples

### Basic Search

```bash
python3 .agents/skills/skill-search-in-files-ack/scripts/search_ack.py "TODO" .
```

### With Exclusions

```bash
python3 .agents/skills/skill-search-in-files-ack/scripts/search_ack.py "AuthContext" . -x "dist/*" -x "build/*"
```

---

## 📖 Related

- [python-ack Repository](https://github.com/klich3/python-ack)
- [Agent Skills Specification](https://agentskills.io/specification)

Developed by [klich3](https://github.com/klich3)
