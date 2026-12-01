import pygame
from ppu import SHADE_TO_GREY


scale = 3

def open_window(width, height):
    pygame.init()
    window = pygame.display.set_mode((width * scale, height * scale))
    pygame.display.set_caption("pBoy")
    return window

def show_frame(window, frame):
    img = pygame.Surface((160, 144))
    for row in range(144):
        for col in range(160):
            grey = SHADE_TO_GREY[frame[row][col]]
            img.set_at((col, row), (grey, grey, grey))
    scaled =  pygame.transform.scale(img, window.get_size())
    window.blit(scaled, (0, 0))
    pygame.display.flip()

def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
    return True

if __name__ == "__main__":
    window = open_window(160, 144)
    test = [[(x // 40) for x in range(160)] for y in range(144)]
    show_frame(window, test)
    input("Press Enter to close")
