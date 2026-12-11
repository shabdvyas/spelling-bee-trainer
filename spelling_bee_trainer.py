#!/usr/bin/env python3
"""Spelling Bee Trainer - practise spelling with definitions at three levels."""

import argparse
import random

WORDS = {
    "easy": [
        ("apple", "A round fruit with red or green skin."),
        ("happy", "Feeling joyful and pleased."),
        ("school", "A place where children learn."),
        ("friend", "A person you like and trust."),
        ("garden", "A place where flowers and plants grow."),
        ("bridge", "A structure built over a river or road."),
        ("pencil", "A tool used for writing or drawing."),
        ("window", "An opening in a wall that lets in light."),
    ],
    "medium": [
        ("necessary", "Something that is needed or required."),
        ("separate", "To divide into different parts."),
        ("occasion", "A special event or time."),
        ("rhythm", "A regular pattern of sounds or beats."),
        ("embarrass", "To make someone feel shy or ashamed."),
        ("accommodate", "To provide space or make room for someone."),
        ("conscience", "The inner sense of right and wrong."),
        ("millennium", "A period of one thousand years."),
    ],
    "hard": [
        ("mnemonic", "A device that helps you remember something."),
        ("bourgeois", "Relating to the middle class."),
        ("chiaroscuro", "Strong contrast between light and dark in art."),
        ("onomatopoeia", "A word that imitates the sound it describes."),
        ("pharaoh", "A ruler of ancient Egypt."),
        ("souvenir", "An object kept as a reminder of a place."),
        ("liaison", "A link or connection between people."),
        ("entrepreneur", "A person who starts a business, taking risks."),
    ],
}


def run_round(level="easy", num_words=3, demo=False):
    """Run one training round and return (correct, total)."""
    level = level.lower()
    if level not in WORDS:
        level = "easy"
    words = random.sample(WORDS[level], min(num_words, len(WORDS[level])))
    correct = 0
    print(f"\n--- {level.capitalize()} round ({len(words)} words) ---")
    for i, (word, definition) in enumerate(words, 1):
        print(f"\nWord {i}: {definition}")
        if demo:
            # Demo answers the first two correctly and the last one wrong.
            guess = word if i < len(words) else word[:-1] + "x"
            print(f"Your spelling: {guess}")
        else:
            guess = input("Your spelling: ").strip().lower()
        if guess == word:
            print(f"Correct! '{word}' is spelled right.")
            correct += 1
        else:
            print(f"Not quite. The correct spelling is: {word}")
    print(f"\nRound score: {correct}/{len(words)}")
    return correct, len(words)


def demo():
    print("=== Spelling Bee Trainer (demo) ===")
    random.seed(11)
    total_correct, total = 0, 0
    for level in ("easy", "medium"):
        c, t = run_round(level, num_words=3, demo=True)
        total_correct += c
        total += t
    print(f"\nDemo total: {total_correct}/{total}")


def interactive():
    print("=== Spelling Bee Trainer ===")
    print("Levels: easy / medium / hard. Type 'quit' to exit.")
    while True:
        level = input("\nLevel (or 'quit'): ").strip().lower()
        if level in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        if level not in WORDS:
            print("Please choose easy, medium or hard.")
            continue
        run_round(level, num_words=3)


def main():
    parser = argparse.ArgumentParser(description="Practise spelling like a spelling bee.")
    parser.add_argument("--level", default="easy", help="easy, medium or hard")
    parser.add_argument("--demo", action="store_true", help="run a non-interactive demo")
    args = parser.parse_args()
    if args.demo:
        demo()
    else:
        run_round(args.level, num_words=3)


if __name__ == "__main__":
    main()
