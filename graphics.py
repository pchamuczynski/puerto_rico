"""Procedurally drawn artwork for the board (no image files needed).

Every sprite is built from pygame primitives and cached by its parameters,
so the board can be redrawn many times per second without slowing down.
"""
import functools
import random

import pygame

from board import Building, Crop, Plantation, Role

BT = Building.BuildingType
CT = Crop.CropType
PT = Plantation.PlantationType
RT = Role.RoleType

# -- palette -------------------------------------------------------------------

CROP_COLORS = {
    CT.CORN: (240, 196, 48),
    CT.INDIGO: (52, 78, 196),
    CT.SUGAR: (246, 244, 236),
    CT.TOBACCO: (176, 116, 62),
    CT.COFFEE: (86, 54, 36),
}
PLANTATION_CROP = {PT.CORN: CT.CORN, PT.INDIGO: CT.INDIGO, PT.SUGAR: CT.SUGAR,
                   PT.TOBACCO: CT.TOBACCO, PT.COFFEE: CT.COFFEE}
PLANTATION_COLORS = {pt: CROP_COLORS[ct] for pt, ct in PLANTATION_CROP.items()}
PLANTATION_COLORS[PT.QUARRY] = (150, 150, 150)

VIOLET = (142, 92, 186)
GOLD = (222, 176, 62)
PARCHMENT_TOP = (252, 244, 222)
PARCHMENT_BOTTOM = (228, 212, 178)
INK = (40, 30, 20)
WOOD = (122, 80, 44)
WOOD_DARK = (78, 50, 28)
PAWN = (156, 96, 44)
PAWN_DARK = (72, 42, 18)
ISLAND_TOP = (104, 168, 86)
ISLAND_BOTTOM = (72, 132, 64)
SEA_TOP = (44, 104, 150)
SEA_BOTTOM = (24, 62, 104)
SAND = (232, 214, 170)

PRODUCTION_CROP = {
    BT.SMALL_INDIGO_PLANT: CT.INDIGO, BT.LARGE_INDIGO_PLANT: CT.INDIGO,
    BT.SMALL_SUGAR_MILL: CT.SUGAR, BT.LARGE_SUGAR_MILL: CT.SUGAR,
    BT.TOBACCO_STORAGE: CT.TOBACCO, BT.COFFEE_ROASTER: CT.COFFEE,
}

ROLE_COLORS = {
    RT.SETTLER: (86, 150, 70), RT.MAYOR: (150, 96, 50), RT.BUILDER: (128, 86, 176),
    RT.CRAFTSMAN: (204, 120, 46), RT.TRADER: (40, 140, 140), RT.CAPTAIN: (46, 92, 170),
    RT.PROSPECTOR: (120, 120, 128),
}

_FONTS = {}


def font(size, bold=False):
    key = (size, bold)
    if key not in _FONTS:
        _FONTS[key] = pygame.font.SysFont("Arial", max(6, size), bold=bold)
    return _FONTS[key]


# -- helpers -------------------------------------------------------------------

def shade(color, factor):
    return tuple(max(0, min(255, int(c * factor))) for c in color[:3])


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def _round_mask(surface, radius):
    if radius <= 0:
        return surface
    mask = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    pygame.draw.rect(mask, (255, 255, 255, 255), mask.get_rect(), border_radius=radius)
    surface.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    return surface


def _noise(surface, strength, seed, density=6):
    """Sprinkle lighter and darker specks for a hand-made texture."""
    rng = random.Random(seed)
    w, h = surface.get_size()
    layer = pygame.Surface((w, h), pygame.SRCALPHA)
    for _ in range(w * h // max(1, density * 4)):
        x, y = rng.randrange(w), rng.randrange(h)
        value = 255 if rng.random() < 0.5 else 0
        layer.fill((value, value, value, rng.randint(4, strength)), (x, y, 2, 2))
    surface.blit(layer, (0, 0))
    return surface


@functools.lru_cache(maxsize=512)
def gradient(w, h, top, bottom, radius=0, texture=0, seed=0):
    surface = pygame.Surface((max(1, w), max(1, h)), pygame.SRCALPHA)
    for y in range(h):
        pygame.draw.line(surface, lerp(top, bottom, y / max(1, h - 1)), (0, y), (w, y))
    if texture:
        _noise(surface, texture, seed)
    return _round_mask(surface, radius)


def shadow(screen, rect, radius=6, offset=3, alpha=70):
    box = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    pygame.draw.rect(box, (0, 0, 0, alpha), box.get_rect(), border_radius=radius)
    screen.blit(box, (rect.x + offset, rect.y + offset))


@functools.lru_cache(maxsize=1024)
def outlined_text(text, size, color=(255, 255, 255), outline=(20, 20, 20), bold=True):
    face = font(size, bold)
    inner = face.render(text, True, color)
    w, h = inner.get_width() + 2, inner.get_height() + 2
    surface = pygame.Surface((w, h), pygame.SRCALPHA)
    border = face.render(text, True, outline)
    for dx in (0, 1, 2):
        for dy in (0, 1, 2):
            if (dx, dy) != (1, 1):
                surface.blit(border, (dx, dy))
    surface.blit(inner, (1, 1))
    return surface


def blit_center(screen, surface, center):
    screen.blit(surface, surface.get_rect(center=center))


# -- small icons -----------------------------------------------------------------

@functools.lru_cache(maxsize=256)
def colonist(size):
    """A colonist pawn, size x size pixels."""
    size = max(6, size)
    s = pygame.Surface((size, size), pygame.SRCALPHA)
    cx = size / 2
    head_r = size * 0.19
    body = [(cx - size * 0.30, size * 0.96), (cx - size * 0.16, size * 0.50),
            (cx + size * 0.16, size * 0.50), (cx + size * 0.30, size * 0.96)]
    pygame.draw.polygon(s, PAWN, body)
    pygame.draw.polygon(s, PAWN_DARK, body, 1)
    pygame.draw.circle(s, PAWN, (int(cx), int(size * 0.30)), int(head_r) + 1)
    pygame.draw.circle(s, PAWN_DARK, (int(cx), int(size * 0.30)), int(head_r) + 1, 1)
    pygame.draw.circle(s, shade(PAWN, 1.35), (int(cx - head_r * 0.35), int(size * 0.30 - head_r * 0.35)),
                       max(1, int(head_r * 0.35)))
    return s


@functools.lru_cache(maxsize=128)
def empty_colonist_slot(size):
    size = max(6, size)
    s = pygame.Surface((size, size), pygame.SRCALPHA)
    pygame.draw.circle(s, (255, 255, 255, 90), (size // 2, size // 2), size // 2 - 1)
    pygame.draw.circle(s, (60, 40, 20, 200), (size // 2, size // 2), size // 2 - 1, 1)
    return s


@functools.lru_cache(maxsize=128)
def coin(size, label=""):
    size = max(8, size)
    s = pygame.Surface((size, size), pygame.SRCALPHA)
    r = size // 2 - 1
    pygame.draw.circle(s, shade(GOLD, 0.7), (size // 2, size // 2), r)
    pygame.draw.circle(s, GOLD, (size // 2 - 1, size // 2 - 1), r - 1)
    pygame.draw.circle(s, shade(GOLD, 1.2), (size // 2 - 1, size // 2 - 1), max(1, r - 3), 1)
    if label:
        text = font(max(6, int(size * 0.62)), True).render(label, True, (80, 50, 10))
        if text.get_width() > size - 2:
            text = pygame.transform.smoothscale(text, (size - 2, text.get_height()))
        s.blit(text, text.get_rect(center=(size // 2 - 1, size // 2 - 1)))
    return s


@functools.lru_cache(maxsize=128)
def vp_chip(size, label=""):
    """Victory point chip: a dark red hexagon-like shield."""
    size = max(8, size)
    s = pygame.Surface((size, size), pygame.SRCALPHA)
    c = size / 2
    points = [(c, 1), (size - 2, size * 0.28), (size - 2, size * 0.72), (c, size - 1), (2, size * 0.72), (2, size * 0.28)]
    pygame.draw.polygon(s, (150, 40, 40), points)
    pygame.draw.polygon(s, (90, 20, 20), points, 1)
    if label:
        text = font(max(6, int(size * 0.55)), True).render(label, True, (255, 240, 220))
        if text.get_width() > size - 3:
            text = pygame.transform.smoothscale(text, (size - 3, text.get_height()))
        s.blit(text, text.get_rect(center=(int(c), int(c))))
    return s


@functools.lru_cache(maxsize=256)
def barrel(crop, size):
    """A barrel of goods in the colour of the crop."""
    size = max(6, size)
    s = pygame.Surface((size, size), pygame.SRCALPHA)
    color = CROP_COLORS[crop]
    w, h = int(size * 0.80), int(size * 0.94)
    x0, y0 = (size - w) // 2, (size - h) // 2
    body = pygame.Surface((w, h), pygame.SRCALPHA)
    for i in range(w):
        t = abs(i - w / 2) / (w / 2)
        pygame.draw.line(body, shade(color, 1.12 - 0.42 * t * t), (i, 0), (i, h))
    _round_mask(body, max(2, w // 3))
    s.blit(body, (x0, y0))
    hoop = shade(color, 0.45) if crop != CT.COFFEE else (40, 24, 14)
    thick = max(1, size // 14)
    for f in (0.2, 0.8):
        y = y0 + int(h * f)
        pygame.draw.line(s, hoop, (x0 + 1, y), (x0 + w - 2, y), thick)
    pygame.draw.rect(s, shade(color, 0.42), (x0, y0, w, h), 1, border_radius=max(2, w // 3))
    return s


@functools.lru_cache(maxsize=64)
def empty_slot(size, radius=4):
    s = pygame.Surface((size, size), pygame.SRCALPHA)
    pygame.draw.rect(s, (255, 255, 255, 40), s.get_rect(), border_radius=radius)
    pygame.draw.rect(s, (255, 255, 255, 110), s.get_rect(), 1, border_radius=radius)
    return s


# -- plantations -------------------------------------------------------------------

# Each plantation shows one big plant symbol on a pale background in the crop's
# tint. Symbols are drawn on a 100 x 100 grid at 4x the final size and scaled
# down, which gives smooth edges at any tile size.

PLANTATION_BACKGROUNDS = {
    PT.CORN: ((255, 244, 184), (238, 206, 104)),
    PT.INDIGO: ((214, 226, 255), (142, 166, 236)),
    PT.SUGAR: ((236, 250, 222), (178, 214, 150)),
    PT.TOBACCO: ((252, 228, 190), (214, 168, 108)),
    PT.COFFEE: ((248, 222, 206), (200, 150, 124)),
    PT.QUARRY: ((230, 226, 218), (166, 160, 150)),
}
PLANTATION_NAMES = {PT.CORN: "Corn", PT.INDIGO: "Indigo", PT.SUGAR: "Sugar",
                    PT.TOBACCO: "Tobacco", PT.COFFEE: "Coffee", PT.QUARRY: "Quarry"}

LEAF = (62, 140, 52)
LEAF_DARK = (34, 92, 30)
OUTLINE = (40, 36, 28)


def _symbol(ptype, S):
    """The plant symbol drawn on an S x S surface (S = 4 x the tile size)."""
    s = pygame.Surface((S, S), pygame.SRCALPHA)
    k = S / 100.0
    w = max(1, int(2.2 * k))  # outline width

    def P(*xy):
        return [(x * k, y * k) for x, y in zip(xy[0::2], xy[1::2])]

    def poly(color, *xy, outline=True):
        points = P(*xy)
        pygame.draw.polygon(s, color, points)
        if outline:
            pygame.draw.polygon(s, OUTLINE, points, w)

    def ellipse(color, x, y, ew, eh, outline=True):
        rect = pygame.Rect(int((x - ew / 2) * k), int((y - eh / 2) * k), int(ew * k), int(eh * k))
        pygame.draw.ellipse(s, color, rect)
        if outline:
            pygame.draw.ellipse(s, OUTLINE, rect, w)

    def line(color, width, *xy):
        pygame.draw.lines(s, color, False, P(*xy), max(1, int(width * k)))

    def leaf(cx, cy, length, width, angle, color=LEAF):
        """A pointed leaf centred at cx, cy, rotated by angle (degrees)."""
        import math
        a = math.radians(angle)
        ca, sa = math.cos(a), math.sin(a)
        pts = []
        for t in range(0, 21):
            u = t / 20.0  # 0..1 along the leaf
            half = width / 2 * math.sin(math.pi * u) ** 0.8
            pts.append((u - 0.5, half))
        pts += [(u, -h) for u, h in reversed(pts)]
        xy = []
        for u, h in pts:
            x, y = u * length, h
            xy += [cx + x * ca - y * sa, cy + x * sa + y * ca]
        poly(color, *xy)
        # middle vein
        line(LEAF_DARK if color == LEAF else shade(color, 0.6), 1.6,
             cx - length / 2 * ca * 0.85, cy - length / 2 * sa * 0.85,
             cx + length / 2 * ca * 0.85, cy + length / 2 * sa * 0.85)

    if ptype == PT.CORN:
        # an ear of corn with kernels, wrapped by two husk leaves
        ellipse((248, 204, 48), 50, 44, 34, 70)
        for row in range(9):
            y = 16 + row * 7
            half = 15 * (1 - ((y - 44) / 36) ** 2) ** 0.5
            x = 50 - half + 3
            while x < 50 + half - 2:
                pygame.draw.circle(s, (214, 158, 20), (int(x * k), int(y * k)), max(1, int(1.6 * k)))
                x += 6
        poly((106, 172, 66), 50, 94, 30, 78, 24, 46, 36, 36, 40, 66)
        poly((86, 152, 52), 50, 94, 70, 78, 76, 46, 64, 36, 60, 66)
    elif ptype == PT.INDIGO:
        # indigo shrub: a stem with paired leaves and blue-violet flower spikes
        line(LEAF_DARK, 4, 50, 94, 50, 20)
        for i, y in enumerate((78, 62, 46)):
            leaf(36, y, 26, 11, 200 - i * 6)
            leaf(64, y, 26, 11, -20 + i * 6)
        for cx, cy, tilt in ((50, 22, 0), (30, 32, -20), (70, 32, 20)):
            for j in range(4):
                ellipse((70, 70, 200) if j % 2 else (46, 50, 168), cx + tilt * 0.08 * j, cy - j * 5, 11, 8)
    elif ptype == PT.SUGAR:
        # three sugar cane stalks with joints and long leaves
        for x, top, color in ((32, 22, (150, 196, 70)), (50, 10, (178, 214, 84)), (68, 26, (150, 196, 70))):
            pygame.draw.rect(s, color, pygame.Rect(int((x - 5) * k), int(top * k), int(10 * k), int((96 - top) * k)))
            pygame.draw.rect(s, OUTLINE, pygame.Rect(int((x - 5) * k), int(top * k), int(10 * k), int((96 - top) * k)), w)
            y = top + 14
            while y < 94:
                line(shade(color, 0.55), 2.2, x - 5, y, x + 5, y)
                y += 16
        leaf(24, 30, 34, 8, 230)
        leaf(76, 34, 34, 8, -50)
        leaf(62, 14, 26, 7, -70)
    elif ptype == PT.TOBACCO:
        # one big tobacco leaf, golden brown, with veins
        leaf(50, 52, 96, 50, -60, (196, 150, 72))
        import math
        a = math.radians(-60)
        for t in (-0.3, -0.1, 0.1, 0.3):
            bx, by = 50 + t * 96 * math.cos(a), 52 + t * 96 * math.sin(a)
            for side in (1, -1):
                ex = bx + 16 * math.cos(a + side * 1.1)
                ey = by + 16 * math.sin(a + side * 1.1)
                line((132, 92, 40), 1.4, bx, by, ex, ey)
        line(LEAF_DARK, 3, 50 - 48 * math.cos(a) * 0.95, 52 - 48 * math.sin(a) * 0.95,
             50 - 48 * math.cos(a) * 1.15, 52 - 48 * math.sin(a) * 1.15)
    elif ptype == PT.COFFEE:
        # a sprig with two leaves, red cherries and a roasted bean in front
        line(LEAF_DARK, 3, 18, 20, 50, 40, 80, 30)
        leaf(28, 20, 34, 15, 200, (44, 120, 50))
        leaf(78, 22, 34, 15, -30, (44, 120, 50))
        for cx, cy in ((44, 46), (56, 44), (50, 36)):
            pygame.draw.circle(s, (204, 40, 40), (int(cx * k), int(cy * k)), int(7 * k))
            pygame.draw.circle(s, OUTLINE, (int(cx * k), int(cy * k)), int(7 * k), w)
            pygame.draw.circle(s, (250, 150, 140), (int((cx - 2) * k), int((cy - 2) * k)), max(1, int(2 * k)))
        ellipse((104, 60, 32), 50, 74, 40, 30)
        line((50, 28, 14), 3, 40, 66, 48, 72, 52, 76, 60, 82)
    elif ptype == PT.QUARRY:
        # a pile of grey stones with a pickaxe
        line((120, 80, 40), 5, 76, 66, 36, 22)
        poly((150, 150, 158), 10, 40, 22, 24, 36, 16, 54, 10, 40, 22, 28, 30)
        for cx, cy, ew, eh, g in ((30, 74, 36, 26, 140), (66, 78, 40, 26, 160), (48, 60, 34, 24, 180)):
            ellipse((g, g, g + 6), cx, cy, ew, eh)
            ellipse((g + 40, g + 40, g + 44), cx - ew * 0.15, cy - eh * 0.18, ew * 0.3, eh * 0.25, outline=False)
    return s


@functools.lru_cache(maxsize=256)
def plantation_tile(ptype, size, worked=None):
    """A plantation token. worked: None = not on a player's island (no colonist
    spot), True = a colonist works it, False = it lies idle (dimmed, empty spot)."""
    size = max(6, size)
    radius = max(2, size // 6)
    top, bottom = PLANTATION_BACKGROUNDS[ptype]
    tile = gradient(size, size, top, bottom, radius, 8, 3).copy()
    pad = max(1, size // 20)
    inner = size - 2 * pad
    big = _symbol(ptype, inner * 4)
    tile.blit(pygame.transform.smoothscale(big, (inner, inner)), (pad, pad))
    # bevel: light inner edge at the top, dark at the bottom, so it reads as a token
    edge = max(1, size // 24)
    if size >= 20:
        bevel = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.rect(bevel, (255, 255, 255, 140), (edge, edge, size - 2 * edge, size - 2 * edge),
                         1, border_radius=max(1, radius - edge))
        pygame.draw.rect(bevel, (0, 0, 0, 60), (edge, size // 2, size - 2 * edge, size // 2 - edge),
                         1, border_bottom_left_radius=max(1, radius - edge), border_bottom_right_radius=max(1, radius - edge))
        tile.blit(bevel, (0, 0))
    border = shade(PLANTATION_COLORS[ptype], 0.55) if ptype != PT.SUGAR else (110, 150, 80)
    pygame.draw.rect(tile, border, tile.get_rect(), edge, border_radius=radius)
    if worked is not None:
        if not worked:
            veil = pygame.Surface((size, size), pygame.SRCALPHA)
            pygame.draw.rect(veil, (40, 40, 40, 90), veil.get_rect(), border_radius=radius)
            tile.blit(veil, (0, 0))
        # colonist spot in the bottom-right corner
        spot = max(8, int(size * 0.40))
        cx, cy = size - spot // 2 - edge, size - spot // 2 - edge
        pygame.draw.circle(tile, (255, 250, 236) if worked else (200, 196, 186), (cx, cy), spot // 2)
        pygame.draw.circle(tile, (90, 70, 50), (cx, cy), spot // 2, 1)
        if worked:
            pawn = colonist(int(spot * 0.86))
            tile.blit(pawn, pawn.get_rect(center=(cx, cy + 1)))
    return tile


@functools.lru_cache(maxsize=32)
def empty_plantation(size):
    radius = max(2, size // 8)
    s = pygame.Surface((size, size), pygame.SRCALPHA)
    pygame.draw.rect(s, (40, 80, 30, 70), s.get_rect(), border_radius=radius)
    pygame.draw.rect(s, (230, 240, 200, 90), s.get_rect(), 1, border_radius=radius)
    return s


# -- buildings ---------------------------------------------------------------------

def building_color(building_type, large=False):
    if building_type in PRODUCTION_CROP:
        return CROP_COLORS[PRODUCTION_CROP[building_type]]
    return GOLD if large else VIOLET


@functools.lru_cache(maxsize=2048)
def building_card(building_type, w, h, points, workers=-1, max_workers=0, cost=None, amount=None, large=False):
    """A building tile. workers=-1 means "don't show colonist slots" (city supply)."""
    w, h = max(20, w), max(12, h)
    radius = max(3, h // 7)
    s = gradient(w, h, PARCHMENT_TOP, PARCHMENT_BOTTOM, radius, 10, hash(building_type.name) % 100).copy()
    band = building_color(building_type, large)
    stripe = max(4, w // 11)
    pygame.draw.rect(s, band, (0, 0, stripe, h), border_top_left_radius=radius, border_bottom_left_radius=radius)
    pygame.draw.line(s, shade(band, 0.7), (stripe, 0), (stripe, h))

    # name, 1-2 lines
    words = building_type.name.replace("_", " ").title().split(" ")
    lines = [" ".join(words[:-1]), words[-1]] if len(words) > 1 else words
    size = max(7, h // 4)
    y = max(1, h // 22)
    text_w = w - stripe - 6
    for line in lines:
        if not line:
            continue
        text = font(size, True).render(line, True, INK)
        if text.get_width() > text_w:
            text = pygame.transform.smoothscale(text, (text_w, text.get_height()))
        s.blit(text, (stripe + 3, y))
        y += text.get_height() - 1

    badge = max(10, int(h * 0.36))
    if large and h > 2.5 * badge + y:
        note = font(max(7, size - 2)).render("2 spaces", True, shade(INK, 2.5))
        s.blit(note, (stripe + 3, y + 1))
    # VP chip bottom right
    s.blit(vp_chip(badge, str(points)), (w - badge - 2, h - badge - 2))
    # cost coin and supply count bottom left (city supply)
    if cost is not None:
        s.blit(coin(badge, str(cost)), (stripe + 2, h - badge - 2))
        if amount is not None:
            text = font(max(7, int(badge * 0.62)), True).render(f"x{amount}", True, INK)
            s.blit(text, (stripe + 4 + badge, h - text.get_height() - 3))
    # colonist slots
    if workers >= 0:
        pawn = max(8, int(h * 0.36))
        for i in range(max_workers):
            sprite = colonist(pawn) if i < workers else empty_colonist_slot(pawn)
            s.blit(sprite, (stripe + 2 + i * (pawn + 1), h - pawn - 2))

    border = shade(GOLD, 0.6) if large else (90, 70, 50)
    pygame.draw.rect(s, border, s.get_rect(), 2 if large else 1, border_radius=radius)
    return s


@functools.lru_cache(maxsize=64)
def empty_building_slot(w, h):
    radius = max(3, h // 7)
    s = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.rect(s, (240, 230, 200, 60), s.get_rect(), border_radius=radius)
    pygame.draw.rect(s, (255, 250, 230, 110), s.get_rect(), 1, border_radius=radius)
    return s


# -- roles ---------------------------------------------------------------------

def _role_icon(s, rtype, rect):
    x, y, w, h = rect
    cx, cy = x + w // 2, y + h // 2
    r = min(w, h) // 2
    if rtype == RT.SETTLER:
        tile = plantation_tile(PT.CORN, max(8, 2 * r - 2))
        s.blit(tile, tile.get_rect(center=(cx, cy)))
    elif rtype == RT.MAYOR:
        pawn = colonist(max(8, 2 * r))
        s.blit(pawn, pawn.get_rect(center=(cx, cy)))
    elif rtype == RT.BUILDER:
        body = pygame.Rect(0, 0, int(r * 1.4), int(r * 0.9))
        body.midbottom = (cx, cy + int(r * 0.8))
        pygame.draw.rect(s, (236, 222, 190), body)
        pygame.draw.polygon(s, (170, 60, 40), [(body.left - 2, body.top), (cx, cy - int(r * 0.9)), (body.right + 2, body.top)])
        pygame.draw.rect(s, (110, 70, 40), (cx - r // 5, body.bottom - int(r * 0.5), max(2, r // 2.5), int(r * 0.5)))
    elif rtype == RT.CRAFTSMAN:
        b = barrel(CT.TOBACCO, max(8, 2 * r))
        s.blit(b, b.get_rect(center=(cx, cy)))
    elif rtype == RT.TRADER:
        c = coin(max(8, int(1.8 * r)), "$")
        s.blit(c, c.get_rect(center=(cx, cy)))
    elif rtype == RT.CAPTAIN:
        hull = [(cx - r, cy + r * 0.2), (cx + r, cy + r * 0.2), (cx + r * 0.6, cy + r * 0.8), (cx - r * 0.6, cy + r * 0.8)]
        pygame.draw.polygon(s, WOOD, hull)
        pygame.draw.line(s, WOOD_DARK, (cx, cy + r * 0.2), (cx, cy - r), max(1, r // 6))
        pygame.draw.polygon(s, (245, 240, 225), [(cx + 2, cy - r * 0.9), (cx + r * 0.8, cy + r * 0.05), (cx + 2, cy + r * 0.05)])
    elif rtype == RT.PROSPECTOR:
        c = coin(max(8, int(1.4 * r)))
        s.blit(c, c.get_rect(center=(cx - r // 4, cy + r // 5)))
        s.blit(c, c.get_rect(center=(cx + r // 4, cy - r // 5)))


@functools.lru_cache(maxsize=256)
def role_card(rtype, w, h, coins):
    w, h = max(30, w), max(14, h)
    color = ROLE_COLORS.get(rtype, (120, 120, 120))
    radius = max(3, h // 5)
    s = gradient(w, h, shade(color, 1.25), shade(color, 0.85), radius, 10, int(rtype.value)).copy()
    icon_size = h - 4
    _role_icon(s, rtype, (2, 2, icon_size, icon_size))
    if coins:  # doubloons lying on the role: a coin over the icon's corner
        badge = coin(max(10, int(h * 0.6)), str(coins))
        s.blit(badge, (icon_size - badge.get_width() // 2, h - badge.get_height() - 1))
    label = rtype.name.title()
    size = max(7, int(h * 0.42))
    text = outlined_text(label, size)
    left = icon_size + (8 if coins else 5)
    room = w - left - 3
    while text.get_width() > room and size > 7:
        size -= 1
        text = outlined_text(label, size)
    s.blit(text, (left, (h - text.get_height()) // 2))
    pygame.draw.rect(s, shade(color, 0.55), s.get_rect(), 1, border_radius=radius)
    return s


# -- ships, market ------------------------------------------------------------------

@functools.lru_cache(maxsize=128)
def ship(capacity, crop, amount, slot, gap):
    """A cargo ship: a wooden hull with one hold per good it can carry."""
    holds_w = capacity * slot + (capacity - 1) * gap
    bow = int(slot * 0.9)
    w, h = holds_w + bow + 6, slot + 6
    s = pygame.Surface((w, h), pygame.SRCALPHA)
    hull = [(0, 2), (holds_w + 4, 2), (w - 1, h // 2 - 1), (holds_w + 4, h - 1), (4, h - 1)]
    pygame.draw.polygon(s, WOOD, hull)
    for i in range(1, 3):
        y = 2 + i * (h - 3) // 3
        pygame.draw.line(s, shade(WOOD, 0.8), (3, y), (holds_w + 4, y))
    pygame.draw.polygon(s, WOOD_DARK, hull, 2)
    for i in range(capacity):
        hold = pygame.Rect(3 + i * (slot + gap), 3, slot, slot)
        pygame.draw.rect(s, shade(WOOD, 0.6), hold, border_radius=3)
        if i < amount and crop is not None:
            s.blit(barrel(crop, slot), hold)
    label = outlined_text(str(capacity), max(8, int(slot * 0.55)))
    s.blit(label, label.get_rect(center=(holds_w + bow // 2 + 2, h // 2)))
    return s


@functools.lru_cache(maxsize=32)
def market_stall(slots, slot, gap):
    w = slots * slot + (slots - 1) * gap + 8
    h = slot + 8
    s = gradient(w, h, (170, 116, 66), (120, 78, 42), 6, 10, 5).copy()
    pygame.draw.rect(s, WOOD_DARK, s.get_rect(), 2, border_radius=6)
    for i in range(slots):
        pygame.draw.rect(s, shade(WOOD, 0.62), (4 + i * (slot + gap), 4, slot, slot), border_radius=3)
    return s


# -- boards -------------------------------------------------------------------------

@functools.lru_cache(maxsize=16)
def island_background(w, h):
    s = gradient(w, h, ISLAND_TOP, ISLAND_BOTTOM, 0, 16, 21).copy()
    pygame.draw.rect(s, (40, 80, 34), s.get_rect(), 1)
    return s


@functools.lru_cache(maxsize=16)
def sea_background(w, h):
    s = gradient(w, h, SEA_TOP, SEA_BOTTOM, 0, 10, 33).copy()
    rng = random.Random(9)
    for _ in range(w * h // 7000):  # a few wave marks
        x, y = rng.randrange(w), rng.randrange(h)
        pygame.draw.arc(s, (88, 140, 184), (x, y, 14, 6), 0.3, 2.8, 1)
    return s


@functools.lru_cache(maxsize=16)
def panel(w, h, top, bottom, alpha=255, radius=8):
    s = gradient(w, h, top, bottom, radius, 8, 2).copy()
    if alpha < 255:
        s.set_alpha(alpha)
    return s
