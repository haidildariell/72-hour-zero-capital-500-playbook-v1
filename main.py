"""72-Hour Zero-Capital $500 Playbook entry generator.

Writes the playbook entry text to /output/entry.txt exactly as specified,
with no trailing newline. Standard library only, no network access.
"""

import os

ENTRY_TEXT = (
    "72H $0->$500 PLAYBOOK\n"
    "H0-4: X search + Indie Hackers feedback. Buyer: SaaS founder, hero "
    "confuses buyers. Free before/after hero fix via AI assistant. $0 "
    "sample. Reply: 'Rebuilt your hero in 20 min, screenshot attached, "
    "free to keep.'\n"
    "H4-12: DM 30 founders on X. Same buyer, hero loses signups. Hero "
    "rewrite + signup-button fix in 24h. $150. DM: 'Hero says [X], button "
    "says [Y]. Rewrote it in 20 min (screenshot). $150, 24h, pay only if "
    "you ship it. Want it?'\n"
    "H12-36: First 2 buyers pay $150 each via Stripe link on delivery. "
    "Ship hero rewrite + button fix in 24h. $300.\n"
    "H36-60: Same DM to Shopify owners with abandoned carts. Checkout "
    "fix. $200, pay on delivery. 1 buyer.\n"
    "H60-72: Collect $150+$150+$200=$500 via Stripe. DM each buyer: "
    "'Link sent. Reply with 1 founder friend whose hero needs the same "
    "fix.' Get testimonial. No audience, no blog, no course."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Return text unchanged when its length is within the 1-1000 gate."""
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry length %d outside 1-1000" % len(text))
    return text


def write_entry_file(text, path):
    """Write text to path exactly, creating the parent dir if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    text = validate_entry(ENTRY_TEXT)
    write_entry_file(text, OUTPUT_PATH)
    print("Wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
