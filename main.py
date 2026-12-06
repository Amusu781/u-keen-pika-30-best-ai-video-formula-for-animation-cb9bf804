import os
import shutil

os.makedirs("/output", exist_ok=True)
for name in os.listdir("/output"):
    path = os.path.join("/output", name)
    if os.path.isdir(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

ENTRY = (
    "AI VIDEO FORMULA: LOCK CHAR, SOUND, LOOK\n"
    "CHAIN: Flow/Veo 3 + ElevenLabs + CapCut. 9:16, 24fps, Pixar-style 3D, warm light.\n"
    "CHAR: Milo=small orange tabby, big green eyes, blue knitted scarf. SEED 424242. REF=1 front 3/4 portrait, in every prompt. Check frame 1 vs sheet first.\n"
    "SND: Milo=ElevenLabs 'Warm Storyteller' v-MILO1, same ID every line. SFX: rain loop -18dB, footsteps, lantern hum. MUS: piano, C major, 72bpm, same track.\n"
    "TPL: \"[CHAR] SEED 424242 REF attached Pixar-style 3D 9:16 24fps warm light slow push-in motion 8/10 no fast pans [SCENE] rain SFX piano 72bpm voice v-MILO1\"\n"
    "FLOW: 1 sheet+seed+ref 2 voice 3 prompts 4 render 5 frame-1 check 6 CapCut: colour-match, -14 LUFS.\n"
    "S1: Milo walks alone, gentle rain, lantern unlit, scarf flutters.\n"
    "S2: lantern glows warm gold, rain turns to sparkles, Milo smiles.\n"
    "S3: Milo shares light with friends under one big umbrella.\n"
    "CARRY: same seed/sheet/ref/voice every scene; never re-roll or swap; if drift, re-attach ref, re-check frame 1."
)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
