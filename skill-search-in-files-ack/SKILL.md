---
name: skill-search-in-files-ack
description: "High-performance file search using python-ack. Use when asked to search for text in files, find code patterns in large directories, or perform multi-process grep with path exclusions. Optimized for programmers searching source code trees."
---

# Skill Search In Files Ack

This skill provides a powerful and fast way to search through codebases using `python-ack`. It supports multi-process searching and advanced exclusions to keep results clean and relevant.

## When to Use This Skill

- When searching for specific strings or regex patterns across many files.
- When `grep` is too slow or includes too much "noise" (like `.git` folders or build artifacts).
- When you need to exclude specific paths or patterns from the search results.

## Prerequisites

- `python-ack` must be installed (`pip install python-ack`).
- Python 3.x.

## Usage

The skill provides a helper script that you can call to perform searches.

### Search for text in a directory

```bash
python3 .agents/skills/skill-search-in-files-ack/scripts/search_ack.py "pattern" [directory]
```

### Options

- `-x`, `--exclude-path`: Exclude paths matching this pattern.
- `-s`, `--exclude-search`: Exclude search results matching this pattern.
- `-n`, `--num-processes`: Number of processes to use (default 4).

## Examples

### Search for "TODO" excluding the "node_modules" folder

```bash
python3 .agents/skills/skill-search-in-files-ack/scripts/search_ack.py "TODO" . -x "node_modules/*"
```

### Search for usage of a function while ignoring test files

```bash
python3 .agents/skills/skill-search-in-files-ack/scripts/search_ack.py "calculate_total" . -s "*_test.py"
```
