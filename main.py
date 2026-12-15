import os

ENTRY = (
    "LOCKED SPEC SHEET \u2014 copy, swap the character block, run. "
    "FACE LOCK: Mara Voss, 34, oval face, eyes 1.2 eye-widths apart, green #3E7C59, "
    "straight nose, scar through left brow, freckles over nose, matte skin, "
    "copper bob #B45A32 to jaw, centre part, silver hoop left ear only, "
    "mustard coat #D9A441. Ref sheet front/3-4/profile+6 expressions; "
    "seed 421337, face weight 0.85, style weight 0.6. "
    "STYLE+LIGHT LOCK: photoreal 85mm f/2.8, 4:5, CFG 6.5, 30 steps, key soft left 5600K, "
    "rim right at 1:3, low contrast, fine grain. "
    "TEMPLATE: '[Mara block], {scene=rainy tram stop, dawn}, "
    "{pose=standing, cup in both hands}, {wardrobe=mustard coat, wet hem}, "
    "{camera=eye-level medium}, negative: face morph, hair change, extra fingers, text'. "
    "SCENES, same lock: 1 tram stop dawn; 2 bakery, flour on sleeve, laughing; "
    "3 rooftop dusk, wind in bob. "
    "CHECKLIST pass/fail: scar+earring side same, eye shape unchanged, coat hex within 5%, "
    "key still from left, hands 5 fingers, grain even; fail = regen that scene, seed +1."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
