import pygame
from settings import PLATFORM_COLOR


class Platform:
    """A static rectangular platform the player can stand on."""

    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def get_rect(self):
        """Return a pygame.Rect for collision detection."""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self, surface):
        """Draw the platform as a filled rectangle."""
        pygame.draw.rect(surface, PLATFORM_COLOR, self.get_rect())
