# Brahmo Composition Agent

## Overview

This project simulates a simple Composition Agent.

The agent receives memory nodes and performs:

1. Scoring
2. Pruning
3. Compression
4. Context Building

to generate a final context.

---

## Project Structure

data/
    nodes.py

services/
    pipeline.py
    context_builder.py

main.py

---

## Workflow

Nodes
↓
Scoring
↓
Sorting
↓
Pruning
↓
Compression
↓
Context Building
↓
Final Context

---

## Example Output

[CONSTRAINT] No NSAIDs with Warfarin

[DECISION] Paracetamol first-line

[FACT] Patient Rajan takes Warfarin d...



---

## Technologies

- Python 3
- Lists
- Dictionaries
- Sorting
- Functions