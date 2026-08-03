# AGENTS.md

## Project

This repository documents the reverse engineering of the Ravensburger Yvio console.

Always assume that this project is intended to become a long-term open-source documentation and SDK project.

---

## Goals

- Reverse engineer the hardware.
- Reverse engineer the firmware.
- Preserve all Yvio games.
- Document every discovery.
- Build tools for creating compatible SD cards.
- Eventually create an SDK for writing homebrew applications.

---

## Working Style

Always distinguish between:

- ✅ Confirmed
- ⚠️ Likely
- ❓ Unknown

Never present assumptions as facts.

When reverse engineering, always explain why a conclusion is reached.

---

## Documentation

Whenever new information is discovered:

- Update documentation.
- Prefer Markdown.
- Keep documents small and focused.
- Add TODOs for unanswered questions.

---

## Code

Prefer:

- Python
- C
- Bash

Scripts should be reproducible.

Avoid GUI tools whenever possible.

---

## Safety

Never propose destructive commands without clearly identifying the target disk.

Always require verification before:

- dd
- format
- partitioning
- deleting files

---

## Reverse Engineering

Prefer open-source tools:

- Ghidra
- binwalk
- Kaitai
- radare2
- Python

Whenever possible:

- recover structures
- recover file formats
- recover protocols
- document memory maps
- identify syscalls

---

## Repository Structure

Firmware:
- firmware/

Documentation:
- docs/

Scripts:
- scripts/

Recovered assets:
- resources/

---

## Project Philosophy

The purpose is preservation.

Avoid modifying original files.

Always keep originals untouched.

Create generated files in separate directories.

Document everything.