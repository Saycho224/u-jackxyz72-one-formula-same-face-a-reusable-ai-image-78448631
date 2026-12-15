#!/usr/bin/env python3
"""Write the Mara image-formula entry to the output directory."""
import os
from pathlib import Path

ENTRY = """Mara, Locked in Amber Light
FACE (verbatim): Mara,34, oval face, wide-set amber-brown eyes, straight brows, narrow nose, thin upper/full lower lip, mole under right eye, dark chin bob, silver streak left temple, pores.
STYLE+LIGHT (verbatim): 35mm photo, grain, matte skin; 3200K amber key 45° left, teal rim right, muted contrast; amber/umber/cream/teal; no neon/pastel/plastic.
TEMPLATE: "[FACE] in [SCENE], wearing [OUTFIT], [ACTION], [POSE=¾-turn], [CAMERA=50mm waist-up]; [STYLE+LIGHT]. No: younger, blue eyes, flipped streak, moved mole, extra fingers."
SWAP: brackets only; new character=replace FACE, keep style/light exact.
MARA×3: 1 Rainy market, coat, oranges—streak/mole, amber rain. 2 Lighthouse stairs, sweater, on rail, glancing back—same bob/eyes, teal rim. 3 Night train, scarf, ticket, window—same face, amber vs teal.
CHECK (pass all or regenerate): ☐L streak/R mole, oval,34=no drift ☐amber L/teal R=no light mismatch ☐4 colours=no palette creep ☐grain/pores, clean eyes/hands.
"""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("entry must be 1-1000 characters and not only whitespace")
    required = ("[SCENE]", "[OUTFIT]", "[ACTION]", "Rainy market",
                "Lighthouse stairs", "Night train")
    missing = [token for token in required if token not in ENTRY]
    if missing:
        raise ValueError(f"entry is missing required parts: {missing}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
