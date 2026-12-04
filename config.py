buttons = {"right": False, "left": False, "up": False, "down": False, 
           "a": False, "b": False, "select": False, "start": False}


def update_joypad(mem):
    low = 0x0F
    if mem[0xFF00] & 0x10 == 0:
        low &= 0xF0 | (0x01 if buttons["right"] else 0x00)
        low &= 0xF0 | (0x02 if buttons["left"] else 0x00)
        low &= 0xF0 | (0x04 if buttons["up"] else 0x00)
        low &= 0xF0 | (0x08 if buttons["down"] else 0x00)
    if mem[0xFF00] & 0x20 == 0:
        low &= 0xF0 | (0x01 if buttons["a"] else 0x00)
        low &= 0xF0 | (0x02 if buttons["b"] else 0x00)
        low &= 0xF0 | (0x04 if buttons["select"] else 0x00)
        low &= 0xF0 | (0x08 if buttons["start"] else 0x00)
    mem[0xFF00] = (mem[0xFF00] & 0xF0) | low