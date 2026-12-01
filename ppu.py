from PIL import Image

SHADE_TO_GREY = [255, 170, 85, 0]



def frame_to_image(frame):
    img = Image.new('L', (160, 144))                              # job 1, moved here

    for y in range(144):
        for x in range(160):
            img.putpixel((x, y), SHADE_TO_GREY[frame[y][x]])

    return img                                                    # NEW: hand the image back

def save_png(frame, filename):
    img = frame_to_image(frame)                                   # NEW: get the image from above
    img.save(filename)                                            # job 2, unchanged

def save_gif(images, filename):
    images[0].save(filename, save_all=True, append_images=images[1:], duration=20, loop=0) 

def tile_pixel(mem, tile_addr, row, col):
    low_byte = mem[tile_addr + row * 2]
    high_byte = mem[tile_addr + row * 2 + 1]
    bit = 7 - col
    low = (low_byte >> bit) & 1
    high =(high_byte >> bit) & 1
    return (high << 1) | low

def bg_pixel(mem, x, y):
    SCX = mem[0xFF43]
    SCY = mem[0xFF42]

    bx = (x + SCX) & 0xFF
    by = (y + SCY) & 0xFF

    map_col = bx // 8
    map_row = by // 8
    tile_col = bx % 8
    tile_row = by % 8

    map_base = 0x9800 
    if mem[0xFF40] & 0x08:
        map_base = 0x9C00

    map_addr = map_base + map_row * 32 + map_col
    tile_num = mem[map_addr]

    if mem[0xFF40] & 0x10:
        tile_addr = 0x8000 + tile_num * 16
    else:
        if tile_num >= 0x80:
            tile_num -= 0x100
        tile_addr = 0x9000 + tile_num * 16

    return tile_pixel(mem, tile_addr, tile_row, tile_col)

# Print BG rectangle helper
def print_bg_area(mem, left, top, width, height):
    for y in range(top, top + height):
        for x in range(left, left +width):
            if bg_pixel(mem, x, y) != 0:
                print("#", end="")
            else:
                print(".", end="")
        print()

# Print tile helper
def print_tile(mem, tile_addr):
    for row in range(8):
        for col in range(8):
            if tile_pixel(mem, tile_addr, row, col) != 0:
                print("#", end="")
            else:
                print(".", end="")
        print()

def print_sprites(mem):
    for n in range(40):
        base = 0xFE00 + n * 4
        if mem[base] == 0:
            continue  # Skip sprites with Y=0 (not visible)

        spr_y = mem[base] - 16
        spr_x = mem[base + 1] - 8
        tile_num = mem[base + 2]
        flags = mem[base + 3]
        print(f"Sprite {n}: X={spr_x}, Y={spr_y}, Tile={tile_num}, Flags={flags:08b}")

def render_sprites(mem, frame):
    for n in range(40):
        base = 0xFE00 + n * 4
        if mem[base] == 0:
            continue  # Skip sprites with Y=0 (not visible)

        spr_y = mem[base] - 16
        spr_x = mem[base + 1] - 8
        tile_num = mem[base + 2]
        flags = mem[base + 3]

        if flags & 0x10:
            palette = mem[0xFF49]
        else:
            palette = mem[0xFF48]

        for row in range(8):   
            for col in range(8):
                px = spr_x + col
                py = spr_y + row
                if 0 <= px < 160 and 0 <= py < 144:
                    tile_row = row
                    tile_col = col
                    if flags & 0x40:  # Horizontal flip
                        tile_col = 7 - col
                    if flags & 0x80:  # Vertical flip
                        tile_row = 7 - row

                    value = tile_pixel(mem, 0x8000 + tile_num * 16, tile_row, tile_col)
                    if value != 0:  # Only draw non-zero pixels
                        shade = (palette >> (value * 2)) & 0b11
                        frame[py][px] = shade
                        
def render_background(mem):
    if (mem[0xFF40] & 0x80) == 0:
        return [[0 for _ in range(160)] for _ in range(144)]
    
    bgp = mem[0xFF47]

    grid = []
    for y in range(144):
        row = []
        for x in range(160):
            value = bg_pixel(mem, x, y)
            row.append((bgp >>(value * 2)) & 0b11)
        grid.append(row)

    return grid
