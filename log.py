#!/usr/bin/env python3
"""Write one timestamped file of randomly assembled text to ./logs."""

from datetime import datetime, timezone
from pathlib import Path
import random


WORDS = """
amber anchor apple autumn badge bamboo beacon breeze brook cabin candle canyon
canvas cedar circle cloud copper coral creek crystal dawn desert drawer echo
ember feather field fir forest fountain garden gentle glass golden harbor hazel
hill honey island ivory jade kettle lantern lemon lilac linen meadow melody
midnight mineral mirror mist moon moss mountain mustard needle nickel ocean olive
orange orchard paper pebble pepper petal piano pine planet plum pocket poem
pond prairie puzzle quartz quiet rabbit rainbow river rocket saffron sail sand
shadow silver skylight snow solar sparrow spring star stone summer thimble thunder
timber tower trail tulip velvet violet walnut water willow window winter wooden
yellow zephyr breeze bright calm clever distant eager fresh friendly green hidden
kind little lively lucky mellow noble open patient quick rare sleepy soft sunny
tiny vivid warm wandering young
""".split()


def make_text(rng: random.Random) -> str:
    word_count = rng.randint(10, 500)
    words = [rng.choice(WORDS) for _ in range(word_count)]
    words[0] = words[0].capitalize()

    # Add occasional punctuation while keeping the requested word count intact.
    for index in range(8, word_count - 1, rng.randint(8, 16)):
        words[index] += rng.choice((",", ";", "."))
    words[-1] += "."
    return " ".join(words) + "\n"


def main() -> None:
    output_dir = Path(__file__).resolve().parent / "logs"
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    output_path = output_dir / f"log-{timestamp}.txt"
    rng = random.SystemRandom()
    text = make_text(rng)
    output_path.write_text(text, encoding="utf-8")
    print(f"Created {output_path} ({len(text.split())} words)")


if __name__ == "__main__":
    main()
