"""
3D Collector - a small 3D mini-game built with Python and the Panda3D engine.

Move the player around the scene and collect the targets. The score updates
as you pick them up, and you win when you've collected them all.

Demonstrates the core building blocks of a 3D game:
  - a GAME LOOP running as a Panda3D task, using delta time for smooth,
    frame-rate-independent movement
  - INPUT HANDLING with a key-state map (arrow keys + WASD)
  - simple 3D GAME MECHANICS: player movement, a follow camera, and
    distance-based collection (a lightweight collision check)
  - a HUD with live score using OnscreenText

Only Panda3D's built-in sample models are used, so the game needs no extra
asset files.
"""

import sys
from direct.showbase.ShowBase import ShowBase
from direct.task import Task
from direct.gui.OnscreenText import OnscreenText
from panda3d.core import TextNode, Vec3


class ThreeDCollector(ShowBase):

    def __init__(self):
        super().__init__()

        # --- World / ground (built-in sample environment) ---
        self.environment = self.loader.loadModel("models/environment")
        self.environment.reparentTo(self.render)
        self.environment.setScale(0.25)
        self.environment.setPos(-8, 42, 0)

        # --- Player ---
        self.player = self.loader.loadModel("smiley")
        self.player.setScale(0.5)
        self.player.setPos(0, 0, 1)
        self.player.reparentTo(self.render)
        self.player_speed = 15.0  # units per second

        # --- Collectible targets ---
        self.collectibles = []
        target_positions = [(6, 6), (-7, 4), (5, -8), (-6, -6), (0, 10)]
        for (x, y) in target_positions:
            target = self.loader.loadModel("frowney")
            target.setScale(0.5)
            target.setPos(x, y, 1)
            target.reparentTo(self.render)
            self.collectibles.append(target)

        self.score = 0
        self.total = len(self.collectibles)

        # --- HUD ---
        self.hud = OnscreenText(
            text=self.hud_text(),
            pos=(-1.3, 0.9), scale=0.06,
            fg=(1, 1, 1, 1), align=TextNode.ALeft,
            mayChange=True,
        )

        # Turn off Panda3D's default mouse camera control so we can drive the camera.
        self.disableMouse()

        # --- Input handling: track which keys are currently held down ---
        self.key_map = {"left": False, "right": False, "up": False, "down": False}
        self.bind_key("arrow_left", "left")
        self.bind_key("arrow_right", "right")
        self.bind_key("arrow_up", "up")
        self.bind_key("arrow_down", "down")
        self.bind_key("a", "left")
        self.bind_key("d", "right")
        self.bind_key("w", "up")
        self.bind_key("s", "down")
        self.accept("escape", sys.exit)

        # --- Main game loop ---
        self.taskMgr.add(self.update, "update")

    def bind_key(self, key, action):
        """Registers key-down and key-up events for a movement action."""
        self.accept(key, self.set_key, [action, True])
        self.accept(key + "-up", self.set_key, [action, False])

    def set_key(self, action, value):
        self.key_map[action] = value

    def hud_text(self):
        return ("Collected: %d / %d\n"
                "Move: Arrows / WASD    Quit: Esc") % (self.score, self.total)

    def update(self, task):
        """Runs once per frame - this is the game loop."""
        dt = globalClock.getDt()  # seconds since last frame

        # INPUT -> build a movement vector from the keys held down
        move = Vec3(0, 0, 0)
        if self.key_map["left"]:
            move.x -= 1
        if self.key_map["right"]:
            move.x += 1
        if self.key_map["up"]:
            move.y += 1
        if self.key_map["down"]:
            move.y -= 1

        # Normalize so diagonal movement isn't faster, then apply with delta time
        if move.lengthSquared() > 0:
            move.normalize()
            self.player.setPos(self.player.getPos() + move * self.player_speed * dt)

        # Camera follows the player from behind and above
        p = self.player.getPos()
        self.camera.setPos(p.x, p.y - 25, 18)
        self.camera.lookAt(p)

        # Spin the targets a little so the scene feels alive
        for target in self.collectibles:
            target.setH(target.getH() + 90 * dt)

        # MECHANIC: collect a target when the player gets close enough
        for target in list(self.collectibles):
            if (target.getPos() - self.player.getPos()).length() < 1.5:
                target.removeNode()
                self.collectibles.remove(target)
                self.score += 1
                self.hud.setText(self.hud_text())
                if self.score == self.total:
                    self.hud.setText("You collected them all! Well done.\nQuit: Esc")

        return Task.cont


game = ThreeDCollector()
game.run()
