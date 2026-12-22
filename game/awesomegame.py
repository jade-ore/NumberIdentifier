import pygame
import math

class Game:

    def __init__(self):
        self.running = True
        self.screen = pygame.display.set_mode((280, 280))
        self.rects = [[0] * 28] * 28
        pygame.init()

    def draw_frame(self):
        self.screen.fill("red")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

        mouse_pos = pygame.mouse.get_pos()
        pressed_mouse = pygame.mouse.get_pressed()
        coordinates = (0, 0)
        if pressed_mouse[0]:
            coordinates = [mouse_pos[0] // 10, mouse_pos[1] // 10]

            coordinates[0] = min(coordinates[0], 27)
            coordinates[1] = min(coordinates[1], 27)

            self.rects[coordinates[0]][coordinates[1]] = 1 
            print(self.rects[0])
            
        for i, rect in enumerate(self.rects):
            for j, pixel in enumerate(rect):
                x = i * 10
                y = j * 10
                col = int(255 * pixel)
                pygame.draw.rect(self.screen, (col, col, col), (x, y, 10, 10))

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


     