#!/usr/bin/env python3
"""Render entry.png: Thursday 3 December 2026 broadsheet, seed b70 geometry.
Right-aligned cream masthead, lead order 2-1-5, map bottom-left,
ALSO two columns centre/right, DATE CHECK full-width bottom strip."""
import random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (246, 240, 224); INK = (24, 22, 20); NAVY = (18, 38, 74)
TEAL = (10, 92, 96); CRIM = (168, 24, 38); GOLD = (196, 138, 28)
PAPER = (252, 249, 240); GREY = (92, 88, 80); SKY = (168, 202, 220)
rng = random.Random(70)
img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
SER = "DejaVuSerif-Bold.ttf"; SERI = "DejaVuSerif.ttf"
SAN = "DejaVuSans.ttf"; SANB = "DejaVuSans-Bold.ttf"

def wrap(text, font, width):
    lines, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

# id, kicker, headline, body, source, badge, why(or "")
CARDS = {
 1: ("UKRAINE · WAR", "Russian missile hits Kyiv mall roof, 4 dead",
     "Thursday strike on Obolon mall; Wednesday barrage killed 25, hit German embassy + National Opera, 90+ wounded.",
     "BBC · Reuters", "CONFIRMED", "Capital under repeated fire."),
 2: ("NEPAL · DISASTER", "Nepal declares 3,915 missing dead; toll 5,366",
     "August glacial flood: 1,370 still missing, 33,000 affected, rebuild cost $4.77bn, officials say.",
     "Reuters · AP", "OFFICIAL", "One of Asia's deadliest floods."),
 3: ("IRAN · ENERGY", "CLAIM: tanker mined in Strait of Hormuz",
     "IRGC claims it laid mines; US officials deny any ship was hit, main lane clear. Oil fell 2.6% to $84.72.",
     "Reuters", "CLAIM", ""),
 4: ("CHINA · NORTH KOREA", "Kim ends rare China visit, armoured train home",
     "Kim Jong Un left after tea with Xi in Tianjin, ending a rare state visit to Beijing.",
     "Yonhap · Reuters", "REPORTED", ""),
 5: ("MARKETS · CRYPTO", "Bitcoin plunges 14%; crypto below $2 trillion",
     "Selloff after NSA warning that AI + quantum computing could break current encryption.",
     "Reuters · BBC", "CONFIRMED", "Encryption fear hits markets."),
 6: ("SOUTH KOREA · COURTS", "Kim Keon Hee 5-year sentence upheld Thursday",
     "Supreme Court upheld the term; her total sentence now stands at 9 years.",
     "Reuters · AP", "CONFIRMED", ""),
 7: ("SPACE · SCIENCE", "Europa Clipper swings past Earth 20:14 UTC",
     "Flyby ±3,200 km over Atlantic west of Africa, stealing speed for the voyage to Jupiter.",
     "NASA JPL · BBC Sky at Night", "TODAY", ""),
 8: ("GLOBAL · CLIMATE", "Strongest El Niño since 1950, WMO warns",
     "Event under way, to last until March, with heat + flood risk worldwide.",
     "Reuters · UN", "OFFICIAL", ""),
 9: ("GAZA · AID", "Winter storm floods 20,000+ tents in Gaza",
     "4,902 families at 67 sites; five children drowned in Khan Younis; 1.4m people live in tents.",
     "UN OCHA · CARE", "REPORTED", ""),
 10: ("INDIA · POLITICS", "India passes 850-seat delimitation 177–65",
      "Package includes 33% women's quota for the 2029 general election.",
      "Hindu BusinessLine · ANI", "CONFIRMED", ""),
 11: ("EUROPE · DEFENCE", "Denmark joins French nuclear umbrella",
      "Frederiksen + Macron sign deterrence declaration in Paris; no French weapons stationed in Denmark, Paris keeps full control.",
      "Reuters · Élysée", "OFFICIAL", ""),
 12: ("BRITAIN · CYBER", "UK bans hospitals, schools paying ransomware",
      "Public bodies must not pay hackers; big firms report attacks in 72 hours.",
      "Reuters · BBC", "OFFICIAL", ""),
 13: ("SAUDI ARABIA · SYRIA", "Syrian navy chief dies at Saudi base",
      "Both capitals call it a training accident, joint probe; Syrian sources blame Houthi strike, 4 wounded in Riyadh.",
      "AP · Reuters", "REPORTED", ""),
}
ALSO = [
 "El Salvador forces move against gangs — France 24",
 "Pope condemns West Bank church arson — AP",
 "Nvidia's Huang grilled by Senate on AI chips — AP",
 "Gaza force named: Morocco, Kosovo, Albania join — Reuters",
 "Vatican report blames Church over abuse victims — Reuters",
 "Yamal out until 2027, hamstring injury — Reuters",
 "Nobel peace chair removed, first in 125 years — BBC",
 "Sudan: 19m acutely hungry, UN warns — UN",
 "Japan rejects China East China Sea claim — SCMP",
 "Eisenkot coalition talks snag on two rabbis — AP",
 "Brent settles at $95.53 — Markets",
 "Sri Lanka flood toll reaches 355 — Wires",
 "Chess: Gukesh–Sindarov 4.5–2.5 — Chess Wires",
 "Fort Hood execution lane cleared — AP",
 "Mackay quake M5.3, Queensland, 02:21 UTC — 9 News",
 "Haaland 100th home goal for City; Leeds 2–0 — Reuters",
 "Dončić 45-pt triple-double, Lakers win 129–123 — FLM",
 "Hyland 0.6s buzzer-beater, Wolves rally 24 — FLM",
 "Snooker Trump 6–2, Wu 6–5 Ding — Sportradar",
 "Knight Riders chase 155, win by 4 wkts — Sportradar",
 "Dow closes up 322, seventh straight rise — Reuters",
 "Gold rises 1.6% to $3,662/oz — Reuters",
 "Sensex falls 263, third session, before RBI — HBL",
 "Safran buys control of Theon for €3.9bn — Reuters",
 "Hershey buys BUILT Brands for $2.8bn — Reuters",
 "Tech Mahindra puts Gemini AI on 50,000 staff — PRN",
 "Brain-protein ageing + APOE study — Mayo · Neuron",
 "Colorado blizzard warning, 5–10in on I-25 — NWS",
]
DATECHECK = ["Mauritania migrant boat sank 30 Nov (toll 1–2 Dec)",
 "Copernicus November heat record +2.05°C (2 Dec)",
 "Spotify Wrapped / Bad Bunny (2 Dec)", "Warren Buffett dies aged 96 (1 Dec)",
 "Michael Caine dies aged 93 (1 Dec)", "Kim Jong Un arrived Beijing (1 Dec)",
 "FAO food-price report (2 Dec)"]

ACCENT = {1: CRIM, 2: TEAL, 3: NAVY, 4: (70, 70, 78), 5: GOLD, 6: (96, 60, 130),
          7: (30, 40, 110), 8: (206, 96, 20), 9: (70, 110, 150), 10: (20, 120, 70),
          11: (40, 70, 160), 12: (16, 90, 60), 13: (120, 80, 30)}

def scene(cid, x, y, w, h):
    a = ACCENT[cid]
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 236))
    cx, cy = x + w // 2, y + h // 2
    if cid == 1:  # mall + smoke + missile trail
        d.rectangle([x+14, y+h-26, x+w-30, y+h-4], fill=(150,160,170))
        for i in range(5): d.rectangle([x+20+i*22, y+h-20, x+34+i*22, y+h-8], fill=SKY)
        d.line([x+w-8, y+4, cx+10, y+h-24], fill=CRIM, width=3)
        for i in range(4): d.ellipse([cx-6+i*9, y+4+i*3, cx+10+i*9, y+18+i*3], fill=(120,120,120))
    elif cid == 2:  # peaks + flood + tents
        d.polygon([(x+8,y+h-6),(x+52,y+6),(x+96,y+h-6)], fill=(110,130,150))
        d.polygon([(x+60,y+h-6),(x+104,y+12),(x+148,y+h-6)], fill=(90,115,140))
        d.rectangle([x, y+h-14, x+w, y+h], fill=(60,130,190))
        for i in range(3): d.polygon([(x+w-70+i*22,y+h-14),(x+w-60+i*22,y+h-26),(x+w-50+i*22,y+h-14)], fill=(240,240,230))
    elif cid == 3:  # tanker + mine
        d.polygon([(x+16,y+h-16),(x+w-40,y+h-16),(x+w-58,y+h-4),(x+30,y+h-4)], fill=(50,60,80))
        d.rectangle([x+40, y+h-28, x+90, y+h-16], fill=CRIM)
        d.ellipse([x+w-34, y+h-24, x+w-14, y+h-4], fill=INK)
        for dx, dy in [(-8,0),(8,0),(0,-8),(0,8)]:
            d.line([x+w-24, y+h-14, x+w-24+dx*2, y+h-14+dy*2], fill=INK, width=2)
        for i in range(4): d.arc([x+10+i*34, y+h-10, x+40+i*34, y+h+4], 180, 360, fill=(60,130,190), width=2)
    elif cid == 4:  # armoured train
        d.rectangle([x+18, y+h-30, x+w-18, y+h-10], fill=(60,64,72))
        d.polygon([(x+w-18,y+h-30),(x+w-2,y+h-14),(x+w-18,y+h-10)], fill=(40,44,52))
        for i in range(6): d.rectangle([x+26+i*24, y+h-26, x+40+i*24, y+h-17], fill=(240,220,150))
        d.line([x+6, y+h-6, x+w-4, y+h-6], fill=INK, width=3)
    elif cid == 5:  # coin + falling chart
        d.ellipse([cx-52, y+3, cx-8, y+h-3], fill=GOLD, outline=(150,100,10), width=2)
        text(cx-30, cy, "₿", F(SANB, 26), (90,60,0), "mm")
        pts = [(cx+2,y+8),(cx+22,y+16),(cx+36,y+12),(cx+58,y+h-8)]
        d.line(pts, fill=CRIM, width=3)
        d.polygon([(cx+58,y+h-8),(cx+46,y+h-10),(cx+54,y+h-20)], fill=CRIM)
    elif cid == 6:  # courthouse + gavel
        d.polygon([(x+22,y+16),(cx-8,y+4),(x+w-60,y+16)], fill=(150,140,125))
        for i in range(4): d.rectangle([x+30+i*26, y+18, x+38+i*26, y+h-8], fill=(190,180,160))
        d.rectangle([x+20, y+h-8, x+w-58, y+h-3], fill=(130,120,105))
        d.line([x+w-44, y+h-6, x+w-18, y+12], fill=(120,80,40), width=5)
        d.rectangle([x+w-30, y+4, x+w-8, y+16], fill=(90,58,28))
    elif cid == 7:  # spacecraft + earth + arc
        d.ellipse([x+w-52, y+6, x+w-12, y+h-6], fill=(60,120,200))
        d.ellipse([x+w-44, y+14, x+w-26, y+28], fill=(80,170,90))
        d.arc([x+6, y-16, x+w-6, y+h+22], 300, 70, fill=GOLD, width=2)
        d.rectangle([x+30, cy-5, x+62, cy+5], fill=(200,205,215))
        d.rectangle([x+8, cy-11, x+28, cy+11], fill=(50,80,170))
        d.rectangle([x+64, cy-11, x+84, cy+11], fill=(50,80,170))
    elif cid == 8:  # sun + pacific wave
        d.ellipse([x+16, y+4, x+52, y+40], fill=(240,170,30))
        for ang in range(0, 360, 45):
            import math
            d.line([x+34+22*math.cos(math.radians(ang)), y+22+22*math.sin(math.radians(ang)),
                    x+34+30*math.cos(math.radians(ang)), y+22+30*math.sin(math.radians(ang))], fill=(230,140,20), width=3)
        for r in range(3):
            pts = [(x+64+i*8, y+16+r*11+ (5 if i % 2 else -5)) for i in range(12)]
            d.line(pts, fill=(40,110,190), width=3)
    elif cid == 9:  # tents + puddles
        for i in range(4):
            tx = x + 12 + i * 38
            d.polygon([(tx,y+h-12),(tx+16,y+h-34),(tx+32,y+h-12)], fill=(235,232,220), outline=GREY)
        d.ellipse([x+16, y+h-12, x+90, y+h-2], fill=(90,150,200))
        d.ellipse([x+w-96, y+h-11, x+w-20, y+h-2], fill=(90,150,200))
        for i in range(8): d.line([x+14+i*20, y+4, x+10+i*20, y+14], fill=(90,140,190), width=2)
    elif cid == 10:  # parliament dome
        d.rectangle([x+24, y+h-20, x+w-24, y+h-4], fill=(200,170,140))
        d.pieslice([cx-30, y+2, cx+30, y+44], 180, 360, fill=(170,90,50))
        d.line([cx, y+2, cx, y-2], fill=INK, width=2)
        for i in range(6): d.rectangle([x+34+i*24, y+h-17, x+40+i*24, y+h-6], fill=(120,90,60))
    elif cid == 11:  # umbrella over europe blob
        d.pieslice([cx-58, y-6, cx+58, y+52], 180, 360, fill=(40,70,160))
        d.line([cx, y+20, cx, y+h-6], fill=INK, width=3)
        d.arc([cx, y+h-16, cx+18, y+h-2], 0, 180, fill=INK, width=3)
        d.polygon([(x+30,y+h-4),(x+70,y+h-16),(x+120,y+h-10),(x+w-30,y+h-4)], fill=(150,190,140))
    elif cid == 12:  # shield + padlock
        d.polygon([(cx-26,y+4),(cx+26,y+4),(cx+26,y+24),(cx,y+h-3),(cx-26,y+24)], fill=(16,90,60))
        d.rectangle([cx-11, cy-2, cx+11, cy+16], fill=GOLD)
        d.arc([cx-8, cy-14, cx+8, cy+2], 180, 360, fill=GOLD, width=4)
        d.ellipse([cx-3, cy+3, cx+3, cy+9], fill=INK)
    else:  # warship + anchor
        d.polygon([(x+14,y+h-18),(x+w-52,y+h-18),(x+w-70,y+h-5),(x+28,y+h-5)], fill=(70,84,100))
        d.rectangle([x+52, y+h-32, x+96, y+h-18], fill=(90,104,120))
        d.line([x+74, y+h-32, x+74, y+6], fill=INK, width=2)
        ax = x + w - 26
        d.ellipse([ax-5, y+6, ax+5, y+16], outline=INK, width=2)
        d.line([ax, y+16, ax, y+h-8], fill=INK, width=3)
        d.arc([ax-13, y+h-24, ax+13, y+h-2], 20, 160, fill=INK, width=3)

def card(cid, x, y, w, h, lead=False):
    kick, head, body, src, badge, why = CARDS[cid]
    d.rectangle([x, y, x+w, y+h], fill=PAPER, outline=(190,182,164), width=1)
    d.rectangle([x, y, x+5, y+h], fill=ACCENT[cid])
    sh = 46 if lead else 40
    scene(cid, x+5, y, w-5, sh)
    d.ellipse([x+9, y+4, x+31, y+26], fill=CRIM)
    text(x+20, y+15, str(cid), F(SANB, 13), (255,255,255), "mm")
    ty = y + sh + 3
    text(x+11, ty, kick, F(SANB, 9 if not lead else 10), ACCENT[cid]); ty += 13
    hf = F(SER, 16 if lead else 12)
    for ln in wrap(head, hf, w-20)[:3]:
        text(x+11, ty, ln, hf); ty += 19 if lead else 15
    bf = F(SAN, 11 if lead else 10)
    for ln in wrap(body, bf, w-20)[:4]:
        text(x+11, ty, ln, bf, (52,50,46)); ty += 13
    if why:
        text(x+11, y+h-30, "WHY: " + why, F(SANB, 10), CRIM)
    text(x+11, y+h-16, src, F(SAN, 9), GREY)
    bw = d.textlength(badge, font=F(SANB, 8)) + 10
    d.rectangle([x+w-bw-6, y+h-17, x+w-6, y+h-4], fill=NAVY if badge != "CLAIM" else CRIM)
    text(x+w-bw//2-6, y+h-10, badge, F(SANB, 8), (255,255,255), "mm")

# rough continent polygons (lon, lat)
LAND = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,62),(-78,58),(-65,50),(-60,46),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,15),(-83,9),(-78,7),(-83,15),(-87,21),(-90,21),(-97,16),(-105,20),(-110,24),(-114,30),(-120,34),(-124,42),(-124,48),(-132,56),(-150,60),(-165,60)],
 [(-78,7),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-40,-22),(-48,-28),(-57,-35),(-65,-41),(-68,-50),(-70,-54),(-74,-50),(-73,-40),(-72,-30),(-70,-20),(-75,-15),(-80,-5)],
 [(-17,15),(-10,31),(0,36),(10,37),(20,32),(32,31),(35,28),(38,22),(43,12),(51,12),(48,5),(42,-2),(40,-12),(36,-20),(33,-27),(26,-34),(19,-35),(14,-25),(12,-15),(13,-5),(9,4),(-8,5),(-16,12)],
 [(-10,36),(-9,43),(-2,49),(0,51),(5,53),(8,55),(8,57),(12,56),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(80,73),(105,77),(130,72),(155,70),(178,66),(170,60),(158,52),(142,50),(140,40),(129,33),(122,31),(120,25),(108,15),(104,8),(100,6),(98,12),(92,16),(89,22),(80,13),(77,8),(72,20),(66,25),(57,27),(52,26),(48,30),(44,29),(39,21),(35,29),(30,36),(27,37),(22,37),(19,40),(12,44),(7,44),(3,43),(-2,37)],
 [(113,-22),(114,-32),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(147,-38),(150,-37),(153,-28),(153,-22),(146,-19),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(117,-20)],
]
PINS = {1:(30.5,50.4),2:(84,28),3:(56.5,26.5),4:(121,44),5:(-40,15),6:(130,34),
        7:(-25,5),8:(-150,-5),9:(34.3,31.4),10:(78,21),11:(12,52),12:(-2,53),13:(45,24)}

def in_poly(lon, lat, poly):
    inside = False; j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]; xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and (lon < (xj-xi)*(lat-yi)/(yj-yi)+xi):
            inside = not inside
        j = i
    return inside

def world_map(x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=(214,228,238), outline=NAVY, width=1)
    text(x+8, y+5, "WHERE IT HAPPENED · PINS 1–13", F(SANB, 10), NAVY)
    mx, my, mw, mh = x+6, y+24, w-12, h-30
    lon = -180
    while lon <= 180:
        lat = -58
        while lat <= 78:
            if any(in_poly(lon, lat, p) for p in LAND):
                px = mx + (lon+180)/360*mw; py = my + (78-lat)/136*mh
                d.ellipse([px-1.6, py-1.6, px+1.6, py+1.6], fill=(96,128,96))
            lat += 4.2
        lon += 4.2
    for cid, (lo, la) in PINS.items():
        px = mx + (lo+180)/360*mw; py = my + (78-la)/136*mh
        d.ellipse([px-8, py-8, px+8, py+8], fill=CRIM, outline=(255,255,255), width=1)
        text(px, py, str(cid), F(SANB, 9), (255,255,255), "mm")

# ---- masthead: navy ribbon, cream giant date right-aligned, crimson rule
d.rectangle([0, 0, W, 24], fill=NAVY)
text(14, 5, "THE WORLD IN ONE PAGE", F(SANB, 12), (255,255,255))
text(W-14, 5, "41 STORIES · 13 CARDS + 28 ALSO", F(SANB, 12), GOLD, "ra")
text(W-16, 30, "THURSDAY", F(SANB, 15), CRIM, "ra")
text(W-14, 46, "3 DECEMBER 2026", F(SER, 58), INK, "ra")
text(16, 44, "World news\nsummed up\nin one image", F(SERI, 17), NAVY)
d.rectangle([0, 112, W, 118], fill=CRIM)
# ticker (teal, seed-b70 order)
d.rectangle([0, 118, W, 140], fill=TEAL)
text(12, 122, "KYIV MALL HIT · NEPAL TOLL 5,366 · BITCOIN −14% · HORMUZ CLAIM · EL NIÑO STRONGEST SINCE 1950",
     F(SANB, 13), (255,255,255))
# numbers strip
NUMS = [("5,366", "Nepal dead"), ("−14%", "Bitcoin day"), ("$84.72", "oil after claim"),
        ("20:14", "Clipper UTC"), ("850", "India seats"), ("1.4m", "in Gaza tents")]
nw = (W - 24) // 6
for i, (n, lab) in enumerate(NUMS):
    x = 12 + i * nw
    d.rectangle([x, 146, x+nw-6, 182], fill=NAVY if i % 2 == 0 else (36,58,96))
    text(x+(nw-6)//2, 149, n, F(SER, 19), (255,255,255), "ma")
    text(x+(nw-6)//2, 170, lab, F(SAN, 9), (210,220,235), "ma")
# timeline honest
text(12, 186, "TIMELINE UTC:  02:21 Mackay M5.3 quake  ·  daytime Kyiv / Nepal / markets  ·  20:14 Europa Clipper flyby",
     F(SANB, 11), NAVY)
# cards: lead 2-1-5, then permuted rows
y = 206
for i, cid in enumerate([2, 1, 5]):
    card(cid, 12 + i*334, y, 326, 176, lead=True)
y += 182
for i, cid in enumerate([9, 3, 7, 8, 4]):
    card(cid, 12 + i*201, y, 195, 158)
y += 164
for i, cid in enumerate([13, 11, 6, 12, 10]):
    card(cid, 12 + i*201, y, 195, 158)
y += 166  # 718
# bottom: map left, ALSO 2 cols
world_map(12, y, 330, 196)
text(356, y, "ALSO TODAY · 14–41", F(SER, 15), CRIM)
for i, s in enumerate(ALSO):
    col, row = divmod(i, 14)
    x = 356 + col * 332
    yy = y + 23 + row * 12
    text(x, yy, f"{14+i}.", F(SANB, 10), CRIM)
    text(x+28, yy, s, F(SAN, 10.5) if False else F(SAN, 10), INK)
# DATE CHECK full-width strip
dy = 918
d.rectangle([12, dy, W-12, 1012], fill=(252,238,232), outline=CRIM, width=2)
text(22, dy+6, "DATE CHECK — NOT 3 DECEMBER, DELIBERATELY LEFT OUT:", F(SANB, 12), CRIM)
for i, s in enumerate(DATECHECK):
    col, row = divmod(i, 4)
    text(22 + col*500, dy+27+row*16, "✕ " + s, F(SAN, 11), (90,30,30))
text(W-22, dy+62, "Sources on every card · claims labelled", F(SANI if False else SAN, 10), GREY, "ra")
img.save("entry.png", optimize=True)
print("saved entry.png")
