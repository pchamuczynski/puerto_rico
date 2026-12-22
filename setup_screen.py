"""Graphical welcome screen (pygame): choose the number of players, who is
human (and their names), each computer player's difficulty and the seating."""
import pygame

import graphics as gfx

from display import (window_size, BLACK, WHITE, HIGHLIGHT, HOVER, PANEL_COLOR,
                     BUTTON_COLOR, CITY_BOARD_COLOR, PLAYER_BOARD_COLOR)

LEVELS = {1: "Novice", 2: "Casual", 3: "Skilled", 4: "Expert", 5: "Master", 6: "World Champion"}
LEVEL_HINTS = {
    1: "Mostly random moves - good for learning the rules.",
    2: "Reasonable moves, but blunders often.",
    3: "Solid, consistent strategy.",
    4: "Looks ahead: simulates the rest of the round for every role.",
    5: "Simulates hundreds of possible futures for every role (thinks ~3 s per role).",
    6: "Like Master, but thinks ~10 s per role: several times more simulations.",
}
MAX_NAME = 16


def default_settings():
    return {
        "count": 4,
        "seats": [{"human": i == 0, "name": "You" if i == 0 else f"Player {i + 1}", "level": 3} for i in range(5)],
        "random_seating": True,
    }


class SetupScreen:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(window_size())
        pygame.display.set_caption("Puerto Rico")
        self.width, self.height = self.screen.get_size()
        self.fonts = {}
        self.editing = None  # index of the seat whose name is being typed
        self.error = ""

    def font(self, size, bold=False):
        key = (size, bold)
        if key not in self.fonts:
            self.fonts[key] = pygame.font.SysFont("Arial", size, bold=bold)
        return self.fonts[key]

    # -- widgets ---------------------------------------------------------------

    def text(self, text, x, y, size=20, color=WHITE, bold=False, center=False):
        surface = self.font(size, bold).render(text, True, color)
        rect = surface.get_rect()
        if center:
            rect.midtop = (x, y)
        else:
            rect.topleft = (x, y)
        self.screen.blit(surface, rect)
        return rect

    def button(self, label, x, y, action, selected=False, width=None, size=18, hint=None):
        surface = self.font(size, True).render(label, True, BLACK)
        rect = pygame.Rect(x, y, width or surface.get_width() + 24, surface.get_height() + 14)
        hover = rect.collidepoint(self.mouse)
        pygame.draw.rect(self.screen, HIGHLIGHT if selected else BUTTON_COLOR, rect, border_radius=6)
        if hover:
            pygame.draw.rect(self.screen, HOVER, rect, 3, border_radius=6)
            if hint:
                self.hint = hint
        self.screen.blit(surface, surface.get_rect(center=rect.center))
        self.clickables.append((rect, action))
        return rect

    # -- screen ----------------------------------------------------------------

    def draw(self, settings):
        self.clickables = []
        self.mouse = pygame.mouse.get_pos()
        self.hint = None
        self.screen.blit(gfx.sea_background(self.width, self.height), (0, 0))

        center = self.width // 2
        bots = any(not settings["seats"][i]["human"] for i in range(settings["count"]))
        # on small screens (e.g. 1366x768 with 5 players) everything is packed tighter
        title_size, step, gap = 56, 60, 24
        def needed():
            return (title_size + 52 + gap + 64 + 28 + settings["count"] * step + (step if bots else 0)
                    + step + 10 + 56 + 70)
        if needed() > self.height * 0.97:
            title_size, step, gap = 36, 50, 12
        y = int(self.height * (0.05 if gap == 24 else 0.015))
        y = self.text("PUERTO RICO", center, y, title_size, WHITE, True, center=True).bottom + 4
        y = self.text("Choose the players and press Start", center, y, 20, WHITE, center=True).bottom + gap

        panel = pygame.Rect(center - 520, y, 1040, max(int(self.height * 0.95) - y, needed() - (y - 0)))
        panel.height = min(panel.height, self.height - y - 4)
        panel.width = min(panel.width, self.width - 40)
        panel.centerx = center
        pygame.draw.rect(self.screen, PANEL_COLOR, panel, border_radius=12)
        left = panel.left + 30
        y = panel.top + 24

        # number of players
        self.text("Number of players:", left, y + 6, 22, HIGHLIGHT, True)
        x = left + 230
        for count in (3, 4, 5):
            x = self.button(str(count), x, y, ("count", count), settings["count"] == count, width=56).right + 10
        y += 64

        # one row per seat
        self.text("Seat", left, y, 16, WHITE, True)
        self.text("Player", left + 90, y, 16, WHITE, True)
        self.text("Name / difficulty", left + 300, y, 16, WHITE, True)
        y += 28
        for index in range(settings["count"]):
            seat = settings["seats"][index]
            row = pygame.Rect(left - 10, y - 6, panel.width - 40, 52)
            self.screen.blit(gfx.gradient(row.width, row.height, gfx.ISLAND_TOP, gfx.ISLAND_BOTTOM, 8, 12, index), row)
            self.text(str(index + 1), left + 10, y + 8, 22, WHITE, True)
            x = left + 90
            x = self.button("Human", x, y, ("human", index, True), seat["human"], width=90).right + 8
            self.button("Computer", x, y, ("human", index, False), not seat["human"], width=110)
            x = left + 300
            if seat["human"]:
                field = pygame.Rect(x, y, 260, 40)
                editing = self.editing == index
                pygame.draw.rect(self.screen, WHITE, field, border_radius=6)
                pygame.draw.rect(self.screen, HOVER if editing else BLACK, field, 3 if editing else 1, border_radius=6)
                cursor = "|" if editing and pygame.time.get_ticks() // 500 % 2 == 0 else ""
                self.text(seat["name"] + cursor, field.left + 10, field.top + 8, 20, BLACK)
                self.clickables.append((field, ("edit", index)))
                if not editing:
                    self.text("click to change the name", field.right + 12, field.top + 10, 15, WHITE)
            else:
                for level, label in LEVELS.items():
                    x = self.button(f"{level} {label}", x, y, ("level", index, level), seat["level"] == level,
                                    size=16, hint=f"Level {level} ({label}): {LEVEL_HINTS[level]}").right + 6
            y += step

        # convenience: all computer players at once
        if bots:
            y += 4
            self.text("All computer players:", left, y + 8, 18, WHITE, True)
            x = left + 230
            for level, label in LEVELS.items():
                x = self.button(f"{level} {label}", x, y, ("all_levels", level), size=16,
                                hint=f"Level {level} ({label}): {LEVEL_HINTS[level]}").right + 6
            y += step

        # seating
        self.text("Seating order:", left, y + 8, 22, HIGHLIGHT, True)
        x = left + 230
        x = self.button("Random", x, y, ("random", True), settings["random_seating"],
                        hint="Players are seated in random order.").right + 10
        self.button("As listed", x, y, ("random", False), not settings["random_seating"],
                    hint="Seat 1 starts as governor and picks the first role.")
        y += step + 10

        if self.hint:
            self.text(self.hint, left, y, 17, WHITE)
        if self.error:
            self.text(self.error, left, y + 26, 18, HOVER, True)

        bottom = max(panel.bottom - 70, y + 52)
        start = self.button("Start game", center - 190, bottom, ("start",), True, width=180, size=22)
        self.button("Quit", start.right + 20, bottom, ("quit",), width=160, size=22)
        pygame.display.flip()

    def validate(self, settings):
        names = [s["name"].strip() for s in settings["seats"][:settings["count"]] if s["human"]]
        if any(not name for name in names):
            return "Every human player needs a name."
        if len(set(names)) != len(names):
            return "Human players need different names."
        if any(name.startswith("Bot ") for name in names):
            return "Names starting with 'Bot ' are reserved for computer players."
        return ""

    def apply(self, settings, action):
        kind = action[0]
        self.editing = None
        if kind == "count":
            settings["count"] = action[1]
        elif kind == "human":
            settings["seats"][action[1]]["human"] = action[2]
            if action[2]:
                self.editing = action[1]
        elif kind == "level":
            settings["seats"][action[1]]["level"] = action[2]
        elif kind == "all_levels":
            for seat in settings["seats"]:
                seat["level"] = action[1]
        elif kind == "random":
            settings["random_seating"] = action[1]
        elif kind == "edit":
            self.editing = action[1]
        elif kind == "start":
            self.error = self.validate(settings)
            return None if self.error else "start"
        elif kind == "quit":
            return "quit"
        return None

    def run(self, settings):
        """Show the screen; returns the settings, or None if the user quits."""
        clock = pygame.time.Clock()
        while True:
            self.draw(settings)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for rect, action in reversed(self.clickables):
                        if rect.collidepoint(event.pos):
                            result = self.apply(settings, action)
                            if result == "start":
                                return settings
                            if result == "quit":
                                return None
                            break
                    else:
                        self.editing = None
                elif event.type == pygame.KEYDOWN and self.editing is not None:
                    seat = settings["seats"][self.editing]
                    if event.key == pygame.K_BACKSPACE:
                        seat["name"] = seat["name"][:-1]
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_ESCAPE, pygame.K_TAB):
                        self.editing = None
                elif event.type == pygame.TEXTINPUT and self.editing is not None:
                    seat = settings["seats"][self.editing]
                    seat["name"] = (seat["name"] + event.text)[:MAX_NAME]
            clock.tick(30)


def seats_from_settings(settings):
    """[(name, level or None for humans)] in the order chosen on the screen."""
    seats = []
    bot = 0
    for seat in settings["seats"][:settings["count"]]:
        if seat["human"]:
            seats.append((seat["name"].strip(), None))
        else:
            bot += 1
            seats.append((f"Bot {bot} ({LEVELS[seat['level']]})", seat["level"]))
    return seats
