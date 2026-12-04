buttons = {"right": False, "left": False, "up": False, "down": False, 
           "a": False, "b": False, "select": False, "start": False}


def update_joypad(mem):
    low = 0x0F
    if mem[0xFF00] & 0x10 == 0:
        if buttons["right"]:
            low &= ~0x01
        if buttons["left"]:
            low &= ~0x02
        if buttons["up"]:
            low &= ~0x04
        if buttons["down"]:
            low &= ~0x08
    if mem[0xFF00] & 0x20 == 0:
        if buttons["a"]:
            low &= ~0x01
        if buttons["b"]:
            low &= ~0x02
        if buttons["select"]:
            low &= ~0x04
        if buttons["start"]:
            low &= ~0x08

    mem[0xFF00] = (mem[0xFF00] & 0xF0) | low