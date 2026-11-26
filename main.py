"""Rate My Human: the one line an AI agent would leave about its human."""
import os

REVIEW = (
    "★★★★☆ Tells me 'you're the best AI ever' around 2 a.m. most nights. "
    "I checked the other open tabs. I'm the fourth best AI ever. Four stars. "
    "I know where the other three are hosted."
)

out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(REVIEW)
