import pygame

scale = 3

def open_window(width, height):
    pygame.init()
    window = pygame.display.set_mode((width * scale, height * scale))
    pygame.display.set_caption("pBoy")
    return window


if __name__ == "__main__":
    open_window(160, 144)
    input("Press Enter to close")