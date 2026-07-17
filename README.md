# 3D Collector 🎯

A small 3D mini-game built with **Python** and the **[Panda3D](https://www.panda3d.org/)** engine.
Move the player around the scene and collect all the targets — your score updates
as you go, and you win once you've collected them all.

I built this as a learning project to get hands-on with Python and Panda3D and to
demonstrate the fundamentals of 3D game development.

## Controls

| Action   | Keys                    |
|----------|-------------------------|
| Move     | Arrow keys or `W A S D` |
| Quit     | `Esc`                   |

## What this project demonstrates

- **Game loop** — a Panda3D task running each frame, using delta time for smooth,
  frame-rate-independent movement.
- **Input handling** — a key-state map that supports arrow keys and WASD.
- **3D game mechanics** — player movement, a follow camera, and distance-based
  collection (a lightweight collision check).
- **HUD** — live score with `OnscreenText`.

> Uses only Panda3D's built-in sample models, so it runs without any extra asset files.

## Tech stack

- Python
- Panda3D

## Run it locally

Requires Python (3.8–3.11 recommended).

```bash
pip install panda3d
python mini_game.py
```

## Possible next steps

- Add obstacles and simple physics.
- Replace the sample models with custom 3D assets.
- Add a timer and a win/lose screen.

---

Made by **Nicolás Alvarez** — [GitHub](https://github.com/NicoAlvarez13) · [LinkedIn](https://www.linkedin.com/in/nicol%C3%A1s-alvarez-740001324/)
