import os

def build_level(name, subtitle, tile, theme, w, h, plats, ents):
    grid = [['.' for _ in range(w)] for _ in range(h)]
    
    # Ground & spikes
    for x in range(2, w-2, 2):
        grid[h-3][x] = 'K'
    for x in range(w):
        grid[h-2][x] = '#'
        grid[h-1][x] = '#'

    for (y, x, l, char) in plats:
        for i in range(l):
            if x+i < w:
                grid[y][x+i] = char
                
    for (y, x, char) in ents:
        grid[y][x] = char
        
    lines = []
    lines.append(f"LEVELS.push({{name:'{name}',subtitle:'{subtitle}',tileType:'{tile}',themeIdx:{theme},map:[")
    for r in grid:
        lines.append("  '" + "".join(r) + "',")
    lines.append("]});")
    return "\n".join(lines)

LVLS = []

# Function to generate overlapping lattice platforms easily
def make_lattice(shape='all'):
    p = []
    # layers at 21, 17, 13, 9, 5.
    for y in [21, 17, 13, 9, 5]:
        offset = 0 if y % 2 != 0 else 6
        for x in range(offset, 60, 14):
            if shape == 'v':
                if y == 21 and (x > 20 and x < 40): continue
                if y == 17 and (x > 10 and x < 50): continue
                if y == 13 and (x > 0 and x < 60): continue
            elif shape == 'diag':
                if x > y * 3: continue
            
            p.append((y, x, 8, '#'))
    return p

# 1. Power Plant (Split Paths)
p1 = [
    (21, 0, 8, '#'), (21, 16, 8, '#'), (21, 32, 8, '#'), (21, 48, 8, '#'),
    (17, 8, 8, '#'), (17, 24, 8, '#'), (17, 40, 8, '#'), (17, 56, 8, '#'),
    (13, 0, 8, '#'), (13, 16, 8, '#'), (13, 32, 8, '#'), (13, 48, 8, '#'),
    (9, 8, 8, '#'), (9, 24, 8, '#'), (9, 40, 8, '#'), (9, 56, 8, '#'),
    (5, 16, 8, '#'), (5, 32, 8, '#'), (5, 48, 8, '#')
]
e1 = [
    (20, 2, 'P'), (20, 18, '1'), (20, 36, 'c'), (20, 50, '1'),
    (16, 12, 'W'), (16, 28, 'c'), (16, 44, '1'), (16, 60, 'c'),
    (12, 4, 'c'), (12, 20, '1'), (12, 34, 'C'), (12, 36, '$'), (12, 52, '1'),
    (8, 12, 'X'), (8, 28, '1'), (8, 44, 'c'), (8, 60, '1'),
    (4, 20, 'c'), (4, 34, '1'), (4, 52, 'E')
]
LVLS.append(build_level('Power Plant','Tutorial — Aprende o Muere','tile_0',0,66,26,p1,e1))

# 2. Research Lab (Stairs)
p2 = [
    (21, 0, 8, '#'), (21, 24, 8, '#'), (21, 40, 8, '#'), (21, 56, 8, '#'),
    (18, 12, 8, '#'), (18, 32, 8, '#'), (18, 48, 8, '#'),
    (15, 4, 8, '#'), (15, 20, 8, '#'), (15, 38, 8, '#'),
    (12, 14, 8, '#'), (12, 30, 8, '#'), (12, 50, 8, '#'),
    (9, 6, 8, '#'), (9, 24, 8, '#'), (9, 42, 8, '#'),
    (6, 16, 8, '#'), (6, 34, 8, '#'), (6, 54, 8, '#')
]
e2 = [
    (20, 2, 'P'), (20, 26, '1'), (20, 42, 'c'), (20, 58, '2'),
    (17, 14, 'c'), (17, 36, '1'), (17, 52, 'K'),
    (14, 6, '1'), (14, 24, 'c'), (14, 40, 'h'),
    (11, 16, 'X'), (11, 32, '1'), (11, 54, '$'), (11, 52, 'C'),
    (8, 8, 'c'), (8, 26, '1'), (8, 46, 'K'),
    (5, 18, '1'), (5, 38, 'c'), (5, 58, 'E')
]
LVLS.append(build_level('Research Lab','Lab — Sin Escapatoria','tile_1',1,66,26,p2,e2))

# 3. Magnetic Tunnels (Twin Towers concept but horizontal span)
p3 = [
    (21, 0, 8, '#'), (21, 54, 8, '#'),
    (18, 12, 8, '#'), (18, 42, 8, '#'),
    (15, 0, 8, '#'), (15, 24, 8, '#'), (15, 54, 8, '#'),
    (12, 12, 8, '#'), (12, 36, 8, '#'),
    (9, 0, 8, '#'), (9, 24, 8, '#'), (9, 48, 8, '#'),
    (6, 12, 8, '#'), (6, 36, 8, '#'),
    (3, 48, 8, '#')
]
e3 = [
    (20, 3, 'P'), (20, 58, '1'),
    (17, 16, 'c'), (17, 46, '1'),
    (14, 4, 'K'), (14, 28, '1'), (14, 58, 'C'),
    (11, 16, '1'), (11, 40, 'X'),
    (8, 4, 'c'), (8, 28, '1'), (8, 52, '$'),
    (5, 16, '1'), (5, 40, '1'),
    (2, 54, 'E')
]
LVLS.append(build_level('Magnetic Tunnels','Túneles — Sube o Muere','tile_2',2,66,26,p3,e3))

# 4. Cryogenic Zone (Ice multiple layers)
p4 = []
for y in [22, 18, 14, 10, 6]:
    off = 0 if y%4!=0 else 10
    for x in range(off, 60, 20):
        p4.append((y, x, 12, 'I')) # wider platforms for ice
e4 = [
    (21, 4, 'P'), (21, 24, '1'), (21, 44, 'c'),
    (17, 16, '2'), (17, 36, '1'), (17, 56, 'h'),
    (13, 4, 'c'), (13, 24, 'C'), (13, 22, '$'), (13, 44, '1'),
    (9, 16, '1'), (9, 36, 'X'), (9, 56, '1'),
    (5, 24, 'a'), (5, 44, '2'), (5, 50, 'E')
]
LVLS.append(build_level('Cryogenic Zone','Hielo — Control o Muerte','tile_ice',3,70,26,p4,e4))

# 5. Acid Depths (Descend)
p5 = [
    (5, 0, 8, '#'), (5, 16, 8, '#'),
    (9, 8, 8, '#'), (9, 24, 8, '#'),
    (13, 16, 8, '#'), (13, 32, 8, '#'),
    (17, 24, 8, '#'), (17, 40, 8, '#'),
    (21, 32, 8, '#'), (21, 48, 8, '#'), (21, 64, 8, '#')
]
e5 = [
    (4, 2, 'P'), (4, 20, 'c'),
    (8, 12, '1'), (8, 28, '1'),
    (12, 20, '2'), (12, 34, 'C'), (12, 38, '$'),
    (16, 28, 'c'), (16, 46, 'X'),
    (20, 36, '1'), (20, 52, '2'), (20, 68, 'E')
]
LVLS.append(build_level('Acid Depths','Profundidades — Zona de Guerra','tile_1',4,76,26,p5,e5))

# 6. Guard Outpost (L-Shape climb then run)
p6 = []
for y in [22, 17, 12, 7]:
    p6.append((y, 0, 10, '#'))
    p6.append((y, 14, 10, '#'))
for x in range(28, 80, 12):
    p6.append((12, x, 8, '#'))
    p6.append((7, x+6, 8, '#'))
e6 = [
    (21, 4, 'P'), (21, 18, 'c'),
    (16, 4, '1'), (16, 18, '1'),
    (11, 4, 'C'), (11, 18, '$'), (11, 32, '3'), (11, 56, '1'),
    (6, 4, 'c'), (6, 20, '2'), (6, 40, 'a'), (6, 60, '3'), (6, 80, 'E')
]
LVLS.append(build_level('Guard Outpost','Territorio Hostil — Dispara o Muere','tile_0',5,86,26,p6,e6))

# 7. Waste Facility (Danger floor, Islands)
p7 = [
    (20, 6, 8, '#'), (20, 24, 8, '#'), (20, 42, 8, '#'), (20, 60, 8, '#'),
    (16, 14, 8, '#'), (16, 32, 8, '#'), (16, 50, 8, '#'), (16, 68, 8, '#'),
    (12, 22, 8, '#'), (12, 40, 8, '#'), (12, 58, 8, '#'),
    (8, 30, 8, '#'), (8, 48, 8, '#'), (8, 66, 8, '#')
]
e7 = [
    (19, 8, 'P'), (19, 28, '1'), (19, 46, 'c'), (19, 64, '2'),
    (15, 18, 'c'), (15, 36, 'C'), (15, 54, '$'), (15, 72, '1'),
    (11, 26, '2'), (11, 44, 'X'), (11, 62, '3'),
    (7, 34, 'c'), (7, 52, '1'), (7, 70, 'E')
]
LVLS.append(build_level('Waste Facility','Zona de Riesgo — Sin Tregua','tile_danger',6,80,26,p7,e7))

# 8. AI Archives (Ice complex lattice)
p8 = []
for y in [22, 18, 14, 10, 6]:
    off = 0 if y%4!=0 else 10
    for x in range(off, 70, 16):
        p8.append((y, x, 10, 'I'))
e8 = [
    (21, 2, 'P'), (21, 22, '3'), (21, 38, 'c'), (21, 54, 'a'),
    (17, 14, '1'), (17, 30, '3'), (17, 46, 'c'), (17, 62, '1'),
    (13, 6, 'c'), (13, 22, 'C'), (13, 38, '$'), (13, 54, '3'),
    (9, 14, '3'), (9, 30, 'X'), (9, 46, 'c'), (9, 62, '3'),
    (5, 6, '1'), (5, 22, 'a'), (5, 38, 'c'), (5, 72, 'E')
]
LVLS.append(build_level('AI Archives','Núcleo de Datos — Persecución Total','tile_ice',7,80,26,p8,e8))

# 9. Final Ascent (Tons of enemies, narrow paths)
p9 = []
for y in [24, 20, 16, 12, 8, 4]:
    off = 2 if y%8==0 else 12
    for x in range(off, 80, 20):
        p9.append((y, x, 8, '#'))
e9 = [
    (23, 4, 'P'), (23, 26, '3'), (23, 46, '3'), (23, 66, 'c'),
    (19, 16, '3'), (19, 36, '3'), (19, 56, '3'), (19, 76, 'a'),
    (15, 6, 'C'), (15, 26, '3'), (15, 46, '3'), (15, 66, 'X'),
    (11, 16, '3'), (11, 36, '3'), (11, 56, '$'), (11, 76, '3'),
    (7, 6, '1'), (7, 26, '3'), (7, 46, '3'), (7, 66, 'c'),
    (3, 16, '3'), (3, 36, '3'), (3, 56, '3'), (3, 80, 'E')
]
LVLS.append(build_level('Final Ascent','Sin Retorno — Máximo Peligro','tile_1',8,90,28,p9,e9))

# 10. Central Core (Boss Arena + approach)
p10 = [
    (21, 0, 8, '#'), (17, 12, 8, '#'), (13, 24, 8, '#'), # approach
    (21, 36, 44, '#'), # Huge flat arena
    (15, 42, 6, '#'), (15, 66, 6, '#'), # Cover platforms
    (10, 54, 6, '#') # Snipe platform
]
e10 = [
    (20, 4, 'P'), (16, 16, '3'), (12, 26, 'C'), (12, 28, '$'),
    (20, 56, 'B'), (20, 76, 'E'),
    (14, 44, 'h'), (14, 68, 'a'),
    (9, 56, '3')
]
LVLS.append(build_level('Central Core','CONFRONTACIÓN FINAL — ARK Te Espera','tile_0',9,84,26,p10,e10))

out = "const LEVELS = [];\n" + "\n".join(LVLS)
with open('levels_generated.js', 'w', encoding='utf-8') as f:
    f.write(out)

print("success")
