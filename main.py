"""Write the entry formula to the harness output directory."""
import os

ENTRY = """\
FACE: Mara Voss, 34. Heart face, wide cheekbones, pointed chin. Amber-hazel wide-set eyes, one eye-width apart; heavy straight brows; short straight nose, round tip; full lower lip, bow upper; warm olive skin, visible pores, thin scar through left brow; dark auburn side-parted hair, low hairline.
STYLE: painterly editorial portrait, gouache over pencil, paper grain; palette burnt sienna, ochre, deep teal, cream; thin warm outlines, no black, matte finish.
LIGHT: key 45 upper-left, warm 3200K; rim behind-right, cool 5600K; low contrast, soft shadows in teal, no blown highlights.
TEMPLATE: {face=Mara Voss}{pose=3/4 turn}{wardrobe=charcoal turtleneck}{camera=85mm chest-up}{scene=studio}{mood=calm}; swap FACE only.
SCENES (same face): 1 diner at rain-night window, teal neon; 2 sunlit market stall, ochre cloth; 3 library dusk, lamp glow.
CHECK: PASS if eye gap = 1 eye-width, brow scar there, pores visible, key upper-left, rim cool, only 4 palette hues, five fingers; FAIL any.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
