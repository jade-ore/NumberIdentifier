import pygame
import math

class Game:

    def __init__(self):
        self.running = True
        self.screen = pygame.display.set_mode((350, 280))
        self.rects = []
        pygame.init()

    def draw_frame(self):
        self.screen.fill("red")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def render(self):
        pygame.display.flip()

    def end(self):
        self.running = False
        pygame.quit()

    def draw_image(self, pixels):
        for i in range(len(pixels)):
            pixel = pixels[i]
            x = int(i % 28) * 10
            y = int((i / 28)) * 10
            col = int(255 * pixel)
            pygame.draw.rect(self.screen, (col, col, col), (x, y, 10, 10))


     