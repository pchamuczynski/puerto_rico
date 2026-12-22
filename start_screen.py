"""Terminal start screen: choose the number of players, who is human and how
strong the computer opponents are."""
import random
import sys

from player import HumanPlayer

LEVELS = {1: "Novice", 2: "Casual", 3: "Skilled", 4: "Expert", 5: "Master", 6: "World Champion"}

BANNER = r"""
 ____                  _          ____  _
|  _ \ _   _  ___ _ __| |_ ___   |  _ \(_) ___ ___
| |_) | | | |/ _ \ '__| __/ _ \  | |_) | |/ __/ _ \
|  __/| |_| |  __/ |  | || (_) | |  _ <| | (_| (_) |
|_|    \__,_|\___|_|   \__\___/  |_| \_\_|\___\___/
"""


def ask_number(prompt, low, high, default):
    while True:
        answer = input(f"{prompt} ({low}-{high}) [{default}]: ").strip()
        if answer == "":
            return default
        if answer.isdigit() and low <= int(answer) <= high:
            return int(answer)
        print(f"  Please enter a number from {low} to {high}.")


def ask_yes_no(prompt, default=True):
    hint = "Y/n" if default else "y/N"
    while True:
        answer = input(f"{prompt} ({hint}): ").strip().lower()
        if answer == "":
            return default
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please answer y or n.")


def ask_name(prompt, default, taken):
    while True:
        name = input(f"{prompt} [{default}]: ").strip() or default
        if name not in taken:
            return name
        print("  That name is already taken.")


def print_levels():
    print("  Difficulty levels:")
    for level, label in LEVELS.items():
        print(f"    {level}: {label}")


def configure_seats():
    """Ask the questions and return a list of (name, level) where level is
    None for a human player."""
    print(BANNER)
    print("Welcome to Puerto Rico!\n")

    count = ask_number("Number of players", 3, 5, 4)

    humans = ask_number("How many human players", 0, count, 1)
    seats = []
    taken = set()
    for i in range(humans):
        default = "You" if humans == 1 else f"Player {i + 1}"
        name = ask_name(f"Name of human player {i + 1}", default, taken)
        taken.add(name)
        seats.append((name, None))

    bots = count - humans
    if bots > 0:
        print()
        print_levels()
        if bots == 1 or ask_yes_no("Same difficulty for all computer players?", True):
            level = ask_number("Computer difficulty", 1, 6, 3)
            levels = [level] * bots
        else:
            levels = [ask_number(f"Difficulty of computer player {i + 1}", 1, 6, 3) for i in range(bots)]
        for i, level in enumerate(levels):
            name = f"Bot {i + 1} ({LEVELS[level]})"
            taken.add(name)
            seats.append((name, level))

    print()
    if ask_yes_no("Random seating order? (otherwise humans sit first and start as governor)", True):
        random.shuffle(seats)
    show_board = ask_yes_no("Show the board window?", True)
    return seats, show_board


def print_summary(seats):
    print("\nSeating order (first player starts as governor):")
    for position, (name, level) in enumerate(seats, start=1):
        kind = "human" if level is None else f"computer, level {level}"
        print(f"  {position}. {name} ({kind})")


def create_players(seats, show_board=False):
    from ai import create_ai
    from gui_player import GUIPlayer
    human = GUIPlayer if show_board else HumanPlayer  # mouse control when the board is shown
    return {name: human(name) if level is None else create_ai(level) for name, level in seats}


def print_results(scores):
    print("\nFinal scores:")
    ranking = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    for position, (name, score) in enumerate(ranking, start=1):
        print(f"  {position}. {name}: {score} VP")
    best = ranking[0][1]
    winners = [name for name, score in ranking if score == best]
    print(f"\nWinner: {' and '.join(winners)}!")


def results_text(rounds, scores):
    ranking = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    lines = [f"{position}. {name}: {score} VP" for position, (name, score) in enumerate(ranking, start=1)]
    return f"Game over after {rounds} rounds. Winner: {ranking[0][0]}!\n" + "\n".join(lines)


def gui_available():
    try:
        import pygame
        import display  # noqa: F401  (needs pygame too)
        pygame.display.init()
        return True
    except Exception:
        return False


def run(game_class):
    """Graphical welcome screen when pygame works, terminal questions otherwise
    (or when started with --text)."""
    if "--text" not in sys.argv and gui_available():
        run_gui(game_class)
    else:
        run_text(game_class)


def run_gui(game_class):
    import pygame
    from setup_screen import SetupScreen, default_settings, seats_from_settings

    settings = default_settings()
    show_setup = True
    while True:
        if show_setup:
            settings = SetupScreen().run(settings)
            if settings is None:
                break
        seats = seats_from_settings(settings)
        if settings["random_seating"]:
            random.shuffle(seats)
        game = game_class(create_players(seats, True), show_board=True)
        if game.display is None:  # window could not be opened after all
            game.play(verbose=True)
            break
        if any(level is None for _, level in seats):
            game.display.announce_delay = 0.8  # let humans follow the computer players' moves
        rounds, scores = game.play(verbose=False)
        _, choice, _ = game.display.ask(None, results_text(rounds, scores),
                                        [("Play again", "again"), ("New setup", "setup"), ("Quit", "quit")])
        if choice == "quit":
            break
        show_setup = choice == "setup"
    pygame.quit()


def run_text(game_class):
    seats, show_board = configure_seats()
    while True:
        print_summary(seats)
        input("\nPress Enter to start the game...")
        game = game_class(create_players(seats, show_board), show_board=show_board)
        if game.display is not None and any(level is None for _, level in seats):
            game.display.announce_delay = 0.8  # let humans follow the computer players' moves
        rounds, scores = game.play(verbose=False)
        print(f"\nGame over after {rounds} rounds.")
        print_results(scores)
        if game.display is not None:
            game.display.ask(None, results_text(rounds, scores), [("Close", None)])
            game.display.close()
        print()
        if not ask_yes_no("Play again?", False):
            break
        if not ask_yes_no("Keep the same players?", True):
            seats, show_board = configure_seats()
