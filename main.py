import pygame
import sys
import math

from Planet import Planet

GRAVITATIONAL_CONSTANT = 6.674 * 10**-11
POINT_MASS = 1
FORCE_VISUAL_SCALE = 2_000_000_000_000_000

def main():
    pygame.init()

    window_width = 800
    window_height = 600

    screen = pygame.display.set_mode((window_width, window_height))
    pygame.display.set_caption("Spacetime simulation")

    planet1 = Planet(window_width // 2 - 50, window_height // 2 , 20, (255, 255, 0))
    planet2 = Planet(window_width // 2 + 50, window_height // 2, 20, (255, 255, 0))

    planets = [planet1, planet2]

    running = True
    while running:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
        screen.fill((255, 255, 255))

        draw_planets(screen, planets)
        draw_grid(screen, planets, window_width, window_height)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

def draw_planets(screen, planets):
    for planet in planets:
        planet.draw(screen)

def draw_grid(screen, planets, window_width, window_height):

    spacing = 20

    for x in range(0, window_width, spacing):
        for y in range(0, window_height, spacing):
            new_x, new_y = calculate_displaced_point(x, y, planets)
            
            # print(new_x, new_y)

            pygame.draw.circle(screen, (0, 0, 0), (new_x, new_y), 1)


def calculate_displaced_point(x, y, planets):
    offset_x = 0.0
    offset_y = 0.0

    for planet in planets:
        distance = calculate_distance(x, y, planet.x, planet.y)
        if distance == 0:
            continue

        force = calculate_gravity(POINT_MASS, planet.radius, distance)
        direction_x = (planet.x - x) / distance
        direction_y = (planet.y - y) / distance

        offset_x += direction_x * force * FORCE_VISUAL_SCALE
        offset_y += direction_y * force * FORCE_VISUAL_SCALE

    return int(x + offset_x), int(y + offset_y)


def calculate_gravity(m1, m2, r):
    if r == 0:
        return 0
    return (GRAVITATIONAL_CONSTANT * m1 * m2) / (r**2)

def calculate_distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

if __name__ == "__main__":
    main()
