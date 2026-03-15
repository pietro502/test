import pygame
from settings import (
    PLAYER_SPEED,
    PLAYER_WIDTH,
    PLAYER_HEIGHT,
    GRAVITY,
    JUMP_VELOCITY,
    BLUE,
    SCREEN_WIDTH,
)


class Player:
    """A player character controlled by keyboard input."""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = 0.0
        self.vy = 0.0
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.on_ground = False

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def handle_input(self, keys):
        """Read keyboard state and set horizontal velocity / jump.

        ``keys`` must behave like the mapping returned by
        ``pygame.key.get_pressed()`` (indexable by pygame key constants).
        """
        self.vx = 0.0

        if keys[pygame.K_LEFT]:
            self.vx = -PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            self.vx = PLAYER_SPEED

        if keys[pygame.K_SPACE] and self.on_ground:
            self.vy = JUMP_VELOCITY
            self.on_ground = False

    def update(self, dt, platforms):
        """Apply physics and resolve collisions for one frame.

        Parameters
        ----------
        dt : float
            Elapsed time in seconds since the last frame.
        platforms : list[Platform]
            Platform objects to collide with.
        """
        # --- Apply gravity ---
        self.vy += GRAVITY * dt

        # --- Move horizontally, then resolve collisions ---
        self.x += self.vx * dt
        self._collide_horizontal(platforms)

        # --- Move vertically, then resolve collisions ---
        self.y += self.vy * dt
        self._collide_vertical(platforms)

        # --- Keep player inside the screen horizontally ---
        if self.x < 0:
            self.x = 0
        elif self.x + self.width > SCREEN_WIDTH:
            self.x = SCREEN_WIDTH - self.width

    def draw(self, surface):
        """Draw the player as a filled rectangle."""
        pygame.draw.rect(surface, BLUE, self.get_rect())

    def get_rect(self):
        """Return a pygame.Rect representing the player's bounding box."""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _collide_horizontal(self, platforms):
        player_rect = self.get_rect()
        for plat in platforms:
            plat_rect = plat.get_rect()
            if player_rect.colliderect(plat_rect):
                if self.vx > 0:                       # moving right
                    self.x = plat_rect.left - self.width
                elif self.vx < 0:                      # moving left
                    self.x = plat_rect.right
                player_rect = self.get_rect()          # refresh after snap

    def _collide_vertical(self, platforms):
        player_rect = self.get_rect()
        self.on_ground = False
        for plat in platforms:
            plat_rect = plat.get_rect()
            if player_rect.colliderect(plat_rect):
                if self.vy > 0:                        # falling down
                    self.y = plat_rect.top - self.height
                    self.vy = 0.0
                    self.on_ground = True
                elif self.vy < 0:                      # jumping up
                    self.y = plat_rect.bottom
                    self.vy = 0.0
                player_rect = self.get_rect()          # refresh after snap
