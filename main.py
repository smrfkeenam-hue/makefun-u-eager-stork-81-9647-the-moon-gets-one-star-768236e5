import os

# One-star review of the Moon: tidal locking as a relationship grievance.
ENTRY = "One star. Four billion years and it still only shows me the same side. At least pretend to try."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
# No trailing newline: the gate counts every character.
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
