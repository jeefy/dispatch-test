#!/usr/bin/env python3
"""Print one random engineering fortune."""

import random

FORTUNES = [
    "It works on my machine — ship the machine.",
    "There are only two hard things: cache invalidation and naming things.",
    "The bug is always in the last place you look, so look there first.",
    "Weeks of coding can save you hours of planning.",
    "A deploy on Friday is a story on Monday.",
    "If it hurts, do it more often.",
    "Premature optimization is the root of all evil.",
    "The best code is the code you never had to write.",
]


def main() -> None:
    print(random.choice(FORTUNES))


if __name__ == "__main__":
    main()
