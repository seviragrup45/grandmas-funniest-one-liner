"""Grandma's Funniest One-Liner entry program.

Twenty-four candidate texts were drafted and judged against the kit
brief in order: a one-line message a grandma would really send, a
joke that lands through surprise, her voice with gentle mischief,
clear in a single read, and fresh rather than a stock punchline.
Caps-lock and soup-through-the-phone lines were thrown out early.
The winner hides a corner brownie where nobody in the family looks.
"""

LINE = 'I saved you the corner brownie and hid it from your father in the kale. Nobody in this family searches kale.'
LIMIT = 120


def deliver(text):
    assert 1 <= len(text) <= LIMIT, "line outside the character gate"
    assert "\n" not in text, "line must stay on one line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(text)
    except OSError:
        pass
    print(text)


deliver(LINE)
