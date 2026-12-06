"""v6 story data — Saturday 5 December 2026. Pure data, from spec.md.
29 stories: 3 heroes + 10 mediums + 16 briefs. Tags: CONFIRMED / CLAIM / REPORTED.
"""

HEROES = [
    dict(num=1, headline="Reko Diq siege ends: 8 dead",
         deck="Baloch gunmen seized Barrick's copper camp; siege ends Saturday night, 8 hostages killed, all 7 gunmen dead.",
         tag="CONFIRMED", src="CNN / Al Jazeera", badge="8 HOSTAGES DEAD", color="crimson"),
    dict(num=2, headline="Admiral: China fired from orbit",
         deck="Adm. Paparo: China tested a weapon fired from a satellite at a missile; first known case.",
         tag="CONFIRMED", src="Reuters / AP", badge="WEAPON FROM ORBIT", color="navy"),
    dict(num=3, headline="Fort Hood gunman executed",
         deck="Nidal Hasan executed Sat 5 Dec, 19:14 UTC. Supreme Court rejected a final stay less than an hour before.",
         tag="CONFIRMED", src="WSJ / CNN / AP", badge="FIRST IN 65 YEARS", color="teal"),
]

MEDIUMS = [
    dict(num=4, headline="F-16 down: was it friendly fire?",
         deck="Friday crash; pilot rescued.",
         tag="CONFIRMED", src="WSJ / CNN"),
    dict(num=5, headline="Bitcoin crashes to $40,833",
         deck="Sat low; lowest since Jan 2024",
         tag="CONFIRMED", src="Finnhub / Reuters"),
    dict(num=6, headline="Ukraine: 12 killed, dam targeted",
         deck="Russia's Saturday barrage",
         tag="CONFIRMED", src="Reuters"),
    dict(num=7, headline="Tankers hit off Fujairah",
         deck="Three tankers struck in 24 h",
         tag="CONFIRMED", src="UKMTO / Reuters"),
    dict(num=8, headline="China samples an asteroid",
         deck="Tianwen-2 touches an 18-m rock",
         tag="CONFIRMED", src="CNSA / SpaceNews"),
    dict(num=9, headline="Fujian tunnel fire kills 26",
         deck="Friday-night truck fire spreads",
         tag="CONFIRMED", src="State media"),
    dict(num=10, headline="US officials link China to AI hack",
         deck="FBI: Artex AI-tool breach",
         tag="CLAIM", src="NYT / Reuters"),
    dict(num=11, headline="Spy chief warns of AI catastrophe",
         deck="MI6 chief warns of AI risks",
         tag="CONFIRMED", src="Reuters"),
    dict(num=12, headline="Gambia votes",
         deck="Third term bid; 1.45M voters",
         tag="CONFIRMED", src="Al Jazeera / AP"),
    dict(num=13, headline="Nigeria raids: 50+ dead",
         deck="Raids on five Plateau villages",
         tag="CONFIRMED", src="AFP"),
]

# (text, source, tag) — 16 briefs
BRIEFS = [
    ("Bolton: 6 months + $2.25M fine (Friday)", "WSJ / CNN", "CONFIRMED"),
    ("India: repo rises 50bps to 6.00% (Friday)", "BusinessLine / WSJ", "CONFIRMED"),
    ("NVIDIA misses SEC filing (Friday)", "TechCrunch", "CONFIRMED"),
    ("Swimming: four world records", "Reuters", "CONFIRMED"),
    ("Hadjar's maiden F1 pole", "Formula1.com", "CONFIRMED"),
    ("Ebola crosses 12,500 cases", "Africa CDC", "CONFIRMED"),
    ("Trump pardons Billie Holiday", "Le Monde", "CONFIRMED"),
    ("Iran: we target US bases", "Al Jazeera", "REPORTED"),
    ("Estonia shuts 3 border crossings", "France 24", "REPORTED"),
    ("Celine Dion: two London shows", "BBC", "REPORTED"),
    ("NYC subway attack: chef dies", "AP", "REPORTED"),
    ("Machado convoy attacked", "G1", "CONFIRMED"),
    ("Mercosur splits over solo deals (Friday summit)", "Reuters", "CONFIRMED"),
    ("Cognition $78B; Qwen4 1M-token context", "News Observatory", "REPORTED"),
    ("South Sudan voter rolls close", "Wisdom / NEC", "REPORTED"),
    ("Gaza meningitis warning, 4x bigger than expected", "Wisdom / WHO", "REPORTED"),
]

# (figure, label) — big numerals, one stat per cell
STRIP = [
    ("$40,833", "BITCOIN LOW, SAT"),
    ("12", "KILLED IN UKRAINE"),
    ("12,515", "EBOLA CASES"),
    ("3:52.23", "MARCHAND 400m IM"),
    ("1:23.956", "HADJAR F1 POLE"),
    ("6.00%", "INDIA REPO RATE"),
]

# Simplified UTC strip — 4 items, large type
UTC = [
    ("03:59", "Asteroid samples"),
    ("08:00", "Gambia polls open"),
    ("13:09", "Bitcoin low"),
    ("19:14", "Hasan execution"),
]

# (lon, lat, label) — 14 map pins
PINS = [
    (62.0, 29.1, "1 Reko Diq"), (-97.8, 31.1, "2 Fort Hood"),
    (56.3, 25.1, "3 Fujairah"), (58.5, 23.6, "4 Oman coast"),
    (116.4, 39.9, "5 Beijing"), (30.52, 50.45, "6 Kyiv"),
    (31.47, 49.75, "7 Kaniv"), (-16.58, 13.45, "8 Banjul"),
    (8.89, 9.93, "9 Jos"), (51.53, 25.29, "10 Doha"),
    (54.61, 24.47, "11 Yas Marina"), (-76.88, 39.0, "12 Greenbelt"),
    (72.88, 19.08, "13 Mumbai"), (119.30, 26.08, "14 Fujian"),
]

DATE_CHECK = (
    "DATE CHECK · 5 DECEMBER 2026 · Events and reporting dates are distinct. "
    "F-16 crash Fri 4 Dec, probe Sat 5 Dec · Fujian fire Fri night · Bolton sentenced Fri · "
    "Nigeria toll 50+ reported Sat (community count 62 noted) · Bitcoin UTC-day close $43,078.71 · "
    "Excluded: Palmeiras final 29 Nov, Sarov fire 3 Dec, Gaza force 3 Dec."
)
