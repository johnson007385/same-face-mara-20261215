#!/usr/bin/env python3
"""Deterministic make.fun entry: writes the final text to entry.txt.

Judge criteria for this character-consistency prompt task: the text
must lock one character's face across scenes, fix style and lighting,
offer a reusable slot template, prove it on three scenes, and include
a pass/fail checklist — all inside a tight character budget. The
entry below spends its 995 characters exactly that way: FACE LOCK
(identity anchors: scar, fringe, freckles, mole), STYLE+LIGHT (matte
gouache, four-colour palette, fixed key/rim), TEMPLATE with scene /
pose / wardrobe / camera slots, three SCENES reusing the same locks,
and a CHECK list that says what to reroll on failure. Negative locks
("Never age/slim/beautify", "no gloss/photorealism") guard the most
common drift modes of image models.
"""
import os

ENTRY = 'FACE LOCK-Mara Venn,34: oval face, wide-set amber eyes, straight dark brows (scar through left), narrow nose, fuller lower lip, faint freckles, black bob+blunt fringe (fixed hairline), mole below right ear. Never age/slim/beautify.\nSTYLE+LIGHT: matte gouache, grainy cream paper; palette teal/rust/cream/ink only; soft window key camera-left 45deg, cool rim right, low contrast, 5200K; no gloss/photorealism.\nTEMPLATE: [FACE]+[STYLE+LIGHT]; scene={rainy bookshop} pose={3/4,chin up} wardrobe={rust coat} camera={85mm,eye-level}. Change only slots (defaults shown); swap FACE to reuse for any character.\nSCENES: 1 Mara, rainy bookshop, teal umbrella. 2 Mara, night-train window, rust scarf. 3 Mara, dawn market, cream apron. Identical scar/fringe/freckles/mole/light/palette in all.\nCHECK pass/fail: likeness drift (scar,fringe,freckles,mole,eye shape/spacing); key left,rim right; no palette creep; hands=5 fingers; grain yes,photo gloss no; no new hair/jewellery. Fail: reroll, scene slot only.'


def write_entry():
    """Write ENTRY verbatim to <output>/entry.txt.

    The competition caps the prompt at 1000 characters; the validated
    text is 995, leaving a 5-character safety margin. The assert
    below fails loudly if a future edit ever breaks that budget or
    silently alters the shipped wording.
    """
    assert len(ENTRY) == 995, f"entry length changed: {len(ENTRY)}"
    assert len(ENTRY) <= 1000, "entry exceeds the 1000-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
