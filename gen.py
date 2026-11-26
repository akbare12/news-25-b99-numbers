#!/usr/bin/env python3
"""Render the b99 NUMBERS front page for news-image-20261125 (1024x1024).

Build-time renderer only. main.py (stdlib-only) copies the rendered
entry.png to MAKEFUN_OUTPUT_DIR. All facts are from the 25 Nov 2026
canon (KANON-20261125.md + KANON-ADDENDUM-B5.md).
Certainty letters: C = CONFIRMED, R = REPORTED, CL = CLAIMED.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (176, 30, 36)
BLUE = (29, 78, 137)
GOLD = (198, 148, 32)
TEAL = (14, 110, 110)
GREY = (90, 88, 80)
LIGHT = (255, 255, 255)
DARKBLUE = (16, 42, 67)

FD = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False, serif=False):
    if serif:
        name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    elif bold:
        name = "DejaVuSans-Bold.ttf"
    else:
        name = "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FD, name), size)


def wrap(d, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, fnt, maxw, fill=INK, lh=None, max_lines=None):
    lines = wrap(d, text, fnt, maxw)
    if max_lines is not None:
        assert len(lines) <= max_lines, "OVERFLOW %r -> %d lines" % (text, len(lines))
    lh = lh or int(fnt.size * 1.22)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=fnt, fill=fill)
    return y + len(lines) * lh


def badge(d, x, y, text, fnt, fill=RED, fg=LIGHT, pad=7):
    """Number badge fully inside its scene: pad from text, caller insets it."""
    tw = d.textlength(text, font=fnt)
    th = fnt.size
    d.rounded_rectangle([x, y, x + tw + 2 * pad, y + th + 2 * pad - 2],
                        radius=9, fill=fill)
    d.text((x + pad, y + pad - 2), text, font=fnt, fill=fg)
    return tw + 2 * pad, th + 2 * pad - 2


def cert_chip(d, x, y, cert):
    fnt = font(11, bold=True)
    d.text((x, y), "[" + cert + "]", font=fnt, fill=RED)


# ---------------- DATA: 50 stories, 10 regions ----------------
# region codes: NA North America, EA East Asia, SA South America,
# AF Africa, SEA Southeast Asia, OC Oceania, EU Europe, ME Middle East,
# SAS South Asia, SP Space
HEROES = [
    dict(badge="20%", cert="C", region="NA", scene="tariff",
         head="TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
         deck="China faces 20% after an 8-month probe; EU capped at 15%.",
         why="WHY IT MATTERS: The day's biggest trade shock."),
    dict(badge="-6.16%", cert="C", region="EA", scene="chart",
         head="KOSPI CRASHES 6.16% AS AI SELL-OFF SPREADS",
         deck="Samsung -9.87%, SK Hynix -11.05%; circuit breaker trips.",
         why="WHY IT MATTERS: A day of AI gains wiped out."),
    dict(badge="08:18", cert="C", region="SP", scene="rocket",
         head="SHENZHOU-24 DOCKS; FIRST FOREIGNER ABOARD TIANGONG",
         deck="Pakistan's Muhammad Zeeshan Ali, 40, joins China's station.",
         why="WHY IT MATTERS: A first for Tiangong and Pakistan."),
]

CARDS = [
    dict(badge="4 DEAD", cert="C", region="ME", scene="gaza",
         head="GAZA: ISRAEL KILLS HAMAS SECURITY CHIEF",
         deck="Col. Abuelouf, his wife and two daughters die in Shati strike."),
    dict(badge="31 DEAD", cert="R", region="AF", scene="fire",
         head="CAIRO: FUEL TANKER FIRE KILLS 31",
         deck="Blaze on the Ring Road in Warraq spreads to 27 vehicles."),
    dict(badge="76 FREED", cert="C", region="SA", scene="hostage",
         head="CARTAGENA: ALL 76 HOSTAGES FREED",
         deck="Troops storm an Exito supermarket after an 18-hour siege."),
    dict(badge="9 DEAD", cert="R", region="SEA", scene="mine",
         head="BOGOR: 9 DEAD IN FLOODED GOLD MINE",
         deck="17 miners still trapped in a 100-metre shaft near Pongkor."),
    dict(badge="$740M", cert="C", region="OC", scene="treaty",
         head="AUSTRALIA SIGNS SECURITY PACT WITH SOLOMONS",
         deck="$740m over 10 years; no foreign military base allowed."),
    dict(badge="9,500 LBS", cert="C", region="NA", scene="blast",
         head="IOWA: ARMY BLOWS UP 5 TONS OF LEAD AZIDE",
         deck="The entire US stockpile detonated; EPA detects no lead."),
    dict(badge="MADRID", cert="C", region="EU", scene="plane",
         head="ABREGO GARCIA LANDS IN SPAIN",
         deck="Wrongly deported Salvadoran arrives in Madrid on a tourist visa."),
    dict(badge="100TH", cert="C", region="NA", scene="parade",
         head="MACY'S PARADE POSTPONED BY STORM",
         deck="First weather delay in 100 years; nor'easter gusts hit 65 mph."),
    dict(badge="+4.3%", cert="R", region="NA", scene="gdp",
         head="US ECONOMY GREW 4.3% IN Q3",
         deck="Growth revised sharply up; core inflation still 3.3%."),
    dict(badge="19 DEAD", cert="R", region="AF", scene="sudan",
         head="SUDAN: RSF DRONE STRIKES KILL 19",
         deck="Reported 25 Nov; civilians hit in Damazin and Roseires."),
]

# ALSO: 37 short items, each with a literal certainty letter.
ALSO = [
    ("EU tariff capped at 15% under the new US plan", "C", "EU"),
    ("Vietnam faces 20%, or 35% if talks fail", "C", "SEA"),
    ("India faces 17%, or 25% if talks fail", "C", "SAS"),
    ("Indonesia, Malaysia, Thailand at 18%", "C", "SEA"),
    ("Singapore tariff set at 10%", "C", "SEA"),
    ("Brazil Embraer jets hit with 10% tariff", "C", "SA"),
    ("S&P 500 closes down 0.25% on tariff news", "C", "NA"),
    ("Tariff hearing set for 25 January", "C", "NA"),
    ("Taiwan's Taiex falls 4.8% in the sell-off", "C", "EA"),
    ("Nikkei drops 2.8% as Asia slides", "C", "EA"),
    ("Kospi circuit breaker trips at 09:08", "C", "EA"),
    ("Foreign investors sell a net W1.95tn of Kospi", "C", "EA"),
    ("Kospi closes at 4,697.51, lowest since 13 Jan", "C", "EA"),
    ("Kospi wipes out its 6% gain from 24 Nov", "C", "EA"),
    ("Tang Hongbo makes his third Tiangong visit", "C", "EA"),
    ("Wu Yi flies to space for the first time", "C", "EA"),
    ("Ali stays 5-10 days, returns on Shenzhou-23", "C", "EA"),
    ("Shenzhou-24 is China's 18th crewed flight", "C", "EA"),
    ("Second Gaza strike kills 1 in Karama", "C", "ME"),
    ("Cairo fire spreads to 27 vehicles", "R", "AF"),
    ("39 ambulances sent to the Cairo blaze", "R", "AF"),
    ("21 injured in the Cairo tanker fire", "R", "AF"),
    ("1 captor killed, 4 arrested in Cartagena", "C", "SA"),
    ("10 hostages released on Tuesday in Cartagena", "C", "SA"),
    ("Cartagena airport flights briefly diverted", "C", "SA"),
    ("Solomons pact: $670m grants + $70m loans", "C", "OC"),
    ("No foreign base in Solomon Islands: treaty", "C", "OC"),
    ("2022 China security pact will not be renewed", "R", "OC"),
    ("Iowa blast: 68 barrels of lead azide", "C", "NA"),
    ("EPA reads 0.0 lead after the Iowa blast", "C", "NA"),
    ("FEMA gives the all-clear in Iowa", "C", "NA"),
    ("Abrego Garcia gets a 90-day tourist visa", "C", "EU"),
    ("'I am leaving with my freedom,' he says", "C", "EU"),
    ("Parade winds: 30-40 mph, gusts to 65 mph", "C", "NA"),
    ("NYC mayor to miss Saturday's parade", "C", "NA"),
    ("US consumer confidence hits a 2-year high", "R", "NA"),
    ("Libya vows retaliation after officers die", "R", "ME"),
]

NUMBERS = [
    ("-6.16%", "KOSPI FALL"),
    ("20%", "CHINA TARIFF"),
    ("76", "HOSTAGES FREED"),
    ("31", "KILLED IN CAIRO"),
    ("9,500", "LBS BLASTED IN IOWA"),
    ("$740M", "SOLOMONS PACT"),
]

UTC_STRIP = [
    ("00:08", "Kospi circuit breaker trips in Seoul"),
    ("00:18", "Shenzhou-24 launches from Jiuquan"),
    ("03:56", "Shenzhou-24 docks with Tiangong"),
    ("06:30", "Cartagena hostage rescue storm"),
    ("15:00", "Iowa Army blast at 09:00 local"),
    ("17:00", "Cairo tanker fire engulfs Ring Road"),
]

PINS = [
    (1, "Washington", 0.24, 0.38), (2, "Seoul", 0.86, 0.36),
    (3, "Jiuquan", 0.78, 0.34), (4, "Gaza", 0.55, 0.48),
    (5, "Cairo", 0.53, 0.52), (6, "Cartagena", 0.28, 0.62),
    (7, "Bogor", 0.80, 0.66), (8, "Honiara", 0.93, 0.70),
    (9, "Iowa", 0.20, 0.36), (10, "Madrid", 0.46, 0.38),
    (11, "New York", 0.26, 0.34), (12, "Damazin", 0.57, 0.60),
    (13, "Tripoli", 0.50, 0.44),
]

REGIONS = [
    ("N. America", "NA"), ("E. Asia", "EA"), ("S. America", "SA"),
    ("Africa", "AF"), ("SE Asia", "SEA"), ("Oceania", "OC"),
    ("Europe", "EU"), ("M. East", "ME"), ("S. Asia", "SAS"),
    ("Space", "SP"),
]

# ---------------- scenes ----------------
def scene(d, kind, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=DARKBLUE)
    if kind == "tariff":
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(60, 60, 60))
        for i, cw in enumerate((34, 44, 30)):
            cx = x + 14 + i * 52
            d.rectangle([cx, y + 22, cx + cw, y + h - 26], fill=(200, 90, 60))
            d.rectangle([cx, y + 22, cx + cw, y + 30], fill=(240, 200, 80))
        d.text((x + 12, y + 6), "$", font=font(20, bold=True), fill=GOLD)
    elif kind == "chart":
        pts = [(x + 10, y + 18), (x + w // 3, y + 26), (x + 2 * w // 3, y + 48),
               (x + w - 12, y + h - 14)]
        d.line(pts, fill=RED, width=5)
        for px, py in pts:
            d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=LIGHT)
        d.text((x + 12, y + h - 24), "KOSPI", font=font(13, bold=True), fill=LIGHT)
    elif kind == "rocket":
        d.polygon([(x + w // 2, y + 8), (x + w // 2 - 16, y + 52),
                   (x + w // 2 + 16, y + 52)], fill=LIGHT)
        d.rectangle([x + w // 2 - 16, y + 52, x + w // 2 + 16, y + h - 30],
                    fill=RED)
        d.polygon([(x + w // 2 - 4, y + h - 30), (x + w // 2 + 4, y + h - 30),
                   (x + w // 2, y + h - 8)], fill=GOLD)
        for sx, sy in ((x + 18, y + 16), (x + w - 22, y + 26), (x + 30, y + 44)):
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=LIGHT)
    elif kind == "fire":
        d.polygon([(x + w // 2, y + 10), (x + w // 2 - 26, y + h - 14),
                   (x + w // 2 + 26, y + h - 14)], fill=(230, 120, 30))
        d.polygon([(x + w // 2, y + 34), (x + w // 2 - 14, y + h - 14),
                   (x + w // 2 + 14, y + h - 14)], fill=GOLD)
    elif kind == "blast":
        cx, cy = x + w // 2, y + h // 2
        for r, c in ((34, GOLD), (24, (230, 120, 30)), (13, LIGHT)):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    elif kind == "gdp":
        pts = [(x + 10, y + h - 16), (x + w // 3, y + h - 30),
               (x + 2 * w // 3, y + h - 44), (x + w - 12, y + 14)]
        d.line(pts, fill=(90, 200, 90), width=5)
    elif kind == "plane":
        d.polygon([(x + 14, y + h // 2), (x + w - 14, y + h // 2 - 10),
                   (x + w - 14, y + h // 2 + 10)], fill=LIGHT)
        d.rectangle([x + w // 2 - 8, y + h // 2 - 22, x + w // 2 + 8,
                     y + h // 2 + 22], fill=LIGHT)
    elif kind == "parade":
        d.ellipse([x + w // 2 - 26, y + 8, x + w // 2 + 26, y + 52], fill=RED)
        d.line([x + w // 2, y + 52, x + w // 2, y + h - 8], fill=LIGHT, width=2)
    elif kind == "treaty":
        d.rectangle([x + 16, y + 14, x + w // 2 - 4, y + h - 16], fill=BLUE)
        d.rectangle([x + w // 2 + 4, y + 14, x + w - 16, y + h - 16], fill=TEAL)
        d.text((x + w // 2 - 5, y + h // 2 - 12), "x", font=font(18, bold=True),
               fill=LIGHT)
    elif kind == "mine":
        d.rectangle([x + 12, y + h - 30, x + w - 12, y + h - 12], fill=(60, 50, 40))
        d.polygon([(x + w // 2 - 18, y + 12), (x + w // 2 + 18, y + 12),
                   (x + w // 2, y + h - 28)], fill=GOLD)
    elif kind == "hostage":
        d.rectangle([x + 14, y + 16, x + w - 14, y + h - 12], fill=(120, 60, 40))
        d.rectangle([x + w // 2 - 12, y + h - 34, x + w // 2 + 12, y + h - 12],
                    fill=GOLD)
    elif kind == "gaza":
        for i, bh in enumerate((30, 44, 26)):
            bx = x + 12 + i * 34
            d.rectangle([bx, y + h - 12 - bh, bx + 26, y + h - 12], fill=(150, 150, 140))
    elif kind == "sudan":
        d.polygon([(x + 12, y + h - 12), (x + w // 2, y + 12),
                   (x + w - 12, y + h - 12)], fill=(180, 140, 60))


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # sanity: story counts
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert total == 50, total
    assert len(ALSO) == 37 and len(CARDS) == 10 and len(HEROES) == 3

    # ---- masthead ----
    d.rectangle([0, 0, W, 74], fill=INK)
    d.text((16, 8), "THE WORLD IN ONE DAY", font=font(30, bold=True, serif=True),
           fill=LIGHT)
    d.text((16, 46), "Wednesday 25 November 2026  |  50 STORIES  |  10 REGIONS",
           font=font(14, bold=True), fill=GOLD)
    d.text((W - 16, 12), "NUMBERS", font=font(20, bold=True), fill=LIGHT,
           anchor="ra")
    d.text((W - 16, 40), "EDITION", font=font(13, bold=True), fill=LIGHT,
           anchor="ra")

    # ---- NUMBERS strip: 6 cells, number + label, badge never clips ----
    y0, y1 = 78, 124
    d.rectangle([0, y0, W, y1], fill=(232, 222, 196))
    cw = W // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = i * cw
        d.line([x, y0 + 4, x, y1 - 4], fill=(190, 180, 150), width=1)
        nf = font(25, bold=True)
        tw = d.textlength(num, font=nf)
        assert tw <= cw - 16, "number too wide: " + num
        d.text((x + (cw - tw) / 2, y0 + 2), num, font=nf, fill=RED)
        lf = font(9, bold=True)
        lw = d.textlength(lab, font=lf)
        assert lw <= cw - 10, "label too wide: " + lab
        d.text((x + (cw - lw) / 2, y0 + 30), lab, font=lf, fill=INK)

    # ---- heroes: 3 columns ----
    hy, hh = 130, 236
    hw = 330
    for i, hro in enumerate(HEROES):
        x = 8 + i * (hw + 8)
        d.rectangle([x, hy, x + hw, hy + hh], outline=INK, width=2, fill=LIGHT)
        scene(d, hro["scene"], x + 2, hy + 2, hw - 4, 104)
        bf = font(20, bold=True)
        bw = d.textlength(hro["badge"], font=bf) + 14
        # badge inset 8px from scene's right/top edges, never clipped
        assert bw <= hw - 20, "hero badge too wide"
        badge(d, x + hw - 8 - bw, hy + 10, hro["badge"], bf)
        cert_chip(d, x + 10, hy + 114, hro["cert"])
        y_end = draw_wrapped(d, x + 10, hy + 134, hro["head"], font(16, bold=True),
                             hw - 20, max_lines=3)
        draw_wrapped(d, x + 10, y_end + 4, hro["deck"], font(11), hw - 20,
                     max_lines=2)
        d.line([x + 10, hy + 214, x + hw - 10, hy + 214], fill=GOLD, width=2)
        draw_wrapped(d, x + 10, hy + 218, hro["why"], font(9), hw - 20,
                     max_lines=1, fill=GREY)

    # ---- cards: 2 rows x 5 ----
    cy, ch = 374, 136
    cwd = 198
    for i, c in enumerate(CARDS):
        r, col = divmod(i, 5)
        x = 8 + col * (cwd + 8)
        y = cy + r * (ch + 8)
        d.rectangle([x, y, x + cwd, y + ch], outline=INK, width=1, fill=LIGHT)
        scene(d, c["scene"], x + 1, y + 1, cwd - 2, 48)
        bf = font(13, bold=True)
        bw = d.textlength(c["badge"], font=bf) + 14
        assert bw <= cwd - 16, "card badge too wide: " + c["badge"]
        badge(d, x + 7, y + 7, c["badge"], bf, pad=6)
        cert_chip(d, x + 6, y + 54, c["cert"])
        draw_wrapped(d, x + 6, y + 72, c["head"], font(11, bold=True),
                     cwd - 12, max_lines=2)
        draw_wrapped(d, x + 6, y + 100, c["deck"], font(9), cwd - 12,
                     max_lines=3)
    return img, d

def render_bottom(img, d):
    # ---- map + UTC strip ----
    my, mh = 660, 132
    d.rectangle([8, my, 556, my + mh], outline=INK, width=1, fill=(214, 230, 240))
    d.text((18, my + 4), "WORLD MAP  •  13 PLACES PINNED", font=font(11, bold=True),
           fill=INK)
    mx, mw = 8, 548
    # rough continents
    d.ellipse([mx + 30, my + 30, mx + 150, my + 80], fill=(140, 170, 120))   # N America
    d.ellipse([mx + 130, my + 78, mx + 180, my + 118], fill=(140, 170, 120))  # S America
    d.ellipse([mx + 250, my + 30, mx + 330, my + 66], fill=(150, 160, 110))   # Europe
    d.ellipse([mx + 270, my + 62, mx + 340, my + 112], fill=(170, 150, 90))   # Africa
    d.ellipse([mx + 350, my + 28, mx + 520, my + 80], fill=(150, 160, 110))   # Asia
    d.ellipse([mx + 470, my + 92, mx + 530, my + 116], fill=(140, 170, 120))  # Oceania
    for n, name, fx, fy in PINS:
        px, py = mx + int(fx * mw), my + int(fy * mh)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=LIGHT, width=1)
        d.text((px, py - 6), str(n), font=font(9, bold=True), fill=LIGHT,
               anchor="mm")
    d.text((18, my + mh - 16),
           "1 Washington  2 Seoul  3 Jiuquan  4 Gaza  5 Cairo  6 Cartagena  7 Bogor",
           font=font(8), fill=GREY)
    # UTC strip
    ux = 566
    d.rectangle([ux, my, 1016, my + mh], outline=INK, width=1, fill=LIGHT)
    d.text((ux + 10, my + 4), "THE DAY IN UTC", font=font(11, bold=True), fill=INK)
    for i, (t, txt) in enumerate(UTC_STRIP):
        y = my + 24 + i * 18
        d.text((ux + 10, y), t, font=font(10, bold=True), fill=RED)
        d.text((ux + 62, y), txt, font=font(10), fill=INK)

    # ---- DATE CHECK, 2 lines ----
    dy = 800
    d.rectangle([8, dy, 1016, dy + 42], fill=(232, 222, 196), outline=INK, width=1)
    d.text((16, dy + 3), "DATE CHECK:  WEDNESDAY, 25 NOVEMBER 2026  —  EVERY STORY ABOVE HAPPENED OR WAS FIRST REPORTED ON THIS DAY.",
           font=font(10, bold=True), fill=INK)
    d.text((16, dy + 22), "NOT 25 NOV — LEFT OUT: Huawei verdict (24 Nov)  •  PIF Tower attack (24 Nov)  •  Naeem Abu Nahel killed (24 Nov)  •  Sudan strikes, night of 24 Nov  •  Huang reinstated (23 Nov)  •  Chen Jining probe (24 Nov).",
           font=font(9), fill=INK)

    # ---- ALSO: 37 items, 4 columns ----
    ay = 850
    d.text((8, ay), "ALSO ON 25 NOVEMBER  •  37 MORE STORIES", font=font(12, bold=True),
           fill=INK)
    cols = [ALSO[i::4] for i in range(4)]
    for ci, col in enumerate(cols):
        x = 8 + ci * 254
        for ri, (txt, cert, _reg) in enumerate(col):
            y = ay + 20 + ri * 11
            d.text((x, y), "[%s] %s" % (cert, txt), font=font(8, bold=False),
                   fill=INK)

    # ---- footer: region bar + legend + sources ----
    fy = 968
    counts = {}
    for s in HEROES + CARDS:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    for _t, _c, reg in ALSO:
        counts[reg] = counts.get(reg, 0) + 1
    assert sum(counts.values()) == 50, counts
    assert len(counts) == 10, counts
    seg_w = 1008 // 10
    for i, (name, code) in enumerate(REGIONS):
        x = 8 + i * seg_w
        d.rectangle([x, fy, x + seg_w - 2, fy + 18], fill=BLUE)
        d.text((x + seg_w // 2, fy + 3), "%s %d" % (name[:12].upper(), counts[code]),
               font=font(8, bold=True), fill=LIGHT, anchor="ma")
    d.text((8, fy + 24),
           "HOW SURE:  [C] CONFIRMED  •  [R] REPORTED  •  [CL] CLAIMED  —  every hero, card and ALSO item carries its letter.  Sources: Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au.",
           font=font(8), fill=GREY)
    d.text((8, fy + 38),
           "Numbers edition b99  •  50 stories, 10 regions, 13 map pins, 6 UTC milestones  •  Wednesday 25 November 2026",
           font=font(8), fill=GREY)


def main():
    img, d = render()
    render_bottom(img, d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    print("entry.png %dx%d %d bytes" % (W, H, size))
    assert size < 1048576, "over 1 MiB"
    return out


if __name__ == "__main__":
    main()
