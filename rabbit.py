import os
import time

# ANSI colors
ORANGE = "\033[38;5;208m"
GREEN = "\033[92m"
WHITE = "\033[97m"
RESET = "\033[0m"

rabbit = [
    " /) /)",
    "( o.o )",
    "o/づ"
]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def draw_carrot(length):
    rows = ["", "", ""]

    for i in range(length):
        rows[0] += "▒" if i > 3 else " "
        rows[1] += "▓"
        rows[2] += "▒" if i > 3 else " "

    leaves = [
        "  \\|/",
        " --|||",
        "  /|\\"
    ]

    for i in range(3):
        rows[i] += GREEN + leaves[i] + RESET

    return rows


def animate():
    for length in range(35, 0, -1):
        clear()

        print()
        print(WHITE + rabbit[0] + RESET)
        print(WHITE + rabbit[1] + RESET, end=" ")

        carrot = draw_carrot(length)
        print(ORANGE + carrot[0] + RESET)

        print(WHITE + rabbit[2] + RESET, end=" ")
        print(ORANGE + carrot[1] + RESET)

        print(" " * 12 + ORANGE + carrot[2] + RESET)

        print("\n" + "🐰 Nom nom nom..." )

        time.sleep(0.15)

    clear()
    print(WHITE + r"""
       /) /)
      ( ^.^ )
      o/づ
    """ + RESET)
    print(GREEN + "  The rabbit ate everything! 🥕" + RESET)


if __name__ == "__main__":
    try:
        while True:
            animate()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nBye bye, rabbit! 🐰")
