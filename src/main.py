"""Pixel Quest — Sprint 1 entry point."""

import pygame
import sys

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, WHITE, BLACK
from player import Player
from platform_obj import Platform


def build_level():
    """Return a list of platforms that make up the level."""
    platforms = [
        # Ground
        Platform(0, SCREEN_HEIGHT - 40, SCREEN_WIDTH, 40),
        # Floating platforms
        Platform(150, 450, 200, 20),
        Platform(450, 350, 200, 20),
        Platform(250, 250, 180, 20),
        Platform(550, 150, 160, 20),
    ]
    return platforms


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pixel Quest")
    clock = pygame.time.Clock()

    player = Player(100, SCREEN_HEIGHT - 40 - 50)  # on top of ground
    platforms = build_level()

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0  # seconds since last frame

        # --- Events ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        # --- Input / Update ---
        keys = pygame.key.get_pressed()
        player.handle_input(keys)
        player.update(dt, platforms)

        # --- Draw ---
        screen.fill(BLACK)
        for plat in platforms:
            plat.draw(screen)
        player.draw(screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
