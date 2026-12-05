import pygame
from config import buttons, update_joypad
from ppu import SHADE_TO_GREY


scale = 3

clock = pygame.time.Clock()

KEYS_TO_BUTTONS = {
    pygame.K_RIGHT: "right",  # Right
    pygame.K_LEFT: "left",    # Left
    pygame.K_UP: "up",        # Up
    pygame.K_DOWN: "down",    # Down

    pygame.K_z: "a",          # A
    pygame.K_x: "b",          # B
    pygame.K_RETURN: "start", # Start
    pygame.K_RSHIFT: "select" # Select
}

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
    clock.tick(60)  # Limit to 60 frames per second
    frame_rate = clock.get_fps()
    pygame.display.set_caption(f"pBoy {frame_rate:.2f} FPS")

def handle_events(mem):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False

        # Controls
        if event.type == pygame.KEYDOWN:
            if event.key in KEYS_TO_BUTTONS:
                buttons[KEYS_TO_BUTTONS[event.key]] = True
                update_joypad(mem)
        elif event.type == pygame.KEYUP:
            if event.key in KEYS_TO_BUTTONS:
                buttons[KEYS_TO_BUTTONS[event.key]] = False
                update_joypad(mem)
    return True

if __name__ == "__main__":
    window = open_window(160, 144)
    test = [[(x // 40) for x in range(160)] for y in range(144)]
    show_frame(window, test)
    input("Press Enter to close")
