#!/usr/bin/env python3
"""The 3 A.M. Florist — a shop-window poster for a florist that only
opens in the middle of the night, for apologies that cannot wait
until morning. Writes the poster text to /output/entry.txt (UTF-8).
"""

ENTRY = """THE 3 A.M. FLORIST
Open 11 p.m.–5 a.m. Closed all day, on purpose.

Our buckets are labelled by situation, not flower:

SORRY I FORGOT YOUR BIRTHDAY — $9
  marigolds. The card never says "belated."
YOU JUST GOT HOME FROM HOSPITAL — $7
  nothing scented. You've had enough rooms.
I SHOULD HAVE CALLED MY MOTHER — $11
  she gets the good roses. She already knows.
SORRY I SAID IT IN THE GROUP CHAT — $14
  big enough for the whole chat to see.

The Before-She-Wakes Bouquet: $18
On her step before 6 a.m. Card copied in your
handwriting, shaky bits and all, and stamped
with the minute you walked in. 3:42 a.m. says
what "sorry" alone can't. No logo.

Last Tuesday at 3:42, a man in pyjama bottoms
and one shoe bought the birthday bucket for his
wife upstairs. Marigolds in the milk jug,
kettle on, him acting innocent. She rang at
6:03: "The 3:42 stamp gave him away. Tell
him thank you. He can stop whistling."

We close at five. Sorry shouldn't wait till nine."""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"{len(ENTRY)} characters")
    print(ENTRY)


if __name__ == "__main__":
    main()
