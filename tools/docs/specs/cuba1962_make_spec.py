#!/usr/bin/env python3
"""Spec generator: «13 дней до ядерной войны: что ЦРУ увидело на снимках над Кубой» (Карибский кризис, 1962).
Sources (all opened 2026-12-27):
- FRUS 1961-63 v.X (TEI, raw.githubusercontent.com/HistoryAtState/frus/master/volumes/frus1961-63v10.xml):
  d385 (McCone memo 23.08.1962: Jupiters «useless but difficult politically to remove»), d420 (McCone honeymoon cables
  29.08-20.09: 10.09 «ensuring secrecy of some offensive capability such as MRBMs», 16.09, 20.09 «unexpected risks»),
  d433 SNIE 85-3-62 19.09.1962 («incompatible with Soviet practice to date»; ranges Philadelphia/Cleveland/Oklahoma City).
- FRUS 1961-63 v.XI (frus1961-63v11.xml): d16 (Heyser 14.10, 928 photos/6 min, 3 MRBM sites, 8 transporters, 4 erectors,
  15.10 IRBM Guanajay, 21 IL-28 crates; Bundy memo 4.03.1963 «hell of a secret», «you were tired»), d17 (PHIBRIGLEX-62,
  «Ortsac»), d18 (16.10 transcript: «we're going to take out these missiles»; McNamara on communications/control of warheads),
  d29 (Gromyko 18.10 «defensive»), d44 (JFK 22.10), d49 (OAS/UN 23.10), d59 (U Thant), d61 (Khrushchev 24.10 «abyss»),
  d84 (26.10 «knot of war»), d85 (Scali-Fomin), d91 (27.10 Turkey, sentries), d94 (ExComm 27.10: U-2 over USSR, U-2 shot down,
  Taylor, McNamara «500 sorties», invasion «almost inevitable»), d96 (RFK-Dobrynin 27.10, crossed-out «four or five months»),
  d102 (Khrushchev 28.10 dismantle/crate/return), d103/d130 (IL-28), d142 (Kuznetsov-McCloy: 24+16 sites, 42 missiles,
  dismantled by 2.11), d139 (CIA estimate probable 48), d189 (20.11 lifting blockade).
- CIA Reading Room (archive.org): 0001264820 (TDCS-3/522,702, distr. 18.09.1962, info 7.09: Pinar del Rio zone «believed to be
  concerned with missiles»), 0000262091 (SNIE 85-3-62), cia-rdp92b01090r002600080068-8 (Historical Analysis of U-2 Overflights,
  24.10.1962: weather cancellations 16.09, 22.09, 2.10; SAC from 12.10), cia-rdp78t05449a000200030001-8 (Joint Evaluation 18.10:
  8 launchers/16 missiles, 18 hours, refire 5 h), 06505271 (Supplement 8, 0200 28.10: no direct knowledge of warheads, 24 MRBM
  launchers operational, salvo 6-8 h, based on low-level photography of 26.10), cia-rdp80b01676r001800010026-6 (27.10: 27 IL-28,
  AA fire after 1100), cia-rdp79t00429a000600040010-9 (15.11: 12-16,000 troops), cia-rdp80b01676r002800010003-0 (16.11 PFIAB review).
- J. H. Hansen, «Soviet Deception in the Cuban Missile Crisis», Studies in Intelligence 46/1 (2002), cia.gov: Anadyr, skis/felt
  boots/parkas, 8 ports, 18-20 days, below decks ~120°F, rations in darkness, no letters, 57 voyages, Indigirka 4.10 (99 charges
  per one source, ~2/3), TASS 11.09, Dobrynin 4.09, ~41,900 personnel = quadruple US estimate.
- NARA Prologue 2012 «Cuban missiles» (archives.gov): 35 Luna warheads, 4 submarines with 15-kt torpedoes, B-59/Savitsky
  «within seconds», learned ~40 years later, Power DEFCON 2 on own authority uncoded, Jupiters «within several months».
- Wikipedia (wikiwand) Rudolf Anderson: 27.10.1962 over Banes, S-75, age 35, first Air Force Cross.
Visuals (US government works, public domain): DoD «One Week in October» (1963, archive.org 202866_One_Week_in_October),
USIA «Cuba: World Verdict» (gov.archives.arc.52714), «Cuban Crisis, background briefing by Secretary of Defense McNamara»
(1963, 111-lc-48209), «Kennedy address, Cuba» (gov.archives.arc.51510), Universal Newsreel v35 r88, 111-lc-46703,
USAF-34159 (DFC to 4080th SRW pilots 28.11.1962). Run: python3 cuba1962_make_spec.py"""
import json, sys, os
sys.path.insert(0, "/home/claude/backyard/tools/docs")
import cards
cards.OUT = "/home/claude/cu/cards/"; os.makedirs(cards.OUT, exist_ok=True)
from cards import card
exec(open("/home/claude/cu/script.py").read())  # SEG, SHORTS (narration; also stored in this spec)
F = "/home/claude/cu/film/"; HI = "/home/claude/cu/hi/"; IMG = "/home/claude/cu/img/"; M = "/home/claude/long/music/"
def o(t): return {"clip": F + "owk.mp4", "ss": t}      # One Week in October
def w(t): return {"clip": F + "wv.mp4", "ss": t}       # Cuba: World Verdict
def mc(t): return {"clip": F + "mcn.mp4", "ss": t}     # McNamara briefing 1963 (photos)
def jf(t): return {"clip": F + "jfk.mp4", "ss": t}     # JFK address 22.10
def un(t): return {"clip": F + "un88.mp4", "ss": t}
def us(t): return {"clip": F + "usafbw.mp4", "ss": t}
def cc(t): return {"clip": F + "cc.mp4", "ss": t}
def im(p, box=None):
    s = {"img": (HI if not p.endswith(".jpg") else IMG) + p}
    if box: s["box"] = box
    return s
MB = [240, 0, 1680, 1080]   # crop pillarbox of the McNamara film stills
BG = IMG + "m680.jpg"; BG2 = IMG + "o1005.jpg"
def C(name, lines, sub=None, bg=BG): return {"img": card(name, lines, bg, sub)}
TEL1 = im("tel1.png", [0, 150, 1360, 760]); TEL2 = im("tel2.png", [0, 450, 1360, 820])
SN1 = im("snie1.png"); SN12 = im("snie12.png", [0, 400, 1360, 900]); SN12b = im("snie12.png", [0, 1000, 1360, 1420])
JE2 = im("je2.png"); JE3 = im("je3.png", [0, 150, 1360, 760])
S8A = im("s8a.png"); S8B = im("s8b.png", [0, 600, 1360, 1120])
NOV1 = im("nov1.png"); NOV3 = im("nov3.png", [0, 1130, 1360, 1580])
SIT = im("sit1.png", [0, 620, 1360, 1110]); U2A = im("u2a.png", [0, 250, 1360, 900]); U2T = im("u2t.png", [0, 150, 1360, 1150])
REV = im("rev3.png", [0, 100, 1360, 900])
PH1 = im("m680.jpg", MB); PH2 = im("m905.jpg", MB); PH3 = im("m1255.jpg", MB); PH4 = im("m1430.jpg", MB)
MAP = im("m1630.jpg", MB); RING = im("o1005.jpg"); IL28 = im("o985.jpg"); SITE = im("w1185.jpg"); SHIP = im("w1225.jpg")
AER = im("o45.jpg")

SHOTS = [
 # 0 hook
 [C("hook", ["13 ДНЕЙ", "*ДО ЯДЕРНОЙ ВОЙНЫ"], "Рассекреченные документы ЦРУ и Белого дома", BG), mc(680), o(45), o(1465), PH1],
 # 1 Anadyr
 [o(445), w(445), o(565), C("anadyr", ["«АНАДЫРЬ»"], "Лыжи, валенки и тёплые куртки — для острова в тропиках", IMG + "o25.jpg"), o(905), o(1565), w(1225), SHIP],
 # 2 Pinar del Rio
 [TEL1, o(325), TEL2, AER, o(25), C("zone", ["САН-КРИСТОБАЛЬ"], "Через месяц именно здесь найдут ракеты", IMG + "o1385.jpg")],
 # 3 Jupiters in Turkey
 [o(1465), o(145), mc(130), C("jupiter", ["«БЕСПОЛЕЗНЫ,", "*НО УБРАТЬ ТРУДНО»"], "Макнамара о ракетах «Юпитер» в Турции, 23.08.1962"), o(1405), o(805)],
 # 4 McCone honeymoon
 [o(1425), o(825), C("mccone", ["ДИРЕКТОР ЦРУ", "*ПРОТИВ АНАЛИТИКОВ"], "Телеграммы Маккоуна из Франции, сентябрь 1962"), mc(705), o(1305), PH4],
 # 5 SNIE
 [SN1, SN12, o(1145), C("tass", ["«НЕ НУЖНО", "*И НЕ СОБИРАЕТСЯ»"], "Заявление ТАСС, 11.09.1962", BG2), SN12b, w(1265)],
 # 6 weather
 [U2A, o(1325), U2T, o(1245), o(1225), us(25), o(1205)],
 # 7 Heyser
 [C("heyser", ["928 СНИМКОВ", "*ЗА 6 МИНУТ"], "U-2 майора Хейзера над Кубой, 14.10.1962", IMG + "o45.jpg"), o(45), PH1, mc(655), SITE, IL28, mc(905), o(1465)],
 # 8 «take out»
 [mc(1255), PH3, JE2, JE3, MAP, mc(1530), RING, o(345), o(1345)],
 # 9 Gromyko
 [o(1465), w(485), C("gromyko", ["«ТОЛЬКО", "*ОБОРОНИТЕЛЬНОЕ»"], "Громыко — Кеннеди, 18.10.1962"), o(1125), PH2],
 # 10 quarantine
 [jf(25), jf(205), w(1265), un(25), o(1125), o(1365), o(1445), o(1405)],
 # 11 low-level
 [o(505), SIT, IL28, S8A, o(725), us(105), us(325), us(385)],
 # 12 knot of war
 [C("knot", ["«УЗЕЛ", "*ВОЙНЫ»"], "Письмо Хрущёва Кеннеди, 26.10.1962"), o(1145), o(1185), w(485), o(1545), o(1485)],
 # 13 Black Saturday
 [C("black", ["ЧЁРНАЯ", "*СУББОТА"], "27 октября 1962 года"), o(1225), o(1325), o(765), o(1405), o(645), o(865), o(1365)],
 # 14 submarines
 [o(1345), o(1365), C("sub", ["Б-59"], "Ядерная торпеда на борту", IMG + "o1385.jpg"), o(1505), o(1305), o(1265)],
 # 15 RFK-Dobrynin
 [o(965), o(1465), C("ultimatum", ["«НЕ УЛЬТИМАТУМ,", "*А КОНСТАТАЦИЯ ФАКТА»"], "Роберт Кеннеди — послу Добрынину, 27.10.1962"), o(1165), C("crossed", ["«ЧЕТЫРЕ-ПЯТЬ", "*МЕСЯЦЕВ»"], "Зачёркнутая фраза в отчёте Р. Кеннеди"), o(1485)],
 # 16 28 October
 [S8A, S8B, mc(1430), o(1585), w(1225), o(1525)],
 # 17 42 missiles
 [o(1125), C("42", ["42 РАКЕТЫ"], "Цифра, которую назвал Кузнецов", IMG + "w1225.jpg"), SHIP, w(1245), o(985), jf(905)],
 # 18 what CIA didn't know
 [NOV1, NOV3, C("41900", ["≈ 41 900", "*ВМЕСТО 12–16 ТЫСЯЧ"], "Советские военные на Кубе: оценка ЦРУ и реальность"), REV, us(165), us(485), o(1585)],
 # 19 end
 [PH4, o(1465), {"img": "/home/claude/cu/cards/end_plain.png"}],
]
assert len(SHOTS) == len(SEG), (len(SHOTS), len(SEG))
segs = []
for (chap, text, quote), shots in zip(SEG, SHOTS):
    s = {"text": text, "shots": shots, "quote": quote}
    if chap and segs: s["chapter"] = chap
    segs.append(s)

SH_SHOTS = [
 [[mc(680), PH1], [AER, o(45)], [SITE, RING], [SN12, SN1], [TEL2]],
 [[o(1345), o(1365)], [o(1505), o(1305)], [o(1225), o(925)], [mc(1255), o(1465)], [S8B]],
]
shorts = []
hooks = ["РАКЕТЫ НА КУБЕ —\\NА ПРЕЗИДЕНТУ\\N{\\c&H3030E0&}НИ СЛОВА ДО УТРА", "ЯДЕРНАЯ ТОРПЕДА\\NГОТОВА К ПУСКУ\\N{\\c&H3030E0&}27 ОКТЯБРЯ 1962"]
for n, sh in enumerate(SHORTS):
    shorts.append({"out": f"/home/claude/cu/out/short_cuba{n}.mp4", "hook": hooks[n],
                   "endcard": "ЧЕМ ВСЁ ЗАКОНЧИЛОСЬ —\\NВ ПОЛНОМ ДЕЛЕ.\\NССЫЛКА ПОД ВИДЕО",
                   "segments": [{"text": a, "cap": b, "shots": SH_SHOTS[n][i]} for i, (a, b) in enumerate(sh)]})
spec = {"out": "/home/claude/cu/out/cuba1962_long.mp4", "workdir": "/home/claude/cu/work",
        "title": "13 ДНЕЙ", "subtitle": "ЧТО ЦРУ УВИДЕЛО НАД КУБОЙ", "title_bg": BG, "title_after": 1,
        "intro_chapter": "«Чертовски большой секрет»", "voice": {"gtts": "ru-RU-Chirp3-HD-Zephyr", "rate": 1.0},
        "music": [M + "loc-jukebox-762933-largo.mp3", M + "loc-jukebox-133349-andante.mp3", M + "loc-jukebox-262192-nearer-my-god-to-thee.mp3"],
        "endcard": "ПОДПИШИТЕСЬ, ЧТОБЫ НЕ ПРОПУСТИТЬ\\NНОВЫЕ ДЕЛА\\N{\\c&H3030E0&}ПИШИТЕ В КОММЕНТАРИЯХ!",
        "segments": segs, "shorts": shorts}
os.makedirs("/home/claude/cu/out", exist_ok=True)
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cuba1962.json"), "w"), ensure_ascii=False, indent=1)
print("ok", len(segs), "segments")
