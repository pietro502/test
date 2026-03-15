"""Tests for src/settings.py — verify constants exist and have sane values."""

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    FPS,
    WHITE,
    BLACK,
    BLUE,
    GREEN,
    PLAYER_SPEED,
    PLAYER_WIDTH,
    PLAYER_HEIGHT,
    GRAVITY,
    JUMP_VELOCITY,
    PLATFORM_COLOR,
)


class TestDisplaySettings:
    def test_screen_width_positive(self):
        assert SCREEN_WIDTH > 0

    def test_screen_height_positive(self):
        assert SCREEN_HEIGHT > 0

    def test_fps_positive(self):
        assert FPS > 0

    def test_screen_dimensions_are_integers(self):
        assert isinstance(SCREEN_WIDTH, int)
        assert isinstance(SCREEN_HEIGHT, int)

    def test_fps_is_integer(self):
        assert isinstance(FPS, int)


class TestColorSettings:
    def test_colors_are_rgb_tuples(self):
        for color in (WHITE, BLACK, BLUE, GREEN):
            assert isinstance(color, tuple)
            assert len(color) == 3
            assert all(0 <= c <= 255 for c in color)


class TestPlayerSettings:
    def test_player_speed_positive(self):
        assert PLAYER_SPEED > 0

    def test_player_dimensions_positive(self):
        assert PLAYER_WIDTH > 0
        assert PLAYER_HEIGHT > 0

    def test_gravity_positive(self):
        assert GRAVITY > 0

    def test_jump_velocity_negative(self):
        assert JUMP_VELOCITY < 0


class TestPlatformSettings:
    def test_platform_color_is_rgb_tuple(self):
        assert isinstance(PLATFORM_COLOR, tuple)
        assert len(PLATFORM_COLOR) == 3
