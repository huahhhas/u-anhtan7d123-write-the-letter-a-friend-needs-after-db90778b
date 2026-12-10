#!/usr/bin/env python3
"""Writes one short, warm letter to a friend after their first crypto mistake."""
import os

LETTER = """Hey,

I heard what happened, and I just wanted to say: breathe. I know that sick feeling in your stomach, the one that has you checking the price at 2am like it might change. I've been there. It doesn't make you stupid. It makes you someone who tried something new and got burned, which is how everyone learns this stuff.

Here's the one thing I wish someone had told me back then: don't chase it. Don't put more money in trying to win the loss back, because that hole only gets deeper. Let it sit. The money's gone, but you don't have to hand it your peace too.

You're not done. You're just someone who paid for a lesson early. I'm here. We'll laugh about this one day.

— Your friend"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)

if __name__ == "__main__":
    main()
