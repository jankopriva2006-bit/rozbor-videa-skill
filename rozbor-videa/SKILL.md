---
name: rozbor-videa
description: Sebekritický rozbor vlastního videa PO KAŽDÉM zveřejnění (TikTok, YouTube Shorts i dlouhá videa, Instagram Reels) – zhlédnout díl i předchozí díl po sobě, změřit začátek, tmu, ticho a statické úseky, přečíst retenci v analytice, sepsat chyby a konkrétní řešení, opravy zapracovat do výroby dalšího dílu a poučení uložit tak, aby je automaticky dostal každý další díl i nová série. Spouštět po každém zveřejněném videu nebo příkazem /rozbor-videa.
---

# Rozbor vlastního videa (po každém zveřejnění)

Cíl: každý další díl má být lepší než předchozí, a to podle dat, ne odhadem. Odpovídej krátce a srozumitelně, bez žargonu.

## Kdy
- **Hned po zveřejnění** každého nového videa: technická část (kroky 1–3) a opravy pro další díl.
- **Po ~24 h:** doplnit čísla z analytiky (krok 4) a ověřit, jestli minulé opravy pomohly.

## Postup

### 1. Zhlédnout video (a u série i předchozí díl)
```
python rozbor.py <video.mp4> [výstupní_složka]
```
- Vypíše délku, hlasitost (LUFS), % tmavých a skoro černých snímků, jas první sekundy, ticho na konci, statické úseky a cesty k náhledům. Potřebuje `ffmpeg` a `ffprobe` v PATH.
- Prohlédnout `*_list.jpg` (snímek každé 2 s) a `*_zacatek.jpg` (první 3 s po 0,5 s). Obrázky jsou malé, šetří tokeny.
- U série vždy pustit i **předchozí díl** a porovnat je.
- Porovnat scénář s obrazem: odpovídá **místo děje** tomu, co se říká? Ukazuje obraz právě to, co zaznívá?
- Řeč postav nebo nadpřirozeného hlasu přepsat (např. faster-whisper, malý model) **bez nápovědy textem**. Když přepis nesedí, hlas je pro diváky nesrozumitelný.

### 2. Projít kontrolní seznam
| Bod | Cíl |
|---|---|
| První snímek a 1. sekunda | napínavé hned od začátku, čitelné i na malém náhledu, žádná klidná úvodní scéna ani statická karta |
| Háček | první věta vyvolá otázku, na kterou chce divák znát odpověď |
| Díl 2+ | funguje i pro nového diváka (většina jde z doporučeného feedu), shrnutí max 2 s a až po háčku |
| Tma | tmavé snímky ≤ 15 %, žádná černá obrazovka |
| Konec | ticho na konci 0 s, výzva nebo karta ≤ ~8 s, délku dodat obsahem, ne vatou |
| Pohyb | žádný statický úsek nad 2 s mimo záměr, kamera pracuje, postavy nestojí strnule |
| Postavy | vypadají podle žánru (horor strašidelně, ne roztomile), stejný vzhled napříč díly |
| Zvuk | hlasitost −14 až −16 LUFS, řeč srozumitelná, efekty a hudba se pod řečí ztiší |
| Titulky | podle pravidel kanálu, nikdy přes sebe |

### 3. Sepsat a opravit
- Zapsat poznámku **„<Kanál/série> – rozbor <díl>“**, u série jednu průběžnou poznámku doplňovat. Obsah: čísla, co jsem viděl (konkrétně, s časy), tabulka **problém → řešení**, měřítko úspěchu pro další díl.
- Opravitelné věci **rovnou zapracovat do výrobního postupu nebo kódu**, aby je další díl měl automaticky. Před změnou zálohovat a změnu vyzkoušet na kopii.
- Věci, které mění vzhled nebo pravidla kanálu, jen **navrhnout** a nechat rozhodnout autora.
- **Poučení ze scénáře ulož do společného souboru poučení** (např. `lessons.json`: `[{"pravidlo": "...", "oblast": "scenar|vyroba", "zdroj": "...", "datum": "..."}]`). Generátor scénářů ho vkládá do zadání každého dílu, takže stejná chyba se už neopakuje.

### 3b. Nová série se vším, co už víš
Když zakládáš novou sérii, generátor série dostane celý soubor poučení a smí použít jen to, co tvoje výroba opravdu umí ukázat (scény, rekvizity, oblečení postav). Díl 1 nové série projde stejným rozborem ještě **před** zveřejněním.

### 4. Data z analytiky (po ~24 h)
- **TikTok Studio → Analýzy videa:** zhlédnutí, **průměrná doba sledování**, **% dokoukaných**, **kdy diváci odcházejí**, zdroj přenosu.
- **YouTube Studio → Analytika videa:** udržení publika, výdrž v 0:03 a 0:30, CTR náhledu.
- Porovnat s předchozím dílem: pomohly minulé opravy? Zapsat to do poznámky.

### 5. Shrnutí pro autora
Krátce: 3–6 hlavních chyb, co už je opravené, co navrhuji (otázka jen u věcí, o kterých musí rozhodnout autor) a kde je poznámka.

## Příklad z praxe
Horrorová TikTok série, díl 1: průměrná doba sledování 5,9 s z 64 s, celé video dokoukalo 0,4 %, většina odešla v 0:01. Skript ukázal 43 % tmavých snímků a 6,9 s ticha na konci, ve 2. dílu dokonce 80 % tmavých snímků. Opravy: studený start s nejděsivějším momentem, žádné prázdné sekundy, kontrola jasu, kulisa podle scénáře, srozumitelnější hlas příšery.
