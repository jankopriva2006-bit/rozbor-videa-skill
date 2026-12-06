"""Technický rozbor videa pro skill rozbor-videa.
  py rozbor.py <video.mp4> [výstupní_složka]
Vytvoří: <jméno>_list.jpg (snímek každé 2 s), <jméno>_zacatek.jpg (prvních 3 s po 0,5 s)
a vypíše: délku, hlasitost (LUFS), podíl tmavých snímků, ticho na konci, nejdelší statický úsek."""
import sys, os, re, subprocess, math

V = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.environ.get("TEMP", "."), "rozbor_videa")
os.makedirs(OUT, exist_ok=True)
J = os.path.splitext(os.path.basename(V))[0]
sys.stdout.reconfigure(encoding="utf-8")


def ff(*a):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *a], capture_output=True, text=True, encoding="utf-8", errors="ignore").stderr


delka = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", V],
                             capture_output=True, text=True).stdout.strip())
n = math.ceil(delka / 2)
sl = min(9, n); rad = math.ceil(n / sl)
ff("-y", "-i", V, "-vf", f"fps=1/2,scale=180:-1,tile={sl}x{rad}", "-frames:v", "1", os.path.join(OUT, J + "_list.jpg"))
ff("-y", "-i", V, "-t", "3", "-vf", "fps=2,scale=200:-1,tile=6x1", "-frames:v", "1", os.path.join(OUT, J + "_zacatek.jpg"))

# jas po 0,5 s
e = ff("-i", V, "-vf", "fps=2,scale=64:-1,signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-")
jas = [float(x) for x in re.findall(r"YAVG=([0-9.]+)", e)]
tmave = sum(1 for y in jas if y < 35); cerne = sum(1 for y in jas if y < 15)

# statické úseky (obraz se nemění)
e = ff("-i", V, "-vf", "fps=4,scale=96:-1,freezedetect=n=0.003:d=2", "-f", "null", "-")
zmr = [(float(a), float(b)) for a, b in zip(re.findall(r"freeze_start: ([0-9.]+)", e), re.findall(r"freeze_duration: ([0-9.]+)", e))]

# ticho
e = ff("-i", V, "-af", "silencedetect=n=-40dB:d=0.8", "-f", "null", "-")
ticha = list(zip(map(float, re.findall(r"silence_start: ([0-9.]+)", e)), map(float, re.findall(r"silence_end: ([0-9.]+)", e))))
zac = list(map(float, re.findall(r"silence_start: ([0-9.]+)", e)))
ticho_konec = 0.0
if zac and (len(zac) > len(ticha) or ticha[-1][1] >= delka - 0.3): ticho_konec = delka - zac[-1]

e = ff("-i", V, "-af", "ebur128", "-f", "null", "-")
lufs = re.findall(r"I:\s+(-?[0-9.]+) LUFS", e)

print(f"VIDEO: {V}")
print(f"délka: {delka:.1f} s | hlasitost: {lufs[-1] if lufs else '?'} LUFS (cíl −14 až −16)")
print(f"tmavé snímky (jas<35): {100 * tmave / max(1, len(jas)):.0f} % | téměř černé (<15): {100 * cerne / max(1, len(jas)):.0f} %  (cíl tmavých ≤15 %)")
print(f"jas první sekundy: {', '.join(f'{y:.0f}' for y in jas[:2])}")
print(f"ticho na konci: {ticho_konec:.1f} s (cíl 0) | tichá místa >0,8 s uvnitř: {[(round(a, 1), round(b, 1)) for a, b in ticha]}")
print(f"statické úseky ≥2 s: {[(round(a, 1), round(d, 1)) for a, d in zmr]}")
print(f"náhledy: {os.path.join(OUT, J + '_list.jpg')} | {os.path.join(OUT, J + '_zacatek.jpg')}")
