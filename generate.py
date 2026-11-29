#!/usr/bin/env python3
"""Generate entry.png: front page of 'The World in One Day', Sunday 29 November 2026.
34 real news items researched from live reporting on 29 Nov 2026.
Draws a clean newspaper front page with PIL only. Output: 1024x1024 PNG.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (248, 244, 233)
INK = (17, 17, 17)
RED = (163, 18, 18)
BLUE = (26, 58, 107)
GREY = (90, 86, 76)
RULE = (60, 58, 50)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- outer frame ----
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=1)


def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(lines, x, y, font, fill=INK, lh=None):
    lh = lh or int(font.size * 1.28)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def hline(y, x0=28, x1=W - 28, width=1, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---- dateline bar ----
f_small = F(SANS, 13)
f_small_b = F(SANS_B, 13)
d.text((28, 26), "VOL. I  —  No. 334", font=f_small, fill=GREY)
t = "SUNDAY EDITION"
d.text((W - 28 - d.textlength(t, font=f_small_b), 26), t, font=f_small_b, fill=GREY)
date_txt = "SUNDAY, 29 NOVEMBER 2026"
f_date = F(SANS_B, 20)
d.text(((W - d.textlength(date_txt, font=f_date)) / 2, 24), date_txt, font=f_date, fill=RED)
hline(52, width=2)

# ---- masthead ----
f_mast = F(SERIF_B, 58)
mast = "The World in One Day"
d.text(((W - d.textlength(mast, font=f_mast)) / 2, 60), mast, font=f_mast, fill=INK)
f_tag = F(SERIF, 16)
tag = "Every continent. Every story that mattered. One page."
d.text(((W - d.textlength(tag, font=f_tag)) / 2, 128), tag, font=f_tag, fill=GREY)
hline(152, width=3)
hline(156, width=1)

# ---- lead story (left) + day in brief (right) ----
LX, LW = 28, 600
RX, RW = 652, 344
LY = 168

f_kick = F(SANS_B, 13)
d.text((LX, LY), "LEAD STORY  •  TAIWAN", font=f_kick, fill=RED)
f_lead = F(SERIF_B, 25)
y = para(wrap("KMT sweeps Taiwan vote as nuclear plan passes", f_lead, LW),
         LX, LY + 22, f_lead, lh=30)
f_deck = F(SERIF, 15)
y = para(wrap("The opposition Kuomintang took 11 of 22 mayor and county posts against 10 for the DPP; "
              "the nuclear referendum passed 7.43m to 4.56m — 62% yes.", f_deck, LW),
         LX, y + 4, f_deck, lh=20)

# illustration: globe + ballot box
iy = y + 8
d.rectangle([LX, iy, LX + LW, iy + 96], outline=INK, width=1, fill=(233, 228, 210))
cx, cy, r = LX + 92, iy + 46, 40
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(178, 205, 228), outline=BLUE, width=2)
for k in (-1, 0, 1):
    d.arc([cx - r + 15 * k, cy - r, cx + r - 15 * k, cy + r], 90, 270, fill=BLUE, width=1)
    d.arc([cx - r + 15 * k, cy - r, cx + r - 15 * k, cy + r], 270, 90, fill=BLUE, width=1)
d.line([(cx - r, cy), (cx + r, cy)], fill=BLUE, width=1)
d.ellipse([cx - 22, cy - 22, cx + 6, cy - 2], fill=(96, 150, 90))
d.ellipse([cx - 2, cy + 6, cx + 26, cy + 26], fill=(96, 150, 90))
d.rectangle([cx - 22, cy + 18, cx + 22, cy + 33], fill=(255, 255, 255))
d.text((cx - 17, cy + 20), "29 NOV", font=F(SANS_B, 11), fill=RED)
# ballot box
bx, by = LX + 205, iy + 14
d.rectangle([bx, by + 26, bx + 165, by + 78], fill=(255, 255, 255), outline=INK, width=2)
d.polygon([(bx - 8, by + 26), (bx + 173, by + 26), (bx + 153, by + 6), (bx + 12, by + 6)],
          fill=(200, 40, 40), outline=INK)
d.rectangle([bx + 66, by + 12, bx + 100, by + 18], fill=INK)
d.text((bx + 14, by + 40), "BALLOT  •  62% YES", font=F(SANS_B, 13), fill=RED)
d.text((bx + 14, by + 60), "11 of 22 posts to KMT", font=F(SANS, 13), fill=INK)
d.text((LX + 398, iy + 12), "TAIPEI", font=F(SANS_B, 12), fill=GREY)
d.text((LX + 398, iy + 30), "Beijing says the result\nwill not change its\ncross-strait course.",
       font=F(SANS, 12), fill=INK)
iy2 = iy + 96

# second lead item
y = iy2 + 8
d.text((LX, y), "HORMUZ  •  TWO TANKERS BURN AFTER MINE STRIKES", font=F(SANS_B, 14), fill=INK)
y += 19
y = para(wrap("Iran's IRGC Navy says two tankers exploded after hitting mines near Khasab; "
              "Tehran says the strait stays shut until its terms are met.",
              F(SANS, 13), LW), LX, y, F(SANS, 13), lh=16)

# ---- right rail: the day in brief ----
d.line([(640, 168), (640, 444)], fill=RULE, width=1)
d.text((RX, LY), "THE DAY IN BRIEF", font=f_kick, fill=RED)
brief = [
    ("SPAIN VOTES TODAY", "Snap election: 38.7m voters, 350 seats, 176 for a majority; right leads polls."),
    ("SCHOOL BLAST IN KUNAR", "Explosion at a mining depot by a school kills 10, wounds 110 — mostly children."),
    ("QUAKE SHAKES LOS ANGELES", "Magnitude 5.0 near Manhattan Beach, strongest since 2014; 40+ aftershocks."),
    ("BLACK FRIDAY RECORD", "US online sales hit $13.1bn, up 11.1% on last year, Adobe Analytics reports."),
    ("NETANYAHU OFFERS ROTATION", "PM offers rival Eisenkot first turn as premier in a unity-government deal."),
]
y = LY + 22
for head, fact in brief:
    d.text((RX, y), head, font=F(SANS_B, 13), fill=INK)
    y += 15
    y = para(wrap(fact, F(SANS, 11), RW), RX, y, F(SANS, 11), lh=14)
    y += 4
    d.line([(RX, y), (RX + RW, y)], fill=(200, 195, 180), width=1)
    y += 4

hline(460, width=3)
hline(464, width=1)

# ---- three columns ----
COLS = [
    ("WORLD", [
        ("GAZA FUNERALS HELD", "Two MSF watchmen buried in Gaza City; 17 MSF staff now killed in the war."),
        ("UKRAINE SINKS CORVETTE", "Zelensky confirms sea-drone strike sank Russia's Merkury on 22 November."),
        ("TWO ITALIANS KILLED IN KUWAIT", "Technicians die as debris from intercepted drones hits a military site."),
        ("SAUDI INTERCEPTS MISSILES", "Houthis claim strikes on Riyadh airport and energy sites; verification limited."),
        ("IRAN WARNS IRAQ", "Tehran tells Baghdad not to become Trump's 'instrument' in border crackdown."),
        ("CHINA TESTS TAIWAN DRILLS", "PLA rehearses landing tactics in coastal drills after the Taiwan vote."),
        ("UK MIGRATION AT 1997 LOW", "Net migration falls to its lowest level since 1997, figures show."),
        ("ERDOGAN SIGNS DEFENCE PACT", "Turkey approves the Mecca joint defence deal with Pakistan and Saudi Arabia."),
        ("MEXICO PROTESTS TO US", "Formal complaint over an anonymous DEA tip line on alleged corruption."),
        ("ALBANIA PROTESTS FLARE", "Thousands clash with police in Tirana on Independence Day, demanding PM resign."),
    ]),
    ("MARKETS & TECH", [
        ("WALL ST BEST WEEK SINCE APRIL", "S&P 500 gains 1.6% in short Black Friday trade as AI worries ease."),
        ("BANK SEIZED IN US", "United Fidelity Bank fails — the largest US bank failure since 2024."),
        ("OPENAI SUES APPLE", "Countersuit accuses Apple of unlawfully pressuring supply-chain vendors."),
        ("TRUMP TOKEN PLUNGES 50%", "World Liberty Financial token hits record lows after sharp sell-off."),
        ("COLLEGE BOARD BREACHED", "Hackers using AI tools expose names and emails; aid service disrupted."),
        ("US AIR FORCE CLOUD HACKED", "Cloud One platform breached, Reuters reports; military data at risk."),
        ("NVIDIA PAUSES SHIPMENTS", "Chipmaker tells partners to halt deliveries to Southeast Asia."),
        ("AI BUBBLE ODDS AT 97%", "New research puts the probability of an AI stock bubble at 97%."),
        ("DEFENCE FUNDING RECORD", "Defence-tech venture funding hits $37.9bn in the third quarter of 2026."),
    ]),
    ("SPORT & SCIENCE", [
        ("DAVIS CUP FINAL TODAY", "Spain face holders Italy in Bologna after a 2-0 semi-final win over Britain."),
        ("RUSSELL TAKES QATAR POLE", "George Russell beats champion Antonelli; Qatar GP runs today at Lusail."),
        ("CHESS: FOURTH DRAW IN A ROW", "Gukesh and Sindarov draw Game 4; the world title match stands at 2-2."),
        ("REAL MADRID STUNNED 2-1", "Alaves beat Real Madrid at home in a shock La Liga result."),
        ("MARQUEZ TO RETIRE", "Eight-time champion ends his MotoGP career after today's Valencia finale."),
        ("MALININ SMASHES RECORD", "Ilia Malinin scores 114.81 in the short program — a new world record."),
        ("100TH MACY'S PARADE", "Parade steps off a day late after a storm forced its first-ever postponement."),
        ("DART'S ASTEROID SCAR SEEN", "Hera shows the stadium-sized hole DART punched in asteroid Dimorphos."),
    ]),
]
f_colh = F(SANS_B, 14)
f_head = F(SANS_B, 12)
f_fact = F(SANS, 11)
col_w, gap = 306, 19
x = 28
top = 478
for title, items in COLS:
    d.text((x, top), title, font=f_colh, fill=RED)
    d.line([(x, top + 20), (x + col_w, top + 20)], fill=RED, width=2)
    y = top + 30
    for head, fact in items:
        y = para(wrap(head, f_head, col_w), x, y, f_head, lh=14)
        y = para(wrap(fact, f_fact, col_w), x, y, f_fact, lh=13)
        y += 3
    x += col_w + gap

# ---- footer ----
hline(968, width=2)
f_foot = F(SANS, 11)
foot = "34 stories  •  Sources: Reuters, AP, BBC, The Hindu, ANI, Adobe Analytics, USGS  •  Compiled Sunday 29 November 2026"
d.text(((W - d.textlength(foot, font=f_foot)) / 2, 976), foot, font=f_foot, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
