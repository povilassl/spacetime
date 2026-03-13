import random
import pygame

class Planet:
    def __init__(self, x, y, radius, color=None):
        self.x = x
        self.y = y
        self.radius = radius

        if color is not None:
            self.color = color
        else:
            self.color = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255),
            )

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)