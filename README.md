# rozbor-videa – Claude skill pro rozbor vlastních videí

Skill pro [Claude Code](https://claude.com/claude-code). Po každém zveřejněném videu (TikTok, YouTube, Instagram) udělá sebekritický rozbor: zhlédne díl i předchozí díl, změří technické chyby, přečte retenci v analytice a sepíše chyby s konkrétním řešením pro další díl.

## Co měří `rozbor.py`
- délku a hlasitost (LUFS),
- podíl tmavých a skoro černých snímků,
- jas první sekundy (háček),
- ticho na konci a tichá místa uvnitř,
- statické úseky (obraz se nemění),
- a vytvoří malé náhledy: snímek každé 2 s a prvních 3 s po 0,5 s.

## Instalace
1. Zkopíruj složku `rozbor-videa` do `~/.claude/skills/`.
2. Potřebuješ Python 3 a `ffmpeg` + `ffprobe` v PATH.
3. V Claude Code spusť `/rozbor-videa`, nebo Claudovi napiš, ať po zveřejnění videa udělá rozbor.

Ruční spuštění skriptu:
```
python rozbor-videa/rozbor.py video.mp4 vystup
```

## Licence
MIT
