import os

ENTRY_PARTS = [
    "Tools: Midjourney v7, Kling 2.1, ElevenLabs, Suno, CapCut.\n",
    "Character lock: sheet, front/side/back, 6 expressions, of Milo, ",
    "tiny ginger tabby, emerald eyes, cobalt hand-knit scarf; ",
    "hero milo_ref.png. ",
    'Template: "[scene] + Milo description, ',
    "soft warm Pixar-style 3D lighting ",
    "--cref milo_ref.png --cw 100 --seed 4217 --ar 9:16\". ",
    "Reject scarf/eye drift.\n",
    "Quality lock: animate approved stills only, 5s each, ",
    "1080x1920, 24fps, motion 0.35, 10% push-in, ",
    "no in-scene cuts; negative: extra limbs, ",
    "morphing face, text. ",
    "Last frame of one scene = first frame of next.\n",
    "Sound lock: ElevenLabs voice ID fixed, ",
    "reuse same Milo meow sample; ",
    "one rain loop at -18dB throughout; ",
    "one Suno piano motif, 72 BPM, D major, ",
    "ducked -6dB under meows.\n",
    "Scenes: S1, gentle rain, Milo walks solo ",
    "past a dark paper lantern. ",
    "S2, lantern ignites amber; ",
    "droplets become sparkles as he looks up. ",
    "S3, friends crowd beneath one large umbrella, ",
    "faces lit by lantern glow. ",
    "Check scarf, eyes, seed, voice, rain match; ",
    "export H.264.",
]

ENTRY = "".join(ENTRY_PARTS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()


