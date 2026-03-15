# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

"Pixel Quest" — a 2D side-scrolling platformer built with Python and Pygame.

## Commands

- Run game: `python3 src/main.py`
- Run tests: `python3 -m pytest tests/ -v`
- Run single test: `python3 -m pytest tests/test_player.py -v`

## Architecture

```
src/
  main.py          — entry point, game loop
  settings.py      — constants (screen size, FPS, colors, physics)
  player.py        — Player class (movement, physics, rendering)
  platform_obj.py  — Platform class
  level.py         — Level loading and management
  camera.py        — Camera/viewport scrolling
  enemy.py         — Enemy classes
  collectible.py   — Collectible items
  hud.py           — Score/lives display
tests/
  test_player.py
  test_level.py
  test_settings.py
assets/            — sprites, sounds (future)
levels/            — level definition files (future)
```

## Agent Workflow

This project uses a 4-agent workflow per feature:
1. **Orchestrator** — defines feature spec, tracks roadmap
2. **Coding Agent** — implements on feature branch
3. **Testing Agent** — writes tests, runs them, reports failures back to Coding Agent
4. **Review Agent** — prepares PR review summary

## Conventions

- Game logic must be testable without initializing a Pygame display (use headless-safe patterns)
- Keep physics values in `settings.py`, not hardcoded in classes
- Player and game objects use `update(dt)` pattern for frame-independent movement
