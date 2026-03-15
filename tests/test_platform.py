"""Tests for src/platform_obj.py — platform creation and rect."""

import pygame

from platform_obj import Platform


class TestPlatformCreation:
    def test_position(self):
        p = Platform(50, 100, 200, 30)
        assert p.x == 50
        assert p.y == 100

    def test_dimensions(self):
        p = Platform(0, 0, 300, 40)
        assert p.width == 300
        assert p.height == 40


class TestPlatformRect:
    def test_get_rect_returns_pygame_rect(self):
        p = Platform(10, 20, 100, 50)
        r = p.get_rect()
        assert isinstance(r, pygame.Rect)

    def test_get_rect_values(self):
        p = Platform(10, 20, 100, 50)
        r = p.get_rect()
        assert r.x == 10
        assert r.y == 20
        assert r.width == 100
        assert r.height == 50

    def test_get_rect_different_values(self):
        p = Platform(0, 500, 800, 20)
        r = p.get_rect()
        assert r.topleft == (0, 500)
        assert r.size == (800, 20)
