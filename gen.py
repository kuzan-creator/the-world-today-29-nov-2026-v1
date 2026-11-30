# Fresh clean-room generator for news-image-20261129 (50 stories, 15 regions).
# Written from scratch for this bounty. No code copied from 27 Nov or earlier.
import math, os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FDIR = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FDIR + name, size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF   = lambda s: F("DejaVuSerif.ttf", s)
SERIF_I = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf", s)
SANS    = lambda s: F("DejaVuSans.ttf", s)
SANS_B  = lambda s: F("DejaVuSans-Bold.ttf", s)

# ---------------- data: 50 stories, all happened / first reported Sun 29 Nov 2026 (UTC unless noted)
# status: OFFICIAL / CONFIRMED / REPORTED / CLAIM
CARDS = [
 dict(n=1, place="MADRID", region="W. Europe", field="election", status="OFFICIAL",
      scene="parliament", pin=(-3.7, 40.4),
      head="Spain's right wins 186 of 350 seats; Sánchez concedes",
      body="PP 132 + UPN 2 + Vox 52 = 186 of 350; a majority is 176. Ends Sánchez's 8 years in power. Turnout over 79%, highest since 1982. New Congress meets 23 Dec.",
      src="Interior Ministry · Reuters · El País", tag="186 OF 350"),
 dict(n=2, place="STRAIT OF HORMUZ", region="Middle East", field="shipping", status="CLAIM",
      scene="tanker", pin=(56.3, 26.6),
      head="Iran claims 2 more tankers hit mines in Hormuz",
      body="IRGC says two more tankers struck mines; a supertanker with 2M+ barrels caught fire off Khasab. Not verified: US says main lanes are clear — and says it destroyed an IRGC mine-laying sea drone on Sunday.",
      src="Tasnim · Al Jazeera · CENTCOM", tag="2 MORE TANKERS"),
 dict(n=3, place="KYIV", region="Russia-Ukraine", field="diplomacy", status="CONFIRMED",
      scene="flagline", pin=(30.5, 50.4),
      head="Zelensky offers a ceasefire on the current front line",
      body="“A very big compromise,” he says — halt where forces stand, no recognition of annexations, security guarantees sought. Trump says a deal is “90% ready” at Mar-a-Lago talks.",
      src="Al Jazeera · Kyiv Post", tag="CEASEFIRE OFFER"),
 dict(n=4, place="INNER MONGOLIA", region="E. Asia", field="space", status="OFFICIAL",
      scene="capsule", pin=(100.3, 41.6),
      head="Shenzhou-23 lands with Pakistan's first astronaut",
      body="Touchdown 21:21 UTC at Dongfeng after 5 days in orbit for Muhammad Zeeshan Ali — the first foreigner on China's Tiangong station. Two Chinese crew return after 6 months.",
      src="Xinhua · CMSA · Reuters", tag="LANDED 21:21 UTC"),
 dict(n=5, place="BERN", region="W. Europe", field="referendum", status="OFFICIAL",
      scene="ballot", pin=(7.4, 46.9),
      head="Swiss voters ease limits on arms exports",
      body="54.3% yes in the national referendum. Fireworks curbs pass too (59.8%); a pension VAT rise fails (55.2% no). Exports to 36 partner states.",
      src="swissinfo · AFP", tag="54.3% YES"),
 dict(n=6, place="JERUSALEM", region="Middle East", field="diplomacy", status="OFFICIAL",
      scene="fence", pin=(35.2, 31.8),
      head="Israel backs pilot deployment of Gaza stabilisation force",
      body="Its task: disarm Hamas. Ben-Gvir votes no. First troops — from Morocco and Uganda — could deploy in January. No rebuilding before disarmament.",
      src="France 24 · CNBC · Arab News", tag="PILOT APPROVED"),
 dict(n=7, place="KOHLU, PAKISTAN", region="S. Asia", field="attack", status="CONFIRMED",
      scene="mine", pin=(69.2, 29.9),
      head="Gunmen kill 11 coal miners in Balochistan",
      body="11 dead, taken from two trucks, police say. No group claims the attack yet — the latest on workers in the province.",
      src="Reuters · Dawn · Arab News", tag="11 MINERS KILLED"),
 dict(n=8, place="WEST KORDOFAN, SUDAN", region="Sub-Saharan Africa", field="war", status="REPORTED",
      scene="drone", pin=(29.0, 12.5),
      head="Drone strikes kill 14 civilians in Sudan",
      body="14 dead: 8 in a car, 6 in a restaurant. The army denies targeting civilians. Strikes hit a market town, a monitor says.",
      src="AFP · Sudan Tribune", tag="14 KILLED"),
 dict(n=9, place="CRETE, GREECE", region="W. Europe", field="migration", status="OFFICIAL",
      scene="boat", pin=(25.0, 35.2),
      head="Crete: 1,900 migrants rescued in 48 hours",
      body="About 2,500 people now on the island, the most this year, the minister says. Boats spotted by Frontex drones; three boats in a day.",
      src="Kathimerini · AA · Greek Herald", tag="1,900 IN 48 H"),
 dict(n=10, place="SHARIATPUR, BANGLADESH", region="S. Asia", field="unrest", status="CONFIRMED",
      scene="crowd", pin=(90.4, 23.2),
      head="Lockdown clashes kill 2 in Bangladesh",
      body="2 dead as the Awami League lockdown begins. Clashes near the Padma Bridge. Day 1 of a 48-hour call.",
      src="Dhaka Tribune · TBS · ANI", tag="2 KILLED"),
 dict(n=11, place="BOLOGNA", region="W. Europe", field="tennis", status="OFFICIAL",
      scene="trophy", pin=(11.3, 44.5),
      head="Italy beat Spain to win a 4th straight Davis Cup",
      body="2–1 final win; their 4th title in a row. Deciding doubles: Musetti / Vavassori over Alcaraz. Title won about 22:00 UTC.",
      src="ITF · Tennis Majors", tag="ITALY 2–1 SPAIN"),
 dict(n=12, place="QUITO", region="S. America", field="election", status="CONFIRMED",
      scene="vote", pin=(-78.5, -0.2),
      head="Ecuador votes early for mayors; Muñoz leads in Quito",
      body="39.9% for Muñoz; 79% of tallies counted. Voters chose mayors and prefects nationwide. 22:00 UTC polls close.",
      src="Primicias · Vistazo · Extra", tag="PARTIAL COUNT"),
 dict(n=13, place="CAPE CANAVERAL", region="N. America", field="space", status="CONFIRMED",
      scene="rocket", pin=(-80.5, 28.4),
      head="SpaceX launches Cygnus XL cargo ship to the ISS",
      body="About 11,000 lb of cargo; due at the ISS 1 Dec. 15:47 UTC launch. Falcon 9 lifts NG-25 toward the station.",
      src="NASA · SpaceX · Space.com", tag="LAUNCHED 15:47 UTC"),
 dict(n=14, place="ALEUTIAN ISLANDS, ALASKA", region="N. America", field="quake", status="CONFIRMED",
      scene="quake", pin=(173.0, 52.5),
      head="M7.4 quake off Alaska; tsunami warning lifted",
      body="Struck Sunday evening, 18:07 Alaska time, 180 miles from Attu. A M6.0 aftershock followed in minutes. Warning lifted in under 2 hours; no tsunami seen.",
      src="USGS · CNN", tag="M7.4 · NO TSUNAMI"),
 dict(n=15, place="MANDALAY, MYANMAR", region="SE Asia", field="accident", status="CONFIRMED",
      scene="bus", pin=(96.1, 22.0),
      head="School bus plunges into a ravine, killing 24",
      body="Bus returning from a Buddhist ceremony in Pyin Oo Lwin veered off a mountain road, 19:50 local. 24 dead — 10 students, 3 teachers — 14 hurt, 7 critical.",
      src="AP · Al Jazeera · TRT", tag="24 DEAD"),
 dict(n=16, place="SYDNEY", region="Oceania", field="honours", status="OFFICIAL",
      scene="medal", pin=(151.2, -33.9),
      head="Bondi Beach hero gets the Cross of Valour",
      body="Ahmed al-Ahmed wrestled a gun from an attacker in the 2025 attack that killed 15. Only the 6th such civilian award.",
      src="Governor-General via Al Jazeera", tag="CROSS OF VALOUR"),
]

LIST = [  # n, text, source
 (17, "Kyiv: 101 of 140 Russian drones downed", "Air Force"),
 (18, "Ukraine: Russian strikes kill at least 4", "AP"),
 (19, "Moscow: says it downed 1,017 drones", "MoD — CLAIM"),
 (20, "Russia: drones hit a rubber factory", "Kyiv Independent"),
 (21, "Albania: second day of street clashes", "Euronews"),
 (22, "Moldova: Gagauzia elects a governor", "Moldova 1"),
 (23, "Vatican: Pope Leo XIV opens Advent", "Vatican News"),
 (24, "Football: Arsenal 2–2 Man City", "Premier League"),
 (25, "Rugby: France beat South Africa 40–34", "AP"),
 (26, "MotoGP: Fernández wins Valencia; Márquez 2nd", "MotoGP"),
 (27, "Chess: Sindarov leads Gukesh 3–2 in Geneva", "FIDE"),
 (28, "Israel: Netanyahu–Eisenkot talks fail", "Reuters"),
 (29, "Riyadh: says it downed 3 missiles", "Coalition — CLAIM"),
 (30, "Pakistan: troops confirmed for Saudi Arabia", "Reuters"),
 (31, "Gulf: US says it hit Iran mine boat", "CENTCOM — CLAIM"),
 (32, "Iran: says US drone hit a fishing boat", "Xinhua — CLAIM"),
 (33, "Jordan: church attack toll rises to 10", "Petra"),
 (34, "OPEC+: puts off 2027 quotas until June", "OPEC"),
 (35, "Formula 1: Antonelli wins Qatar Grand Prix", "F1"),
 (36, "Kazakhstan: council elections, 58.6% turnout", "CEC"),
 (37, "Libya: recalls its ambassador to Ukraine", "AA"),
 (38, "Algeria: FLN leads local election results", "ANIE"),
 (39, "DR Congo: Ebola deaths pass 6,000", "AFP"),
 (40, "Karachi: building-collapse toll rises to 16", "Dawn"),
 (41, "India: highway crash kills 13 pilgrims", "Police"),
 (42, "Seoul: Kim–Xi summit not confirmed", "Korea Times"),
 (43, "China: rocket puts 4 satellites in orbit", "Xinhua"),
 (44, "New Zealand: Luxon holds coalition talks", "Reuters"),
 (45, "Cricket: NZ lead India by 243 runs", "Cricinfo"),
 (46, "United States: storms delay over 5,000 flights", "AP"),
 (47, "Haiti: El Salvador ultimatum to gangs", "Europa Press"),
 (48, "Brazil: storm floods Juiz de Fora", "Agência Brasil"),
 (49, "Skiing: Shiffrin's 100th slalom podium", "AP"),
 (50, "Georgia: pro-EU demos continue in Tbilisi", "Reuters"),
]

REGIONS = ["W. Europe", "E. Europe", "Russia-Ukraine", "Middle East", "N. Africa",
           "Sub-Saharan Africa", "S. Asia", "E. Asia", "SE Asia", "Oceania",
           "N. America", "C. Am.–Carib.", "S. America", "Central Asia", "Space"]
REGION_OF = {}
for c in CARDS: REGION_OF[c["n"]] = c["region"]
for n, t, s in LIST:
    REGION_OF[n] = {"17":"Russia-Ukraine","18":"Russia-Ukraine","19":"Russia-Ukraine",
      "20":"Russia-Ukraine","21":"E. Europe","22":"E. Europe","23":"W. Europe",
      "24":"W. Europe","25":"W. Europe","26":"W. Europe","27":"W. Europe",
      "28":"Middle East","29":"Middle East","30":"Middle East","31":"Middle East",
      "32":"Middle East","33":"Middle East","34":"Middle East","35":"Middle East",
      "36":"Central Asia","37":"N. Africa","38":"N. Africa","39":"Sub-Saharan Africa",
      "40":"S. Asia","41":"S. Asia","42":"E. Asia","43":"E. Asia","44":"Oceania",
      "45":"Oceania","46":"N. America","47":"C. Am.–Carib.","48":"S. America",
      "49":"W. Europe","50":"E. Europe"}[str(n)]
FIELDS = sorted({c["field"] for c in CARDS} |
                {"war","war","war","war","unrest","election","religion","football","rugby",
                 "motorsport","chess","diplomacy","war","diplomacy","war","war","courts",
                 "energy","motorsport","election","diplomacy","election","health","accident",
                 "accident","diplomacy","space","diplomacy","cricket","weather","crime",
                 "weather","skiing","protest"})

STATUS_COL = {"OFFICIAL": "#1a6b3c", "CONFIRMED": "#14508c", "REPORTED": "#8a6d00", "CLAIM": "#a11d1d"}
STATUS_BG  = {"OFFICIAL": "#d9ead3", "CONFIRMED": "#d0e2f3", "REPORTED": "#fff2b2", "CLAIM": "#f4cccc"}

# ---------------- text helpers
def wrap(d, text, font, maxw):
    words = text.split(); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def fit_lines(d, text, font, maxw, maxlines):
    lines = wrap(d, text, font, maxw)
    if len(lines) > maxlines:
        lines = lines[:maxlines]
        while lines and d.textlength(lines[-1] + "…", font=font) > maxw:
            lines[-1] = lines[-1][:-1]
        lines[-1] += "…"
    return lines

# ---------------- scenes (simple drawn illustrations, no photos)
def scene(d, box, kind, P):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    sky = {"parliament": "#bcd7ea", "tanker": "#f7d9a0", "flagline": "#dce9f5",
           "capsule": "#d8e6f2", "ballot": "#e8e2d2", "fence": "#e6ddc8",
           "mine": "#e8d9b0", "drone": "#e3ddc9", "boat": "#bcd7ea",
           "crowd": "#e8e2d2", "trophy": "#f2e3b3", "vote": "#dfe8f2",
           "rocket": "#c9d9ea", "quake": "#dfe8f2", "bus": "#e6ddc8",
           "medal": "#f2e3b3"}.get(kind, "#e8e2d2")
    d.rectangle(box, fill=sky)
    if kind == "parliament":
        d.rectangle([x0, y1 - 14, x1, y1], fill="#9aa5a0")
        d.rectangle([x0 + w*0.18, y0 + h*0.45, x0 + w*0.82, y1 - 14], fill="#f4efe4")
        d.polygon([(x0 + w*0.18, y0 + h*0.45), (cx, y0 + h*0.18), (x0 + w*0.82, y0 + h*0.45)], fill="#c0392b")
        for i in range(5):
            px = x0 + w*(0.24 + i*0.13)
            d.rectangle([px, y0 + h*0.55, px + 7, y1 - 14], fill="#7a6a55")
        d.ellipse([cx - 16, y0 + h*0.28, cx + 16, y0 + h*0.28 + 22], fill="#f4efe4", outline="#7a6a55")
        # seat donut
        d.pieslice([x1 - 62, y0 + 4, x1 - 6, y0 + 60], 270, 270 + 360*132/350, fill="#2f5fb3")
        d.pieslice([x1 - 62, y0 + 4, x1 - 6, y0 + 60], 270 + 360*132/350, 270 + 360*184/350, fill="#3d9b4f")
        d.pieslice([x1 - 62, y0 + 4, x1 - 6, y0 + 60], 270 + 360*184/350, 270 + 360*300/350, fill="#c0392b")
        d.pieslice([x1 - 62, y0 + 4, x1 - 6, y0 + 60], 270 + 360*300/350, 270 + 360, fill="#9aa0a6")
        d.ellipse([x1 - 48, y0 + 18, x1 - 20, y0 + 46], fill="white")
        d.text((x1 - 34, y0 + 24), "186", font=SANS_B(13), fill="#111", anchor="mm")
    elif kind == "tanker":
        d.rectangle([x0, y1 - 16, x1, y1], fill="#3d7ea6")
        d.polygon([(x0 + w*0.15, y1 - 30), (x0 + w*0.85, y1 - 30), (x0 + w*0.78, y1 - 16), (x0 + w*0.22, y1 - 16)], fill="#7a3b1e")
        d.rectangle([x0 + w*0.42, y1 - 48, x0 + w*0.58, y1 - 30], fill="#5b4636")
        for sx, sy in [(x0 + w*0.68, y0 + 8), (x0 + w*0.78, y0 + 16)]:
            d.ellipse([sx, sy, sx + 14, sy + 10], fill="#e67e22")
            d.ellipse([sx + 3, sy - 6, sx + 11, sy + 2], fill="#f39c12")
        d.ellipse([x0 + w*0.30, y1 - 12, x0 + w*0.34, y1 - 8], fill="#2c3e50")
        d.ellipse([x0 + w*0.45, y1 - 10, x0 + w*0.49, y1 - 6], fill="#2c3e50")
    elif kind == "flagline":
        d.rectangle([x0, y1 - 10, x1, y1], fill="#8a9a5b")
        d.line([x0 + 8, y0 + h*0.68, x1 - 8, y0 + h*0.58], fill="#a11d1d", width=3)
        for i in range(6):
            px = x0 + 14 + i * (w - 28) / 5
            py = y0 + h*0.68 - (px - x0) * 0.1
            d.line([px, py, px, py + 8], fill="#333", width=2)
        d.rectangle([x0 + w*0.08, y0 + 6, x0 + w*0.30, y0 + 20], fill="#2f5fb3")
        d.rectangle([x0 + w*0.08, y0 + 20, x0 + w*0.30, y0 + 34], fill="#f2c200")
        d.text((x0 + w*0.62, y0 + 8), "TRUCE LINE", font=SANS_B(11), fill="#14508c")
    elif kind == "capsule":
        d.ellipse([cx - 26, y0 + 6, cx + 26, y0 + 44], fill="#e8e8e8", outline="#555")
        d.rectangle([cx - 26, y0 + 24, cx + 26, y0 + 44], fill="#c0392b")
        d.polygon([(cx - 40, y0 + 44), (cx + 40, y0 + 44), (cx + 22, y0 + 30), (cx - 22, y0 + 30)], fill="#e67e22")
        d.line([cx - 40, y0 + 44, cx - 58, y0 + 26], fill="#888", width=2)
        d.line([cx + 40, y0 + 44, cx + 58, y0 + 26], fill="#888", width=2)
        d.ellipse([cx - 60, y0 + 20, cx - 44, y0 + 36], fill="white", outline="#888")
        d.ellipse([cx + 44, y0 + 20, cx + 60, y0 + 36], fill="white", outline="#888")
        d.rectangle([x0, y1 - 12, x1, y1], fill="#c9a86a")
    elif kind == "ballot":
        d.rectangle([x0 + w*0.36, y0 + 12, x0 + w*0.64, y1 - 8], fill="#2f5fb3")
        d.rectangle([x0 + w*0.36, y0 + 12, x0 + w*0.64, y0 + 22], fill="#1d3f7a")
        d.rectangle([x0 + w*0.45, y0 + 6, x0 + w*0.55, y0 + 14], fill="#111")
        d.text((x0 + w*0.50, y0 + 34), "✓", font=SANS_B(20), fill="white", anchor="mm")
        d.rectangle([x0 + w*0.10, y0 + 8, x0 + w*0.28, y0 + 26], fill="white", outline="#888")
        d.text((x0 + w*0.19, y0 + 17), "54.3%", font=SANS_B(10), fill="#1a6b3c", anchor="mm")
    elif kind == "fence":
        for i in range(7):
            px = x0 + 10 + i * (w - 20) / 6
            d.line([px, y0 + 10, px, y1 - 8], fill="#8a7a5b", width=3)
        d.line([x0 + 6, y0 + 16, x1 - 6, y0 + 16], fill="#8a7a5b", width=3)
        d.line([x0 + 6, y1 - 14, x1 - 6, y1 - 14], fill="#8a7a5b", width=3)
        d.rectangle([x0 + w*0.60, y0 + 6, x0 + w*0.92, y0 + 22], fill="#1a6b3c")
        d.text((x0 + w*0.76, y0 + 14), "ISF", font=SANS_B(11), fill="white", anchor="mm")
    elif kind == "mine":
        d.rectangle([x0, y1 - 14, x1, y1], fill="#8a6d3b")
        for i, px in enumerate([0.25, 0.55, 0.82]):
            d.polygon([(x0 + w*px, y0 + h*0.35), (x0 + w*px + 16, y0 + h*0.35),
                       (x0 + w*px + 12, y1 - 14), (x0 + w*px + 4, y1 - 14)], fill="#5b4636")
        d.ellipse([x0 + w*0.15, y0 + 8, x0 + w*0.15 + 12, y0 + 20], fill="#f2c200")
    elif kind == "drone":
        d.ellipse([cx - 22, y0 + 14, cx + 22, y0 + 34], fill="#555")
        d.ellipse([cx - 8, y0 + 20, cx + 8, y0 + 30], fill="#888")
        d.line([cx - 34, y0 + 14, cx - 48, y0 + 8], fill="#333", width=2)
        d.line([cx + 34, y0 + 14, cx + 48, y0 + 8], fill="#333", width=2)
        d.ellipse([cx - 52, y0 + 4, cx - 40, y0 + 12], fill="#aaa")
        d.ellipse([cx + 40, y0 + 4, cx + 52, y0 + 12], fill="#aaa")
        for i in range(4):
            px = x0 + 20 + i * (w - 40) / 3
            d.polygon([(px, y1 - 8), (px + 8, y1 - 8), (px + 4, y1 - 26)], fill="#7a6a55")
    elif kind == "boat":
        d.rectangle([x0, y1 - 16, x1, y1], fill="#3d7ea6")
        d.polygon([(x0 + w*0.20, y1 - 26), (x0 + w*0.80, y1 - 26), (x0 + w*0.72, y1 - 14), (x0 + w*0.28, y1 - 14)], fill="#e67e22")
        for i in range(5):
            px = x0 + w*(0.26 + i*0.11)
            d.ellipse([px, y1 - 34, px + 8, y1 - 26], fill="#2c3e50")
        d.line([x0 + w*0.5, y1 - 26, x0 + w*0.5, y0 + 10], fill="#555", width=2)
        d.polygon([(x0 + w*0.5, y0 + 10), (x0 + w*0.5, y0 + 26), (x0 + w*0.68, y0 + 26)], fill="white")
    elif kind == "crowd":
        for i in range(6):
            px = x0 + 14 + i * (w - 28) / 5
            d.ellipse([px, y0 + 10, px + 12, y0 + 22], fill="#c9a86a")
            d.rectangle([px - 2, y0 + 24, px + 14, y1 - 8], fill=["#2f5fb3", "#c0392b", "#3d9b4f"][i % 3])
        d.rectangle([x0, y1 - 8, x1, y1], fill="#8a7a5b")
    elif kind == "trophy":
        d.polygon([(cx - 12, y0 + 8), (cx + 12, y0 + 8), (cx + 8, y0 + 30), (cx - 8, y0 + 30)], fill="#f2c200")
        d.arc([cx - 22, y0 + 8, cx - 2, y0 + 26], 90, 270, fill="#f2c200", width=3)
        d.arc([cx + 2, y0 + 8, cx + 22, y0 + 26], -90, 90, fill="#f2c200", width=3)
        d.rectangle([cx - 4, y0 + 30, cx + 4, y0 + 38], fill="#c9a227")
        d.rectangle([cx - 14, y0 + 38, cx + 14, y0 + 44], fill="#c9a227")
        d.text((x0 + w*0.82, y0 + 12), "2–1", font=SANS_B(13), fill="#14508c")
    elif kind == "vote":
        d.rectangle([x0 + w*0.30, y0 + 10, x0 + w*0.70, y1 - 8], fill="#e8e2d2", outline="#888")
        d.line([x0 + w*0.36, y0 + 22, x0 + w*0.46, y0 + 34], fill="#1a6b3c", width=3)
        d.line([x0 + w*0.46, y0 + 34, x0 + w*0.66, y0 + 12], fill="#1a6b3c", width=3)
        d.text((x0 + w*0.85, y0 + 12), "39.9%", font=SANS_B(11), fill="#14508c")
    elif kind == "rocket":
        d.polygon([(cx, y0 + 4), (cx + 10, y0 + 22), (cx + 10, y0 + 40), (cx, y0 + 48), (cx - 10, y0 + 40), (cx - 10, y0 + 22)], fill="#e8e8e8", outline="#555")
        d.ellipse([cx - 4, y0 + 14, cx + 4, y0 + 22], fill="#2f5fb3")
        d.polygon([(cx - 10, y0 + 36), (cx - 20, y0 + 46), (cx - 10, y0 + 44)], fill="#c0392b")
        d.polygon([(cx + 10, y0 + 36), (cx + 20, y0 + 46), (cx + 10, y0 + 44)], fill="#c0392b")
        d.polygon([(cx - 5, y0 + 48), (cx + 5, y0 + 48), (cx, y1 - 4)], fill="#e67e22")
    elif kind == "quake":
        for i, amp in enumerate([6, 12, 18, 12, 6]):
            px = x0 + 16 + i * (w - 32) / 4
            d.line([px, cy - amp, px, cy + amp], fill="#14508c", width=3)
        d.line([x0 + 8, cy, x1 - 8, cy], fill="#888", width=1)
        d.polygon([(x0 + w*0.15, y1 - 6), (x0 + w*0.30, y1 - 22), (x0 + w*0.45, y1 - 6)], fill="#7a6a55")
        d.polygon([(x0 + w*0.55, y1 - 6), (x0 + w*0.70, y1 - 18), (x0 + w*0.85, y1 - 6)], fill="#8a7a5b")
    elif kind == "bus":
        d.polygon([(x0 + w*0.10, y1 - 10), (x0 + w*0.55, y1 - 30), (x0 + w*0.90, y1 - 30), (x0 + w*0.90, y1 - 10)], fill="#8a6d3b")
        d.rectangle([x0 + w*0.18, y1 - 34, x0 + w*0.82, y1 - 12], fill="#f2c200")
        for i in range(4):
            px = x0 + w*(0.24 + i*0.14)
            d.rectangle([px, y1 - 32, px + 16, y1 - 22], fill="#bcd7ea")
        d.ellipse([x0 + w*0.30, y1 - 12, x0 + w*0.30 + 12, y1 - 2], fill="#222")
        d.ellipse([x0 + w*0.68, y1 - 12, x0 + w*0.68 + 12, y1 - 2], fill="#222")
    elif kind == "medal":
        d.polygon([(cx - 14, y0 + 6), (cx + 14, y0 + 6), (cx + 8, y0 + 22), (cx - 8, y0 + 22)], fill="#c0392b")
        d.ellipse([cx - 16, y0 + 20, cx + 16, y0 + 52], fill="#f2c200", outline="#c9a227")
        d.text((cx, y0 + 36), "★", font=SANS_B(16), fill="#7a5b00", anchor="mm")
    d.rectangle(box, outline="#888888", width=1)

# ---------------- world map
CONTINENTS = [
 [(-168,66),(-140,70),(-125,72),(-110,73),(-95,80),(-85,76),(-75,72),(-65,60),(-55,52),(-60,47),(-70,44),(-75,38),(-80,32),(-85,30),(-90,21),(-95,19),(-100,16),(-105,20),(-110,23),(-115,30),(-125,40),(-125,49),(-135,58),(-155,58),(-165,60)],
 [(-80,10),(-77,4),(-80,-4),(-81,-6),(-77,-12),(-72,-18),(-70,-23),(-70,-30),(-72,-38),(-73,-46),(-70,-52),(-66,-55),(-62,-50),(-58,-42),(-52,-35),(-48,-28),(-40,-22),(-35,-9),(-38,-5),(-45,0),(-50,2),(-55,6),(-60,8),(-65,10),(-72,12),(-78,9)],
 [(-10,36),(-9,43),(-2,44),(-1,46),(-4,48),(0,50),(2,51),(5,53),(8,55),(8,57),(12,56),(18,56),(21,55),(24,58),(28,60),(30,62),(25,65),(20,70),(15,70),(12,66),(5,60),(5,58),(0,55),(-5,50),(-10,45),(-10,38)],
 [(-6,35),(0,36),(10,37),(20,32),(30,31),(33,27),(35,20),(38,18),(40,12),(43,11),(48,11),(51,10),(46,5),(41,0),(40,-8),(38,-15),(35,-22),(33,-28),(28,-33),(20,-35),(16,-30),(14,-22),(12,-15),(12,-8),(9,-2),(9,4),(4,6),(-8,5),(-13,8),(-17,12),(-17,16),(-15,22),(-10,28)],
 [(30,62),(40,68),(55,70),(70,72),(90,75),(110,76),(130,72),(150,70),(170,67),(178,65),(170,60),(162,56),(158,52),(150,60),(142,55),(140,45),(135,43),(130,38),(127,35),(122,32),(120,28),(115,23),(110,20),(108,15),(105,9),(103,7),(100,8),(98,12),(95,16),(92,21),(90,22),(87,22),(83,18),(80,13),(77,8),(75,12),(72,20),(68,23),(62,25),(58,26),(56,27),(52,28),(50,29),(48,30),(44,29),(42,25),(40,20),(38,18),(35,15),(33,12),(30,18),(28,22),(25,28),(22,32),(20,36),(18,38),(15,40),(12,42),(10,44),(8,44),(5,43),(3,42),(0,40),(-2,38),(-5,36)],
 [(113,-22),(114,-30),(115,-35),(120,-34),(125,-33),(130,-32),(135,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-23),(146,-19),(142,-15),(142,-11),(137,-12),(135,-15),(132,-12),(130,-13),(126,-14),(122,-17),(118,-20)],
]
def draw_map(d, box, P):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill="#cfe3ee")
    def proj(lon, lat):
        px = x0 + (lon + 170) / 360.0 * (x1 - x0)
        py = y0 + (75 - lat) / 130.0 * (y1 - y0)
        return (px, py)
    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill="#e8dcc3", outline="#b09a6a")
    for c in CARDS:
        px, py = proj(*c["pin"])
        r = 7
        d.ellipse([px - r, py - r, px + r, py + r], fill="#c0392b", outline="white", width=1)
        d.text((px, py), str(c["n"]), font=SANS_B(8), fill="white", anchor="mm")

def badge(d, x, y, status, P):
    f = SANS_B(10)
    tw = d.textlength(status, font=f) + 12
    d.rounded_rectangle([x, y, x + tw, y + 15], radius=3, fill=STATUS_COL[status])
    d.text((x + tw/2, y + 7), status, font=f, fill="white", anchor="mm")
    return tw

# ---------------- main render
def render(cfg, outpath):
    P = dict(
        paper="#f7f3ea", ink="#111111", navy="#0f2440", accent="#a11d1d",
        card_bg="#ffffff", line="#9a8f7a", muted="#555555",
    )
    P.update(cfg.get("palette", {}))
    img = Image.new("RGB", (W, H), P["paper"])
    d = ImageDraw.Draw(img)
    M = 12  # margin
    y = 0
    # top strip (full width, no gap)
    d.rectangle([0, 0, W, 22], fill=P["navy"])
    d.text((M, 11), "THE WORLD IN ONE DAY", font=SANS_B(11), fill="white", anchor="lm")
    stats = f"50 STORIES · 15 REGIONS · {len(FIELDS)} FIELDS · 16 DRAWN SCENES · ALL FROM SUN 29 NOV 2026"
    d.text((W - M, 11), stats, font=SANS_B(10), fill="#ffd966", anchor="rm")
    y = 26
    # title
    d.text((M, y), "Sunday 29 November 2026", font=SERIF_B(cfg.get("title_size", 50)), fill=P["ink"])
    y += cfg.get("title_size", 50) + 6
    # subtitle
    d.text((M, y), "Spain swings right · Iran claims 2 more tankers hit Hormuz mines · Zelensky offers a front-line ceasefire",
           font=SERIF_I(16), fill=P["accent"])
    y += 24
    # UTC timeline strip
    d.rectangle([0, y, W, y + 20], fill="#111111")
    tl = "SUNDAY IN UTC   11:00  Swiss polls shut    15:47  Cygnus lifts off    19:00  Spain polls shut    21:21  Shenzhou lands    22:00  Davis Cup    22:00  Ecuador polls shut"
    d.text((M, y + 10), tl, font=SANS_B(10), fill="white", anchor="lm")
    y += 24
    if cfg.get("stat_row"):
        # six big-number boxes (rank-3 style)
        stats6 = [("186", "of 350 seats: PP + Vox"), ("2", "more tankers mined in Hormuz"),
                  ("140", "drones at Ukraine; 101 downed"), ("11", "coal miners shot in Pakistan"),
                  ("5,000+", "US flights delayed by storms"), ("4th", "Davis Cup in a row for Italy")]
        bw6 = (W - 2*M - 5*6) // 6
        for i, (num, lab) in enumerate(stats6):
            bx = M + i * (bw6 + 6)
            d.rectangle([bx, y, bx + bw6, y + 40], fill=P["card_bg"], outline=P["line"], width=1)
            d.text((bx + 6, y + 4), num, font=SERIF_B(20), fill=P["accent"])
            d.text((bx + 6, y + 28), lab, font=SANS(8), fill=P["muted"])
        y += 46
    if cfg.get("region_bar"):
        from collections import Counter
        cnt = Counter(REGION_OF.values())
        short = {"W. Europe": "W.Eur", "E. Europe": "E.Eur", "Russia-Ukraine": "Rus-Ukr",
                 "Middle East": "M.East", "N. Africa": "N.Afr", "Sub-Saharan Africa": "Sub-Sah",
                 "S. Asia": "S.Asia", "E. Asia": "E.Asia", "SE Asia": "SE.Asia", "Oceania": "Oceania",
                 "N. America": "N.Am", "C. Am.–Carib.": "C.Am", "S. America": "S.Am",
                 "Central Asia": "C.Asia", "Space": "Space"}
        parts = " · ".join(f"{short[r]} {cnt.get(r, 0)}" for r in REGIONS)
        d.rectangle([0, y, W, y + 18], fill=P["navy"])
        d.text((M, y + 9), "15 REGIONS", font=SANS_B(9), fill="#ffd966", anchor="lm")
        d.text((M + 92, y + 9), parts, font=SANS(8), fill="white", anchor="lm")
        y += 22
    top_y = y
    lead_h = cfg.get("lead_h", 170)
    lead_w = cfg.get("lead_w", 648)
    map_x = M + lead_w + 8
    map_w = W - M - map_x
    # ---- lead card (Spain) + map
    lead = CARDS[0]
    d.rectangle([M, y, M + lead_w, y + lead_h], fill=P["card_bg"], outline=P["line"], width=1)
    # lead scene top-left
    sw, sh = 210, 92
    scene(d, [M + 8, y + 26, M + 8 + sw, y + 26 + sh], "parliament", P)
    d.text((M + 8, y + 26 + sh + 4), "Reports: turnout over 79%, highest since 1982",
           font=SANS(9), fill=P["muted"])
    d.ellipse([M + 4, y + 2, M + 22, y + 20], fill=P["accent"])
    d.text((M + 13, y + 11), "1", font=SANS_B(12), fill="white", anchor="mm")
    tx = M + 8 + sw + 12
    d.text((tx, y + 6), "MADRID · EUROPE · ELECTION", font=SANS_B(11), fill=P["accent"])
    badge(d, M + lead_w - 92, y + 5, "OFFICIAL", P)
    head_lines = fit_lines(d, lead["head"], SERIF_B(24), lead_w - (sw + 28), 3)
    hy = y + 24
    for ln in head_lines:
        d.text((tx, hy), ln, font=SERIF_B(24), fill=P["ink"]); hy += 27
    # seat bar
    by = y + 104
    d.text((tx, by), "SEATS IN CONGRESS · 99.7% COUNTED · INTERIOR MINISTRY", font=SANS_B(9), fill=P["muted"])
    bx = tx; bw = lead_w - (sw + 28) - 8; bh = 12
    segs = [("PP 132 + UPN 2", 134, "#2f5fb3"), ("Vox 52", 52, "#3d9b4f"), ("Others 48", 48, "#9aa0a6"), ("PSOE 116", 116, "#c0392b")]
    cx0 = bx
    for lab, n, col in segs:
        wseg = bw * n / 350
        d.rectangle([cx0, by + 13, cx0 + wseg, by + 13 + bh], fill=col)
        cx0 += wseg
    d.text((bx, by + 28), "PP + ally UPN + Vox = 186 of 350 seats · a majority is 176", font=SANS_B(10), fill=P["ink"])
    d.text((bx, by + 42), "WHY IT MATTERS", font=SANS_B(10), fill=P["accent"])
    d.text((bx + 108, by + 42), "Ends Sánchez's 8 years in power; Congress meets 23 Dec.",
           font=SANS(10), fill=P["ink"])
    d.text((tx, y + lead_h - 12), "Sun 29 Nov · Interior Ministry · RTE · CNN · France 24",
           font=SANS(8), fill=P["muted"])
    # map card
    d.rectangle([map_x, y, map_x + map_w, y + lead_h], fill=P["card_bg"], outline=P["line"], width=1)
    d.text((map_x + 8, y + 6), "WHERE IT HAPPENED", font=SANS_B(11), fill=P["ink"])
    d.text((map_x + map_w - 8, y + 6), "pins = picture numbers", font=SANS(9), fill=P["muted"], anchor="ra")
    draw_map(d, [map_x + 6, y + 24, map_x + map_w - 6, y + lead_h - 46], P)
    d.text((map_x + 8, y + lead_h - 42), "1 Madrid  2 Hormuz  3 Kyiv  4 Inner Mongolia  5 Bern  6 Jerusalem",
           font=SANS(8), fill=P["muted"])
    d.text((map_x + 8, y + lead_h - 30), "7 Kohlu  8 W. Kordofan  9 Crete  10 Shariatpur  11 Bologna  12 Quito",
           font=SANS(8), fill=P["muted"])
    d.text((map_x + 8, y + lead_h - 18), "13 Canaveral  14 Aleutians  15 Mandalay  16 Sydney",
           font=SANS(8), fill=P["muted"])
    y += lead_h + 6
    # ---- picture cards grid (2..16), 5 cols x 3 rows
    cards = CARDS[1:]
    cols = cfg.get("cols", 5)
    cw = (W - 2*M - (cols - 1) * 6) // cols
    ch = cfg.get("card_h", 166)
    for idx, c in enumerate(cards):
        r, col = divmod(idx, cols)
        cx0 = M + col * (cw + 6)
        cy0 = y + r * (ch + 5)
        d.rectangle([cx0, cy0, cx0 + cw, cy0 + ch], fill=P["card_bg"], outline=P["line"], width=1)
        # number chip + scene
        d.ellipse([cx0 + 4, cy0 + 3, cx0 + 20, cy0 + 19], fill=P["accent"])
        d.text((cx0 + 12, cy0 + 11), str(c["n"]), font=SANS_B(10), fill="white", anchor="mm")
        sh2 = 56 if cfg.get("roomy") else (34 if cfg.get("compact") else 40)
        scene(d, [cx0 + 4, cy0 + 22, cx0 + cw - 4, cy0 + 22 + sh2], c["scene"], P)
        # tag chip top-right of scene
        tf = SANS_B(8)
        tw = d.textlength(c["tag"], font=tf) + 8
        d.rectangle([cx0 + cw - 4 - tw, cy0 + 22, cx0 + cw - 4, cy0 + 22 + 13], fill="#111111")
        d.text((cx0 + cw - 4 - tw/2, cy0 + 28), c["tag"], font=tf, fill="white", anchor="mm")
        ty = cy0 + 22 + sh2 + 4
        badge(d, cx0 + 4, ty, c["status"], P)
        d.text((cx0 + 4, ty + 16), f"{c['place']} · {c['region'].upper()}",
               font=SANS_B(8), fill=P["accent"])
        hl = fit_lines(d, c["head"], SANS_B(12), cw - 8, 2 if cfg.get("compact") else 3)
        hy2 = ty + 27
        for ln in hl:
            d.text((cx0 + 4, hy2), ln, font=SANS_B(12), fill=P["ink"]); hy2 += 13
        if not cfg.get("compact"):
            bl = fit_lines(d, c["body"], SANS(9), cw - 8, 3 if cfg.get("roomy") else 2)
            for ln in bl:
                d.text((cx0 + 4, hy2), ln, font=SANS(9), fill="#222222"); hy2 += 11
            d.text((cx0 + 4, cy0 + ch - 10), f"Sun 29 Nov · {c['src']}",
                   font=SANS(7.5), fill=P["muted"])
    rows = math.ceil(len(cards) / cols)
    y += rows * (ch + 5) - 5 + 6
    # ---- ALSO list
    d.text((M, y), "ALSO ON SUNDAY 29 NOVEMBER", font=SANS_B(12), fill=P["accent"])
    d.text((M + 268, y), "34 more stories, each with its source", font=SERIF_I(11), fill=P["muted"])
    y += 16
    lcols = cfg.get("list_cols", 3)
    lw = (W - 2*M - (lcols - 1) * 14) // lcols
    per = math.ceil(len(LIST) / lcols)
    lf = SANS(10)
    for ci in range(lcols):
        chunk = LIST[ci*per:(ci+1)*per]
        lx = M + ci * (lw + 14)
        ly = y
        for n, t, s in chunk:
            line = f"{n}  {t}  ({s})"
            while d.textlength(line, font=lf) > lw and len(line) > 10:
                line = line[:-2] + "…"
            d.text((lx, ly), line, font=lf, fill="#222222")
            ly += 10
    y += per * 10 + 4
    # ---- DATE CHECK (full width, red border)
    d.rectangle([M, y, W - M, y + 32], outline=P["accent"], width=2)
    d.rectangle([M + 2, y + 2, M + 92, y + 30], fill=P["accent"])
    d.text((M + 8, y + 6), "DATE CHECK", font=SANS_B(11), fill="white")
    d.text((M + 100, y + 4), "Not Sunday's news:  Sat 28: Taiwan votes + final count · Victoria votes · Kunar blast · Myanmar air strikes · LA M5.0 quake · Libertadores final · Falklands ruling.",
           font=SANS_B(9), fill=P["ink"])
    d.text((M + 100, y + 18), "Mon 30: Mexico M6.8 quake · Duterte trial · Houthi strikes.  Wed 25: Karachi building collapse.  Every story above happened, or was first reported, on Sunday 29 Nov 2026.",
           font=SANS(9), fill=P["ink"])
    y += 38
    # ---- footer legend
    lx = M
    for st in ["OFFICIAL", "CONFIRMED", "REPORTED", "CLAIM"]:
        tw = badge(d, lx, y, st, P)
        lx += tw + 4
        lab = {"OFFICIAL": "an authority's word", "CONFIRMED": "2+ outlets",
               "REPORTED": "witnesses or one outlet", "CLAIM": "one side, unverified"}[st]
        d.text((lx, y + 2), lab, font=SANS(8), fill=P["muted"])
        lx += d.textlength(lab, font=SANS(8)) + 12
    d.text((W - M, y + 2), "Times are UTC · “Sun 29 Nov” = hour not reported · all scenes are drawn",
           font=SANS(8), fill=P["muted"], anchor="ra")
    y += 18
    img.save(outpath, optimize=True)
    print(outpath, "final y =", y, "of", H, "size =", os.path.getsize(outpath))
    return y

VARIANTS = {
 "v1_broadsheet": dict(),
 "v2_statboxes": dict(stat_row=True, title_size=48, lead_h=160, card_h=158, list_cols=4),
 "v3_regionbar": dict(region_bar=True, title_size=50, lead_h=162, card_h=160, list_cols=4),
 "v4_dark": dict(palette=dict(paper="#101820", ink="#f2ede2", card_bg="#1c2836", line="#445566", muted="#aab4c0", navy="#0a1420", accent="#e05a4e")),
 "v5_narrowlead": dict(lead_w=600, lead_h=166),
 "v6_4col": dict(cols=4, card_h=120, lead_h=162, compact=True),
 "v7_teal": dict(palette=dict(accent="#0e6b6b", navy="#0b2e2e")),
 "v8_compact": dict(title_size=48, lead_h=164, card_h=172, list_cols=4, roomy=True),
 "v9_widelead": dict(lead_w=700, lead_h=172, card_h=156),
 "v10_gold": dict(palette=dict(accent="#8a6d00", navy="#1a1a2e", paper="#fbf7ec")),
}

if __name__ == "__main__":
    which = sys.argv[1:] or list(VARIANTS)
    outdir = sys.argv[0] and os.path.join(os.path.dirname(os.path.abspath(__file__)), "variants")
    os.makedirs(outdir, exist_ok=True)
    for name in which:
        render(VARIANTS[name], os.path.join(outdir, name + ".png"))
