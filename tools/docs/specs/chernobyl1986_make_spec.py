#!/usr/bin/env python3
"""Spec generator: «Что ЦРУ знало о Чернобыле, пока Москва молчала» (Чернобыль, апрель–май 1986).
Sources (all opened 2026-12-30):
- CIA Reading Room (archive.org, cia-readingroom-document-*): cia-rdp89-01147r000100040001-8 (FBIS report to the DCI 30.04.1986:
  first Moscow announcement monitored via Moscow Radio and Moscow TV through the ROSET antenna at Langley, phone alerts ahead of
  Western media), cia-rdp88g01117r000401020003-1 (INR/Abramowitz info memo to Shultz, 2.05.1986: «fatality figure of two is
  preposterous», shift sizes, «forlorn hope», imagery of fire engines), cia-rdp88g01117r000401020004-0 (weather: NW 6 kt, southern
  fallout into 3 May), 06862559 (NID 2.05.1986: 2 dead/197 injured, US bone-marrow expert, TV links cut 6 days; Europe reaction),
  06862489 (NID 5.05.1986: 500 buses/200 trucks, 44,000 Chernobyl, cooling ponds; Kiev May Day, bicycle race, Pripyat operator cut off,
  Finnish ambassador), 06795969 (NID 12.05: overcast), 06795970 (NID 13.05: Gorbachev 18 days, Novosti), 06795972 (NID 14.05: Hessen),
  06795974 (NID 15.05: Gorbachev speech after 19 days; coating 300,000 m2/day, 30-m wall), 06754318 (CIA info report 20.05.1986 —
  Hospital No. 6), 06754322 (CIA info report 14.05.1986 — deputy health minister Osipov / Helling, decontamination equipment),
  cia-rdp91b00874r000100170008-6 (MacEachin to DCI 5.06.1986, forced labor — plausible, not confirmed), cia-rdp88b00443r000401740004-5
  (Tokyo G7 statement 5.05.1986), cia-rdp91b00874r000100170009-5 (Chernobyl summary: 25 rem vs 3 rem; EEW 23.05.1986: 15 dead by 21 May,
  92,000 evacuated; radiation alarm knocked out), cia-rdp89g00720r000500060008-2 (CIA speech 16.05.1986: Soviet Life, Feb. 1986),
  06862492 (NID 4.07.1987: trial; 300 of 92,000 returned; Pripyat empty; 60 Ukrainian scientists), 0000498800 (SOV 87-10078X Dec 1987:
  36 hours, 1,100 buses/19 km/<3 h, no photos, cattle first 51,000 head, villages until 6 May, TASS 2100 28.04 after Sweden, buses back
  to Kiev for May Day, iodine Poland/«cocktail», joke «faces radiating», Kiev warned 9 days later, reservists, Estonia 500 rubles,
  6 managers jailed/27 expelled, trial testimony secret, IAEA report not released, «continuing irritant»), 06381729 (Chernobyl: A Year
  Later, Aug 1987: 01:23, test of turbogenerator inertia, 1,600 MWt dispatcher, xenon, ~30 fires, helicopters from 27.04, 5,000 tons,
  31 fatalities/29 ARS, up to 10,000 cancer deaths/70 years, Landsat 6.10), cia-rdp08s01350r000301020001-1 (June 1987: 40 seconds,
  350 times rated power, shutdown system switched off, rods withdrawn), 06795614 (SWR 5.11.1991: fire 11.10.1991, unit 2 not restarted).
- Reagan Library via NARA catalog: «Nuclear Accident: Chernobyl 04/29/1986» (NAID 215872162–215872170): State press guidance 29.04.1986
  («We learned … from the TASS announcement … has not contacted us through diplomatic channels», Ridgway–Sokolov), Stockholm 3296/3311
  (29.04: Soviet embassy asked SKI for advice on extinguishing a reactor fire; Windscale; Studsvik core melt), Moscow 7291/7317
  (29.04: Kiev normal, rumors, tourists), Moscow 7487 (3.05: lettuce, Swedish evacuation, British tests), White House statement 14.05.1986.
Visuals (public domain US government works): CIA/State/NSC document pages above; White House Photo Office (Reykjavik 11.10.1986,
NARA 75855075, 75855085, 75855077); AEC «The SL-1 Accident: Briefing Film Report» (1961); OCD «Radiological Defense» (1961);
DoD/OCD «About Fallout» (1963); PHS «Radiation Safety in Nuclear Energy Explorations» (1962). Run: python3 chernobyl1986_make_spec.py"""
import json, sys, os
from PIL import Image
sys.path.insert(0, "/home/claude/backyard/tools/docs")
import cards
cards.OUT = "/home/claude/ch/cards/"; os.makedirs(cards.OUT, exist_ok=True)
from cards import card
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "chernobyl1986_script.py")).read())  # SEG, SHORTS
F = "/home/claude/ch/film/"; PG = "/home/claude/ch/pg/"; HI = "/home/claude/ch/hi/"; IMG = "/home/claude/ch/img/"; M = "/home/claude/long/music/"
def rad(t): return {"clip": F + "rad.mp4", "ss": t}
def sl(t): return {"clip": F + "sl1.mp4", "ss": t}
def rs(t): return {"clip": F + "rs.mp4", "ss": t}
def fa(t): return {"clip": F + "fall.mp4", "ss": t}

def P(name, y0=0.0, y1=1.0, x0=None, x1=None):
    """document page crop: y-band as fractions; x-range auto-tight to ink in that band."""
    p = PG + name + ".png"; im = Image.open(p).convert("L"); W, H = im.size
    a, b = int(H * y0), int(H * y1)
    if x0 is None:
        band = im.crop((0, a, W, b)).point(lambda v: 255 if v < 140 else 0)
        bb = band.getbbox() or (0, 0, W, b - a)
        xa, xb = max(0, bb[0] - 40), min(W, bb[2] + 40)
    else:
        xa, xb = int(W * x0), int(W * x1)
    return {"img": p, "box": [xa, a, xb, b]}

def ph(f, box=None):
    s = {"img": IMG + f}
    if box: s["box"] = box
    return s
BG = HI + "rad_1480.jpg"; BG2 = HI + "sl1_340.jpg"; BG3 = HI + "rs_460.jpg"; BG4 = HI + "fall_300.jpg"; BG5 = HI + "rad_0.jpg"
def C(name, lines, sub=None, bg=BG): return {"img": card(name, lines, bg, sub)}
GOR1 = ph("C37401-14.jpg", [1500, 0, 4000, 2662]); GOR2 = ph("C37409-29.jpg"); GOR3 = ph("C37401-8A.jpg")

INR1 = P("cia-rdp88g01117r000401020003-1-1", 0.55, 0.97); INR2 = P("cia-rdp88g01117r000401020003-1-2", 0.08, 0.50)
INR3 = P("cia-rdp88g01117r000401020003-1-2", 0.50, 0.95)
FBIS = P("cia-rdp89-01147r000100040001-8-3", 0.06, 0.40)
WX = P("cia-rdp88g01117r000401020004-0-1", 0.05, 0.25)
N2c = P("06862559-1", 0.0, 0.6); N2a = P("06862559-3", 0.06, 0.50); N2e = P("06862559-4", 0.06, 0.55)
N5c = P("06862489-1", 0.0, 0.6); N5m = P("06862489-3"); N5a = P("06862489-4", 0.06, 0.55)
N5s = P("06862489-5", 0.05, 0.50); N5t = P("06862489-5", 0.48, 0.95); N5u = P("06862489-6", 0.05, 0.50)
N12m = P("06795969-3"); N12 = P("06795969-4", 0.05, 0.45)
N13 = P("06795970-3", 0.08, 0.60); N13b = P("06795970-4", 0.05, 0.55)
N14 = P("06795972-4", 0.45, 0.85)
N15 = P("06795974-3", 0.05, 0.55); N15b = P("06795974-4", 0.05, 0.60)
N22 = P("06862490-3", 0.05, 0.45)
N87c = P("06862492-1", 0.0, 0.6); N87m = P("06862492-3", 0.0, 0.62); N87b = P("06862492-3", 0.6, 0.85); N87t = P("06862492-4", 0.05, 0.55)
H6a = P("06754318-1", 0.12, 0.52); H6b = P("06754318-1", 0.50, 0.92); H6c = P("06754318-2", 0.10, 0.55)
HEL1 = P("06754322-1", 0.62, 0.97); HEL2 = P("06754322-2", 0.02, 0.50)
MAC1 = P("cia-rdp91b00874r000100170008-6-1", 0.08, 0.55); MAC2 = P("cia-rdp91b00874r000100170008-6-1", 0.55, 0.92)
MAC3 = P("cia-rdp91b00874r000100170008-6-3", 0.05, 0.50)
G7a = P("cia-rdp88b00443r000401740004-5-1", 0.05, 0.50); G7b = P("cia-rdp88b00443r000401740004-5-1", 0.50, 0.97)
SUM1 = P("cia-rdp91b00874r000100170009-5-1", 0.05, 0.60); SUM2 = P("cia-rdp91b00874r000100170009-5-2", 0.05, 0.55)
SUM3 = P("cia-rdp91b00874r000100170009-5-3", 0.05, 0.55); EEW = P("cia-rdp91b00874r000100170009-5-4", 0.05, 0.55)
ADDI = P("cia-rdp91b00874r000100160005-0-1", 0.05, 0.55)
SP1 = P("sp87-01", 0.0, 0.7); SP6 = P("sp87-06", 0.05, 0.55); SP7 = P("sp87-07", 0.05, 0.55); SP11 = P("sp87-11", 0.05, 0.55)
SP12 = P("sp87-12", 0.05, 0.55); SP13 = P("sp87-13", 0.05, 0.55); SP14 = P("sp87-14", 0.05, 0.55)
YL3 = P("yl87-03", 0.0, 0.6); YL5 = P("yl87-05", 0.05, 0.55); YL9 = P("yl87-09"); YL10 = P("yl87-10", 0.05, 0.55); YL11 = P("yl87-11", 0.08, 0.72)
SG = P("rr1_16", 0.05, 0.55); SG2 = P("rr1_16", 0.45, 0.95); STK = P("rr1_47", 0.05, 0.50); STK2 = P("rr1_47", 0.45, 0.92)
MOS = P("rr1_6", 0.05, 0.55); MOS2 = P("rr1_6", 0.45, 0.95); VR = P("rr1_12", 0.05, 0.55); BBC = P("rr1_7", 0.40, 0.95)
LET = P("rr5_17", 0.05, 0.55); WH = P("rr9_12", 0.05, 0.55); WH2 = P("rr9_12", 0.45, 0.95); MOS3 = P("rr1_9", 0.05, 0.55)

SHOTS = [
 # 0 hook
 [C("hook", ["«ДВОЕ ПОГИБШИХ»", "*— НЕЛЕПО"], "Секретная записка госсекретарю США, 2 мая 1986", BG2), INR1, sl(345), rad(205), INR3, rad(1485), C("hook2", ["ЧТО ЗНАЛ", "*ВАШИНГТОН?"], "Рассекреченные документы ЦРУ, Госдепартамента и Белого дома", BG5)],
 # 1 test
 [YL3, sl(245), YL11, sl(265), sl(285), C("0123", ["1:23"], "26 апреля 1986 года, четвёртый блок", BG2), sl(305), sl(345), sl(365), sl(385)],
 # 2 Pripyat
 [SUM1, rad(1225), C("36h", ["36 ЧАСОВ"], "Столько ждали эвакуации жители Припяти", BG4), SP12, rad(1105), SP13, fa(1105), fa(1125), rad(1245)],
 # 3 Sweden
 [rad(1005), C("sweden", ["ШВЕЦИЯ"], "28 апреля 1986 года: радиация в воздухе — и требование объяснений", BG3), STK, rs(465), STK2, rad(965), BBC, rs(105)],
 # 4 Washington
 [FBIS, rad(5), rad(1265), SG, C("tass", ["«МЫ УЗНАЛИ", "*ИЗ СООБЩЕНИЯ ТАСС»"], "Госдепартамент США, 29 апреля 1986", BG5), SG2, rs(525), rad(1585)],
 # 5 imagery
 [N5c, rad(205), N5a, rad(905), WX, rad(1005), N12m, N12, YL10, rs(605)],
 # 6 two dead
 [N2c, N2a, rs(125), INR1, INR2, C("forlorn", ["«ОБРЕЧЁННЫЙ", "*ОТРЯД»"], "Записка Бюро разведки Госдепартамента, 2 мая 1986", BG2), INR3, sl(65), sl(105)],
 # 7 May Day
 [N5s, MOS, C("mayday", ["ПЕРВОМАЙ"], "Киев, 1 мая 1986 года. До станции — около ста километров", BG5), SP13, MOS2, fa(765), SP14, C("joke", ["«ЛИЦА ДЕМОНСТРАНТОВ", "*СИЯЛИ»"], "Киевский анекдот из отчёта ЦРУ, 1987", BG4)],
 # 8 silence
 [N5t, N5u, rad(1485), fa(825), LET, rad(1505), fa(305), MOS3, rs(445)],
 # 9 Europe
 [N2e, fa(965), fa(1105), N14, fa(1145), C("europe", ["ОБЛАКО", "*НАД ЕВРОПОЙ"], "Швеция и Дания запрещают ввоз продуктов из СССР", BG3), fa(1165), rs(605)],
 # 10 hospital 6
 [C("hosp6", ["БОЛЬНИЦА", "*№ 6"], "Донесение ЦРУ, 20 мая 1986", BG3), H6a, rs(125), H6b, H6c, rs(105), EEW, SUM3],
 # 11 Gorbachev
 [GOR1, N13, ADDI, G7a, G7b, N15, GOR3, WH, WH2, C("sovlife", ["«СОВЬЕТ ЛАЙФ»,", "*ФЕВРАЛЬ 1986"], "Журнал для американцев: советская атомная энергетика безопасна. Пример — Чернобыль", BG5)],
 # 12 helicopters
 [YL10, sl(445), C("5000", ["5000 ТОНН"], "Песок, бор, свинец, глина и доломит — в горящий реактор", BG2), N15b, SUM2, rad(1225), HEL1, HEL2, fa(1305)],
 # 13 who cleaned up
 [MAC1, MAC2, C("forced", ["«ПРАВДОПОДОБНО,", "*НО НЕ ПОДТВЕРЖДЕНО»"], "Записка о принудительном труде на Чернобыле, 5 июня 1986", BG4), MAC3, SP11, rad(1225), fa(1125)],
 # 14 aftermath
 [N87c, N87t, N87m, N87b, SP7, C("300", ["300 ИЗ 92 000"], "Столько эвакуированных пустили домой к лету 1987 года", BG4), YL5, rs(625)],
 # 15 end
 [SP1, SP6, GOR2, rad(1525), C("irritant", ["«ПОСТОЯННЫЙ", "*РАЗДРАЖИТЕЛЬ»"], "Прогноз ЦРУ, декабрь 1987", BG5), {"img": card("end_plain", ["АРХИВНЫЕ", "*ДОСЬЕ"], BG, "Подпишитесь и нажмите на колокольчик")}],
]
assert len(SHOTS) == len(SEG), (len(SHOTS), len(SEG))
segs = []
for (chap, text, quote), shots in zip(SEG, SHOTS):
    s = {"text": text, "shots": shots}
    if quote: s["quote"] = quote
    if chap and segs: s["chapter"] = chap
    segs.append(s)

def CV(name, lines, sub=None, bg=BG): return {"img": card(name, lines, bg, sub, W=1080, H=1920)}
SH_SHOTS = [
 [[CV("vA0", ["«ДВОЕ", "ПОГИБШИХ»", "*— НЕЛЕПО"], None, BG2)], [N2a, INR1], [INR2, sl(65)], [INR3, sl(345)], [CV("vAend", ["ПОЛНОЕ ДЕЛО", "*2 ЯНВАРЯ"], "Подпишитесь на «Архивные досье»", BG5)]],
 [[CV("vB0", ["АВТОБУСЫ", "ИЗ ПРИПЯТИ —", "*НА ПАРАД"], None, BG4)], [SP12, rad(1225)], [SP13, MOS], [N5s, N5a], [CV("vBend", ["ПОЛНОЕ ДЕЛО", "*ПО ССЫЛКЕ"], "Что знал Вашингтон, пока Москва молчала", BG5)]],
]
hooks = ["«ДВОЕ ПОГИБШИХ» —\\N{\\c&H3030E0&}НЕЛЕПО", "АВТОБУСЫ ИЗ ПРИПЯТИ\\N{\\c&H3030E0&}— НА ПАРАД"]
ends = ["ПОЛНОЕ ДЕЛО —\\N2 ЯНВАРЯ НА КАНАЛЕ.\\NПОДПИШИТЕСЬ!", "ЧЕМ ВСЁ ЗАКОНЧИЛОСЬ —\\NВ ПОЛНОМ ДЕЛЕ.\\NССЫЛКА ПОД ВИДЕО"]
shorts = []
for n, sh in enumerate(SHORTS):
    shorts.append({"out": f"/home/claude/ch/out/short_ch{n}.mp4", "hook": hooks[n], "endcard": ends[n],
                   "segments": [{"text": a, "cap": b, "shots": SH_SHOTS[n][i]} for i, (a, b) in enumerate(sh)]})
spec = {"out": "/home/claude/ch/out/chernobyl1986_long.mp4", "workdir": "/home/claude/ch/work",
        "title": "ЧЕРНОБЫЛЬ", "subtitle": "ЧТО ЗНАЛ ВАШИНГТОН, ПОКА МОСКВА МОЛЧАЛА", "title_bg": BG2, "title_after": 1,
        "intro_chapter": "«Двое погибших» — нелепо", "voice": {"gtts": "ru-RU-Chirp3-HD-Zephyr", "rate": 1.0},
        "music": [M + "loc-jukebox-762933-largo.mp3", M + "loc-jukebox-762792-elegie.mp3", M + "loc-jukebox-133349-andante.mp3", M + "loc-jukebox-262192-nearer-my-god-to-thee.mp3"],
        "endcard": "ПОДПИШИТЕСЬ И НАЖМИТЕ НА КОЛОКОЛЬЧИК\\N{\\c&H3030E0&}ПИШИТЕ В КОММЕНТАРИЯХ!",
        "segments": segs, "shorts": shorts}
os.makedirs("/home/claude/ch/out", exist_ok=True)
out = "/home/claude/backyard/tools/docs/specs/chernobyl1986.json"
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print("ok", len(segs), "segments ->", out)
