import random
import keyboard

RANDOM_KEYS = [
    *list("abcdefghijklmnopqrstuvwxyz"),
    *list("0123456789"),
    "space",
    "enter",
    "tab",
    "backspace",
    "comma",
    "dot",
    "slash",
    "semicolon",
    "'",
    "[",
    "]",
    "-",
    "=",
    "\\",
    "`",
]

ignore_next = False


def choose_random_key(current):
    dst = random.choice(RANDOM_KEYS)
    while dst == current:
        dst = random.choice(RANDOM_KEYS)
    return dst


def on_key(event):
    global ignore_next

    if event.event_type != "down":
        return

    if event.name == "esc":
        print("Sortie. Le remappage est arrêté.")
        keyboard.unhook_all()
        return

    if ignore_next:
        ignore_next = False
        return

    if random.random() < 0.15:
        dst = choose_random_key(event.name)
        event.suppress = True
        ignore_next = True
        keyboard.send(dst)
        print(f"{event.name} -> {dst}")


if __name__ == "__main__":
    print("Remappage aléatoire de 15 % des touches. Appuie sur ESC pour quitter.")
    keyboard.hook(on_key)
    keyboard.wait()
