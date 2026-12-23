"""3D Shorts "Tosbi Saklanıyor" seslendirmesi: shorts3d/saklambac/ses/."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lines import V
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shorts3d', 'saklambac')
PERDE = 'asetrate=44100*1.19,aresample=44100,atempo=0.92'
L = [
 ("s1_pofi", "pofi", "[playful, counting slowly, eyes closed] Biiir… ikiii… üüüç… dööört… beeeş…"),
 ("s2_pofi", "pofi", "[excited, shouting] …on! Önüm, arkam, sağım, solum sobe! Geliyorum!"),
 ("s3_pofi", "pofi", "[surprised, then laughing] Tosbiii! Sen daha bir adım bile gitmemişsin!"),
 ("s4_tosbi", "tosbi", "[muffled, from inside a shell, proud, calm] Saklandım bile."),
 ("s5_tosbi", "tosbi", "[muffled giggle from inside a shell] Hı hı hı hı…"),
 ("s5_pofi", "pofi", "[giggling, to the audience] Sence Tosbi iyi saklandı mı?"),
]
def yap(s):
    a, kim, m = s
    ham, son = f"{KOK}/ses_ham/{a}.mp3", f"{KOK}/ses/{a}.mp3"
    if not os.path.exists(ham):
        subprocess.run(["python3", os.path.join(os.path.dirname(__file__), "tts.py"), ham, V[kim], m], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ham, "-af", PERDE, son], check=True)
    print(a)
with ThreadPoolExecutor(2) as ex:
    list(ex.map(yap, L))
