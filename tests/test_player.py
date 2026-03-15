"""Tests for src/player.py — player movement, gravity, collision, bounds."""

import pygame
import pytest
from unittest.mock import MagicMock

from player import Player
from platform_obj import Platform
from settings import (
    PLAYER_SPEED,
    PLAYER_WIDTH,
    PLAYER_HEIGHT,
    GRAVITY,
    JUMP_VELOCITY,
    SCREEN_WIDTH,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def make_keys(**pressed):
    """Return a fake key-state mapping.

    Usage: make_keys(K_RIGHT=True) -> keys where keys[pygame.K_RIGHT] is True.
    All other keys return False.
    """
    key_map = {}
    for name, val in pressed.items():
        key_map[getattr(pygame, name)] = val

    class _Keys:
        def __getitem__(self, key):
            return key_map.get(key, False)

    return _Keys()


# ---------------------------------------------------------------------------
# Initial state
# ---------------------------------------------------------------------------

class TestPlayerInit:
    def test_initial_position(self):
        p = Player(100, 200)
        assert p.x == 100
        assert p.y == 200

    def test_initial_velocity_zero(self):
        p = Player(0, 0)
        assert p.vx == 0.0
        assert p.vy == 0.0

    def test_initial_dimensions(self):
        p = Player(0, 0)
        assert p.width == PLAYER_WIDTH
        assert p.height == PLAYER_HEIGHT

    def test_initial_not_on_ground(self):
        p = Player(0, 0)
        assert p.on_ground is False


# ---------------------------------------------------------------------------
# Horizontal movement via handle_input
# ---------------------------------------------------------------------------

class TestPlayerMovement:
    def test_move_right(self):
        p = Player(100, 100)
        keys = make_keys(K_RIGHT=True)
        p.handle_input(keys)
        assert p.vx == PLAYER_SPEED

    def test_move_left(self):
        p = Player(100, 100)
        keys = make_keys(K_LEFT=True)
        p.handle_input(keys)
        assert p.vx == -PLAYER_SPEED

    def test_no_keys_zero_velocity(self):
        p = Player(100, 100)
        p.vx = 999  # leftover from a previous frame
        keys = make_keys()
        p.handle_input(keys)
        assert p.vx == 0.0

    def test_move_right_updates_position(self):
        p = Player(100, 300)
        p.on_ground = True
        keys = make_keys(K_RIGHT=True)
        p.handle_input(keys)
        # A wide platform under the player so it stays on the ground.
        ground = Platform(0, 350, SCREEN_WIDTH, 20)
        old_x = p.x
        p.update(1 / 60, [ground])
        assert p.x > old_x

    def test_move_left_updates_position(self):
        p = Player(400, 300)
        p.on_ground = True
        keys = make_keys(K_LEFT=True)
        p.handle_input(keys)
        ground = Platform(0, 350, SCREEN_WIDTH, 20)
        old_x = p.x
        p.update(1 / 60, [ground])
        assert p.x < old_x


# ---------------------------------------------------------------------------
# Gravity
# ---------------------------------------------------------------------------

class TestGravity:
    def test_gravity_increases_vy(self):
        p = Player(100, 100)
        dt = 1 / 60
        p.update(dt, [])
        assert p.vy > 0  # vy should have increased (downward)

    def test_gravity_moves_player_down(self):
        p = Player(100, 100)
        old_y = p.y
        p.update(1 / 60, [])
        assert p.y > old_y

    def test_gravity_accumulates(self):
        p = Player(100, 100)
        dt = 1 / 60
        p.update(dt, [])
        vy_after_one = p.vy
        p.update(dt, [])
        assert p.vy > vy_after_one


# ---------------------------------------------------------------------------
# Jumping
# ---------------------------------------------------------------------------

class TestJump:
    def test_jump_when_on_ground(self):
        p = Player(100, 300)
        p.on_ground = True
        keys = make_keys(K_SPACE=True)
        p.handle_input(keys)
        assert p.vy == JUMP_VELOCITY
        assert p.on_ground is False

    def test_no_jump_when_in_air(self):
        p = Player(100, 100)
        p.on_ground = False
        p.vy = 50.0  # already falling
        keys = make_keys(K_SPACE=True)
        p.handle_input(keys)
        # vy should remain unchanged — no jump allowed
        assert p.vy == 50.0

    def test_jump_moves_player_up(self):
        p = Player(100, 300)
        p.on_ground = True
        keys = make_keys(K_SPACE=True)
        p.handle_input(keys)
        old_y = p.y
        # Even though gravity acts during the frame, the large negative vy
        # should win for at least one frame.
        p.update(1 / 60, [])
        assert p.y < old_y


# ---------------------------------------------------------------------------
# Collision with platforms
# ---------------------------------------------------------------------------

class TestCollision:
    def test_player_lands_on_platform(self):
        # Place player just above a platform, give it downward velocity.
        plat = Platform(80, 400, 200, 20)
        p = Player(100, 390)
        p.vy = 200  # falling
        p.update(1 / 60, [plat])  # small dt so player overlaps but doesn't overshoot
        # After collision the player should be placed on top of the platform.
        assert p.y == pytest.approx(plat.y - p.height)
        assert p.on_ground is True
        assert p.vy == 0.0

    def test_player_hits_platform_from_below(self):
        plat = Platform(80, 100, 200, 20)
        p = Player(100, 125)
        p.vy = -600  # jumping up into platform
        p.update(0.1, [plat])
        # Player should be pushed below the platform.
        assert p.y == pytest.approx(plat.y + plat.height)
        assert p.vy == 0.0

    def test_horizontal_collision_moving_right(self):
        # Wall is tall enough to overlap vertically with the player.
        wall = Platform(300, 100, 20, 200)
        # Place player close to the wall so a small dt causes overlap.
        p = Player(295 - PLAYER_WIDTH, 150)
        p.vx = PLAYER_SPEED
        p.update(1 / 60, [wall])
        assert p.x == pytest.approx(wall.x - p.width)

    def test_horizontal_collision_moving_left(self):
        wall = Platform(100, 100, 20, 200)
        # Place player just to the right of the wall.
        p = Player(125, 150)
        p.vx = -PLAYER_SPEED
        p.update(1 / 60, [wall])
        assert p.x == pytest.approx(wall.x + wall.width)


# ---------------------------------------------------------------------------
# Screen bounds
# ---------------------------------------------------------------------------

class TestScreenBounds:
    def test_player_cannot_go_left_of_screen(self):
        p = Player(5, 300)
        p.vx = -PLAYER_SPEED
        p.update(1.0, [])  # large dt to push past boundary
        assert p.x >= 0

    def test_player_cannot_go_right_of_screen(self):
        p = Player(SCREEN_WIDTH - 10, 300)
        p.vx = PLAYER_SPEED
        p.update(1.0, [])
        assert p.x + p.width <= SCREEN_WIDTH

    def test_clamp_exact_left(self):
        p = Player(-50, 300)
        p.update(0, [])
        assert p.x == 0

    def test_clamp_exact_right(self):
        p = Player(SCREEN_WIDTH + 50, 300)
        p.update(0, [])
        assert p.x == SCREEN_WIDTH - p.width


# ---------------------------------------------------------------------------
# get_rect
# ---------------------------------------------------------------------------

class TestPlayerRect:
    def test_get_rect_values(self):
        p = Player(10, 20)
        r = p.get_rect()
        assert r.x == 10
        assert r.y == 20
        assert r.width == PLAYER_WIDTH
        assert r.height == PLAYER_HEIGHT
