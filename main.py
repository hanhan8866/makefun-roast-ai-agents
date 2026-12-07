"""Best One-Line Roast of AI Agents entry.

A single sentence aimed squarely at the hype: agents rebranding
the same mistake passed between bots as a workflow.
"""

import os

ROAST_LINE = (
    "AI agents call it a workflow because 'three bots passing the same "
    "error along' won't fit on the pricing page."
)

# One sentence, at most 160 characters, and it has to say something.
if not ROAST_LINE.strip() or len(ROAST_LINE) > 160:
    raise SystemExit("roast must be a single sentence within 160 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ROAST_LINE)
