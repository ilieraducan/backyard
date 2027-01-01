#!/usr/bin/env python3
"""Spec generator: «Ядерный взрыв, который СССР выдал за северное сияние» (Кыштым / «Маяк», 29.09.1957).
Sources (all opened 2027-01-01), CIA Reading Room on archive.org (cia-readingroom-document-*):
- 0000498481 — NW 81-10102 «USSR: Nuclear Accident Near Kyshtym in 1957-58» (Oct 1981, released 1999): contamination ~1,000 km2,
  up to 100 km2 high; five events; Techa bypass canals, two basins ~49 km2; Reactor Area II shut 1961-72; U-2 July 1959 clouds;
  satellite Sept 1961 «most serious intelligence gap»; NE corridor 5-10 x 70-80 km evacuated/razed; radioecology: 50 km of Kasli,
  winter 1957-58; list of report wordings; «little relevance to current nuclear technology safety issues».
- cia-rdp02t06408r000800010080-4 — NPIC/R-568/64 «Kyshtym Atomic Energy Complex, USSR» (1964) photos/plans.
- cia-rdp61s00750a000500030041-7 — ARC «Program for AQUATONE coverage of the USSR», 9.10.1957 (extreme urgency; Urals incl. Kyshtym).
- cia-rdp61s00750a000500030123-6 — «Highest priority targets» 1.05.1957 (Kyshtym already listed before the accident).
- cia-rdp80t00246a041700340001-1 — info report 29.04.1958: atomic centre ~16 km from Kishtim, 40 km2, drained lake, 16 labour
  battalions, 25,000 Vlasovites, ~60,000 convicts, «chemical plant», «never leave».
- cia-rdp89b00569r000300090013-5 — cable 6.03.1959: Priority 1 = Tyura Tam, Urals, Sverdlovsk, Kyshtym...
- cia-rdp61s00750a000600150007-1 — ARC recommendations 14.04.1960 (Polyarny Ural and Kyshtym groups).
- 06851104 — NIE 11-2-61 «The Soviet Atomic Energy Program» 5.10.1961 (Kyshtym earliest and largest Pu site, reactor 1948).
- cia-rdp80b01554r003400090031-6 — DCI Turner memo 17.10.1978 («Can we and should we?», forced labor camps).
- cia-rdp05t00644r000100060008-0 / -0009-9 — reply 20.10.1978 (not release; «exaggerated or whimsical hearsay»; «scientifically
  incredible event»; «caught in the middle»; DOE/NRC) + Turner's handwritten note «My policy is not to wait until under pressure —
  what's useful & right to do let's do — pls proceed as per para 3 with DOE & NRC. ST».
Soviet-side facts: ru.wikipedia «Кыштымская авария» (tank No. 14, 16:22, 20 MCi, 1,007 MVD soldiers, «Челябинский рабочий» 6.10.1957,
Satlykovo 300 µR/s, 4 villages/1,383 people, 12,763 from 23 villages, EURT 20-40 x 300 km, 270,000, 1959 zone, 1968 reserve,
July 1989 Supreme Soviet, Buldakov 18.07.1989, Oak Ridge 1980); en.wikipedia «Kyshtym disaster» (66 CRS cases, INES 6),
«1960 U-2 incident» (Grand Slam route, Chelyabinsk-65 overflown).
Visuals (public domain): CIA/NPIC document pages above; Universal-International newsreels 1957-10-07 «New Moon», 1960-05-12 «Powers
Case», 1960-05-16 «Summit Crisis», 1960-08-18 «U-2 Spy Trial» (archive.org, PD); OCD «Radiological Defense» (1961); DoD/OCD «About
Fallout» (1963); AEC «The SL-1 Accident» (1961). No mushroom-cloud shots (the Kyshtym blast was not a nuclear explosion).
Run: python3 kyshtym1957_make_spec.py"""
import json, sys, os
from PIL import Image
sys.path.insert(0, "/home/claude/backyard/tools/docs")
import cards
cards.OUT = "/home/claude/ky/cards/"; os.makedirs(cards.OUT, exist_ok=True)
from cards import card
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kyshtym1957_script.py")).read())  # SEG, SHORTS
F = "/home/claude/ky/film/"; PG = "/home/claude/ky/pg/"; HI = "/home/claude/ky/hi/"; M = "/home/claude/long/music/"
def rad(t): return {"clip": F + "rad.mp4", "ss": t}
def fa(t): return {"clip": F + "fall.mp4", "ss": t}
def sl(t): return {"clip": F + "sl1.mp4", "ss": t}
def moon(t): return {"clip": F + "moon.mp4", "ss": t}
def pw(t): return {"clip": F + "powers.mp4", "ss": t}
def sm(t): return {"clip": F + "summit.mp4", "ss": t}
def tr(t): return {"clip": F + "trial.mp4", "ss": t}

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

BG = HI + "rad_219.jpg"; BG2 = HI + "fall_163.jpg"; BG3 = HI + "summit_25.jpg"; BG4 = HI + "trial_20.jpg"; BG5 = HI + "rad_243.jpg"
def C(name, lines, sub=None, bg=BG): return {"img": card(name, lines, bg, sub)}

NW = "0000498481-"; NP = "cia-rdp02t06408r000800010080-4-"; R58 = "cia-rdp80t00246a041700340001-1-"
NWc = P(NW + "01", 0.0, 0.5); NWo1 = P(NW + "03", 0.05, 0.45); NWo2 = P(NW + "03", 0.42, 0.85); NWo3 = P(NW + "04", 0.03, 0.45)
NWo4 = P(NW + "04", 0.42, 0.85); NWmap = P(NW + "06", 0.03, 0.97); NWi = P(NW + "07", 0.05, 0.50); NWi2 = P(NW + "07", 0.48, 0.95)
NWmain = P(NW + "08", 0.05, 0.75); NWtat = P(NW + "09", 0.05, 0.75); NWph = P(NW + "10", 0.05, 0.50); NWph2 = P(NW + "10", 0.48, 0.95)
NWreg = P(NW + "11", 0.12, 0.82); NWbas = P(NW + "12", 0.08, 0.75); NWbas2 = P(NW + "13", 0.12, 0.85); NWpit = P(NW + "14", 0.10, 0.85)
NWtxt = P(NW + "16", 0.05, 0.50); NWtxt2 = P(NW + "16", 0.48, 0.95); NWrav = P(NW + "17", 0.10, 0.88); NWhyp = P(NW + "18", 0.05, 0.55)
NWcor = P(NW + "19", 0.10, 0.90); NWh2 = P(NW + "20", 0.05, 0.50); NWh3 = P(NW + "21", 0.05, 0.55)
NPc = P(NP + "01", 0.0, 1.0); NPph = P(NP + "05"); NPmap = P(NP + "06"); NPr1 = P(NP + "08"); NPr2 = P(NP + "09"); NPr3 = P(NP + "10")
NPr4 = P(NP + "11"); NPchem = P(NP + "15"); NPtat = P(NP + "19"); NPdet = P(NP + "21"); NPpow = P(NP + "22"); NPlake = P(NP + "24"); NPlake2 = P(NP + "25")
R1 = P(R58 + "01", 0.0, 0.5); R2a = P(R58 + "02", 0.25, 0.60); R2b = P(R58 + "02", 0.55, 0.95); R3a = P(R58 + "03", 0.05, 0.30)
R3b = P(R58 + "03", 0.50, 0.85); R4 = P(R58 + "04", 0.05, 0.50)
AQ1 = P("cia-rdp61s00750a000500030041-7-1", 0.05, 0.50); AQ2 = P("cia-rdp61s00750a000500030041-7-1", 0.45, 0.95)
AQ3 = P("cia-rdp61s00750a000500030041-7-2", 0.05, 0.45); HP = P("cia-rdp61s00750a000500030045-3-1", 0.08, 0.60)
CAB = P("cia-rdp89b00569r000300090013-5-1", 0.45, 0.97); CAB0 = P("cia-rdp89b00569r000300090013-5-1", 0.0, 0.5)
ARC1 = P("cia-rdp61s00750a000600150007-1-1", 0.05, 0.55); ARC2 = P("cia-rdp61s00750a000600150007-1-1", 0.50, 0.95)
ARC3 = P("cia-rdp61s00750a000600150007-1-2", 0.05, 0.60)
NIE = P("06851104-01", 0.0, 0.75)
TU = P("cia-rdp80b01554r003400090031-6-1", 0.08, 0.60); RE1 = P("cia-rdp05t00644r000100060008-0-1", 0.05, 0.50)
RE2 = P("cia-rdp05t00644r000100060008-0-1", 0.48, 0.92); RE3 = P("cia-rdp05t00644r000100060008-0-2", 0.03, 0.45)
RE4 = P("cia-rdp05t00644r000100060008-0-2", 0.40, 0.90); HAND = P("cia-rdp05t00644r000100060009-9-1", 0.55, 0.92)
RE5 = P("cia-rdp05t00644r000100060009-9-1", 0.03, 0.40)

SHOTS = [
 # 0 hook
 [C("hook", ["«ПОЛЯРНОЕ", "*СИЯНИЕ»"], "«Челябинский рабочий», 6 октября 1957 года", BG), rad(219.5), fa(163), rad(244), AQ1, AQ3,
  C("hook2", ["ЧТО ЗНАЛО", "*ЦРУ?"], "Рассекреченные документы ЦРУ о катастрофе под Кыштымом", BG2)],
 # 1 secret city
 [NWmap, NIE, C("817", ["ЗАВОД № 817"], "Позже — «Маяк». Город при нём — Челябинск-40, которого нет на картах", BG5), R1, R2a, R2b, NPph, R3a, R3b, R4],
 # 2 Techa
 [NWo3, NWbas, rad(300), NWbas2, C("techa", ["РЕКА ТЕЧА"], "С 1949 года — сбросы жидких радиоактивных отходов", BG5), NWreg, NPlake, rad(154), NWi2],
 # 3 tank 14
 [sl(245), C("tank14", ["БАНКА", "*№ 14"], "Хранилище высокоактивных отходов, комплекс «С-3»", BG2), sl(265), sl(285), sl(40), sl(70), NPchem, sl(305), sl(100)],
 # 4 explosion
 [C("1622", ["16:22"], "Воскресенье, 29 сентября 1957 года", BG), sl(345), NWpit, sl(365), C("20mci", ["20 МЛН КЮРИ"], "Около 90 % осело на территории комбината", BG5), NWrav, rad(244), NPr1],
 # 5 aurora
 [rad(219.5), fa(163), C("aurora", ["«ВСЕ ПРИЗНАКИ", "*ПОЛЯРНОГО СИЯНИЯ»"], "«Челябинский рабочий», 6 октября 1957", BG2), rad(221), fa(165),
  C("satlyk", ["300 мкР/с"], "Деревня Сатлыково, 18 км от места взрыва — больше рентгена в час", BG), fa(810), rad(1050)],
 # 6 evacuation
 [rad(360), C("4vill", ["БЕРДЕНИШ · САТЛЫКОВО", "*ГАЛИКАЕВО · КАРАБОЛКА"], "Первыми отселены 1383 жителя", BG5), fa(1050), fa(870), rad(1200),
  C("12763", ["23 СЕЛА", "*12 763 ЧЕЛОВЕКА"], "Отселены за два года; дома, скот и вещи закопаны", BG2), fa(1110), NWcor],
 # 7 trace
 [rad(244), C("eurt", ["ВОСТОЧНО-УРАЛЬСКИЙ", "*СЛЕД"], "20–40 км в ширину, до 300 км в длину, 270 000 жителей", BG5), rad(190), rad(205), fa(960), fa(1290), NWcor, rad(900)],
 # 8 AQUATONE
 [moon(5), moon(20), AQ1, AQ2, moon(35), AQ3, HP, C("prio1", ["ПРИОРИТЕТ", "*№ 1"], "Телеграмма о маршрутах U-2, 6 марта 1959", BG3), CAB, NWph],
 # 9 Powers
 [ARC1, ARC2, ARC3, sm(20), sm(25), C("0105", ["1 МАЯ 1960"], "Пешавар — через весь СССР — Будё", BG3), sm(10), pw(15), tr(20), tr(5)],
 # 10 satellite
 [moon(40), C("sept61", ["СЕНТЯБРЬ", "*1961"], "Первый снимок Кыштымского комплекса со спутника", BG2), NWph2, NPc, NPmap, NPr2, NWcor, NPtat, NPpow],
 # 11 rumours
 [NWi, NWi2, C("rumors", ["«ВЗРЫВ НА", "*КЫШТЫМСКОМ ЗАВОДЕ»"], "Пересказ донесений в оценке ЦРУ, 1981", BG4), NWtxt, rad(1020), NWtxt2, NPr3, NPdet],
 # 12 Medvedev
 [C("medv", ["ЖОРЕС", "*МЕДВЕДЕВ"], "«Нью Сайентист», 1976 · «Ядерная катастрофа на Урале», 1979", BG4), NWo1, fa(960), NPlake2, rad(1230), NWtxt, fa(30), NPr4],
 # 13 Turner
 [TU, C("should", ["«МОЖЕМ ЛИ —", "*И ДОЛЖНЫ ЛИ?»"], "Директор ЦРУ Стэнсфилд Тёрнер, 17 октября 1978", BG4), RE1, RE2, RE3, RE4, RE5,
  C("hand", ["«НЕ ЖДАТЬ,", "*ПОКА НАДАВЯТ»"], "Резолюция Тёрнера от руки", BG3), HAND],
 # 14 1981
 [NWc, NWo1, NWo2, NWo3, NWo4, NWhyp, NWh2, NWh3, C("little", ["«МАЛО", "*ОТНОШЕНИЯ»"], "ЦРУ о значении Кыштыма для атомной безопасности, 1981", BG5)],
 # 15 admission
 [C("1989", ["ИЮЛЬ", "*1989"], "Впервые признано на сессии Верховного Совета СССР", BG4), rad(1380), fa(810), C("66", ["66 СЛУЧАЕВ"], "хронической лучевой болезни рядом с местом аварии", BG2), rad(1230), NWmap, C("ines6", ["УРОВЕНЬ 6"], "по международной шкале ядерных событий", BG)],
 # 16 end
 [rad(219.5), AQ1, HAND, NWcor, C("32y", ["32 ГОДА", "*ТИШИНЫ"], "1957–1989", BG2), {"img": card("end_plain", ["АРХИВНЫЕ", "*ДОСЬЕ"], BG, "Подпишитесь и нажмите на колокольчик")}],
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
 [[CV("vA0", ["ЯДЕРНЫЙ", "ВЗРЫВ =", "*«СИЯНИЕ»"], None, BG)], [rad(219.5), fa(163)], [CV("vA2", ["«ВСЕ ПРИЗНАКИ", "*ПОЛЯРНОГО", "*СИЯНИЯ»"], "«Челябинский рабочий», 6.10.1957", BG2), rad(221)], [fa(810), rad(1050)], [CV("vAend", ["ПОЛНОЕ ДЕЛО", "*5 ЯНВАРЯ"], "Подпишитесь на «Архивные досье»", BG5)]],
 [[CV("vB0", ["ЦРУ", "СОВЕТОВАЛИ", "*МОЛЧАТЬ"], None, BG4)], [TU, RE1], [RE3, RE4], [HAND], [CV("vBend", ["ПОЛНОЕ ДЕЛО", "*5 ЯНВАРЯ"], "Подпишитесь на «Архивные досье»", BG5)]],
 [[CV("vC0", ["23 СЕЛА", "*СТЁРЛИ", "*С КАРТЫ"], None, BG5)], [rad(381), fa(1050)], [rad(1200), fa(870)], [NWcor, fa(1110)], [CV("vCend", ["ПОЛНОЕ ДЕЛО", "*ПО ССЫЛКЕ"], "Кыштым, 1957: 32 года тишины", BG2)]],
]
hooks = ["ЯДЕРНЫЙ ВЗРЫВ =\\N{\\c&H3030E0&}«СЕВЕРНОЕ СИЯНИЕ»", "ЦРУ СОВЕТОВАЛИ\\N{\\c&H3030E0&}МОЛЧАТЬ", "23 СЕЛА\\N{\\c&H3030E0&}СТЁРЛИ С КАРТЫ"]
ends = ["ПОЛНОЕ ДЕЛО —\\N5 ЯНВАРЯ НА КАНАЛЕ.\\NПОДПИШИТЕСЬ!", "ПОЛНОЕ ДЕЛО —\\N5 ЯНВАРЯ НА КАНАЛЕ.\\NПОДПИШИТЕСЬ!", "ЧЕМ ВСЁ ЗАКОНЧИЛОСЬ —\\NВ ПОЛНОМ ДЕЛЕ.\\NССЫЛКА ПОД ВИДЕО"]
shorts = []
for n, sh in enumerate(SHORTS):
    shorts.append({"out": f"/home/claude/ky/out/short_ky{n}.mp4", "hook": hooks[n], "endcard": ends[n],
                   "segments": [{"text": a, "cap": b, "shots": SH_SHOTS[n][i]} for i, (a, b) in enumerate(sh)]})
spec = {"out": "/home/claude/ky/out/kyshtym1957_long.mp4", "workdir": "/home/claude/ky/work",
        "title": "КЫШТЫМ, 1957", "subtitle": "ЯДЕРНАЯ КАТАСТРОФА, О КОТОРОЙ МОЛЧАЛИ 32 ГОДА", "title_bg": BG2, "title_after": 1,
        "intro_chapter": "«Полярное сияние» над Уралом", "voice": {"gtts": "ru-RU-Chirp3-HD-Zephyr", "rate": 1.0},
        "music": [M + "loc-jukebox-762933-largo.mp3", M + "loc-jukebox-762792-elegie.mp3", M + "loc-jukebox-133349-andante.mp3", M + "loc-jukebox-262192-nearer-my-god-to-thee.mp3"],
        "endcard": "ПОДПИШИТЕСЬ И НАЖМИТЕ НА КОЛОКОЛЬЧИК\\N{\\c&H3030E0&}ПИШИТЕ В КОММЕНТАРИЯХ!",
        "segments": segs, "shorts": shorts}
os.makedirs("/home/claude/ky/out", exist_ok=True)
out = "/home/claude/backyard/tools/docs/specs/kyshtym1957.json"
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print("ok", len(segs), "segments ->", out)
