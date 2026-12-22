#!/usr/bin/env python3
"""Spec generator: «РОЖДЕСТВО 1950: эвакуация из Хыннама — как ЦРУ проспало Китай | Рассекреченные документы».
Sources (all opened 2026-12-22):
- FRUS 1950 vol. VII (Korea), TEI from github.com/HistoryAtState/frus (frus1950v07.xml):
  d665 (CIA memo 12.10.1950 «Threat of Full Chinese Communist Intervention in Korea»), d680 (Wake Island 15.10.1950),
  d881 (24.11 «MacArthur's offensive»), d888 (MacArthur 28.11 «entirely new war»), d893 (NSC 28.11, VP Barkley on «home by Christmas»),
  d909 (ed. note: Truman press conference 30.11.1950, atomic bomb + White House release), d927 (Clubb 1.12, «concealed penetration»),
  d940 + Jessup annex (3.12: «48 to 72 hours», «crash state», Wonsan/Hungnam, Dunkirk), d947 (MacArthur 3.12 «entirely new power»),
  d949 (3.12 Acheson «greatest appeasers… Dunkirk»), d950 (Nehru anxiety), d961/d967 (4.12 Attlee briefing, X Corps evacuation),
  d1002 (7.12 «couldn't leave the Koreans to be murdered»), d1003 (7.12 «if a man's word wasn't any good…»), d1004 (MiGs),
  d1007 (8.12 Collins at Hungnam), d1065 (Muccio 18.12), d1099 (JCS 29.12, footnotes: CX 50635 of 7.12; Walker death; Ridgway 26.12),
  d1101 (MacArthur 30.12).
- CIA Reading Room (archive.org): 0000121494 (12.10.1950 memo, pages 3 and 6), CIA-RDP86B00269R000300040011-2 (NIE-2/1, 24.11.1950),
  CIA-RDP82-00457R006500780010-1 (information report 19.12.1950 «Soviet Promises on Chinese Communist Intervention»).
- US Navy NHHC «The Hungnam and Chinnampo Evacuations» (9–24.12.1950; 105,000 military, 17,500 vehicles, 350,000 measurement tons,
  91,000 civilians; Missouri on 23.12; demolition 24.12). MARAD «SS Meredith Victory» (Gallant Ship; 35 crew + 12 passengers design,
  >14,000 refugees, Koje-do on Christmas Day, five babies, no lives lost).
Visuals: NARA films 111-ADC-10381 «The Hungnam Story», 428-NPC-168 (24.12.1950), 428-NPC-173, 111-ADC-8632, 111-ADC-8618 (US Army/Navy, PD);
US Navy/USMC/NARA photos via Wikimedia Commons (PD): 80-G-424297 and 80-G-K-11770/11771 (USS Begor, 24.12.1950), NARA 520781/520782/
520788/531394, 80-G-423979, Chosin.jpg, Koreacloseairsupport1950, Wake Island 1950 (Truman Library/US Army), NARA 200257 (Attlee arrival).
Run: python3 hungnam1950_make_spec.py"""
import json, sys
sys.path.insert(0, "/home/claude/hn/lib")
from cards import card, paper
H = "/home/claude/hn/hi/"; I = "/home/claude/hn/img/"; M = "/home/claude/long/music/"

def F(k): return {"clip": f"/home/claude/hn/fc/{k}.mp4", "ss": 0}
def im(n, box=None):
    s = {"img": I + n}
    if box: s["box"] = box
    return s
def hi(n, box=None):
    s = {"img": H + n}
    if box: s["box"] = box
    return s
def C(name, lines, bg=None, sub=None): return {"img": card(name, lines, bg and I + bg, sub)}
def CV(name, lines, bg=None, sub=None): return {"img": card(name + "_v", lines, bg and I + bg, sub, W=1080, H=1920)}
def P(name, text, src, head=None, hl=None): return {"img": paper(name, text, src, head, hl=hl)}
def PV(name, text, src, head=None, hl=None): return {"img": paper(name + "_v", text, src, head, W=1080, H=1920, hl=hl)}

FR = "Foreign Relations of the United States, 1950, vol. VII (Korea)"
WAKE = im("wake.jpg"); WAKE2 = im("wake2.jpg"); ATTLEE = im("attlee.jpg"); CHOSIN = im("chosin.jpg"); CORSAIR = im("corsair.jpg")
FLOAT = im("float_ref.jpg"); LST = im("lst_ref.jpg"); BLAST = im("hungnam_blast.jpg"); BEG3 = im("begor3.jpg"); BEG4 = im("begor4.jpg")
LCM = im("lcm.jpg"); MISSOURI = im("missouri.jpg"); SUPPLIES = im("supplies.jpg")
CIA_TITLE = hi("mfp-03.png", [0, 120, 1275, 560]); CIA_IND = hi("mfp-03.png", [0, 560, 1275, 1010]); CIA_CONC = hi("mfp-06.png", [0, 300, 1275, 620])
NIE_COVER = hi("nie-1.png"); NIE_CONC = hi("nie-5.png", [0, 300, 1275, 1120]); NIE_CAP = hi("nie-5.png", [620, 560, 1275, 900])
SOV_HEAD = hi("sov-1.png", [0, 40, 1275, 420]); SOV_PTS = hi("sov-1.png", [0, 860, 1275, 1450]); SOV_2 = hi("sov-2.png")

segs = [
 {"text": "«Не вероятно». Так в октябре 1950 года ЦРУ оценило угрозу, что Китай вступит в Корейскую войну. А генерал Макартур надеялся вывести армию из Кореи к Рождеству. Через десять недель, в Сочельник, над портом Хыннам встают огромные столбы дыма: американские сапёры взрывают причалы и склады, чтобы ничего не досталось наступающей китайской армии. Последние корабли уходят в море. Как это Рождество превратилось в «Дюнкерк» — по рассекреченным документам ЦРУ, Госдепартамента и Белого дома.",
  "shots": [C("hook", ["«НЕ ВЕРОЯТНО", "*В 1950 ГОДУ»"], "begor4.jpg", "Оценка ЦРУ, 12 октября 1950"), F("C315"), BEG4, F("C450")],
  "quote": "«…такие действия не вероятны в 1950 году». ЦРУ, 12.10.1950"},
 {"chapter": "Встреча на острове Уэйк",
  "text": "Пятнадцатое октября 1950 года. Крошечный остров Уэйк посреди Тихого океана. Сюда прилетает президент Трумэн, чтобы впервые лично встретиться с генералом Макартуром. Война в Корее идёт с июня. После высадки в Инчхоне армия ООН под командованием Макартура гонит северокорейцев на север, к китайской границе. Запись беседы рассекречена. Трумэн спрашивает прямо: каковы шансы, что вмешаются Китай или Советский Союз? Макартур отвечает: «Очень малы». В Маньчжурии у китайцев, по его словам, триста тысяч человек, переправиться через пограничную реку Ялу смогут максимум пятьдесят–шестьдесят тысяч. Авиации у них нет. И если они попробуют дойти до Пхеньяна, будет «величайшая бойня». А дальше — фраза, которую потом вспомнят многие: «Я надеюсь вывести Восьмую армию в Японию к Рождеству».",
  "shots": [WAKE, P("d680", "What are the chances for Chinese or Soviet interference?\nGeneral MacArthur: Very little. ... We are no longer fearful of their intervention. ... They have no Air Force.\nIt is my hope to be able to withdraw the Eighth Army to Japan by Christmas.", FR + ", doc. 680 — Wake Island Conference, October 15, 1950", "SUBSTANCE OF STATEMENTS MADE AT WAKE ISLAND CONFERENCE", hl=["Very little", "by Christmas"]), WAKE2, F("A15")],
  "quote": "«Я надеюсь вывести Восьмую армию в Японию к Рождеству». Макартур, 15.10.1950"},
 {"chapter": "ЦРУ: «не вероятно»",
  "text": "Мнение генерала совпадало с мнением разведки. За три дня до встречи, двенадцатого октября, ЦРУ подготовило для президента совершенно секретную записку «Угроза полномасштабного вмешательства китайских коммунистов в Корее». Её положили в папку с материалами к поездке на Уэйк. ЦРУ признаёт: китайские сухопутные войска способны вмешаться эффективно, хотя и не обязательно решающим образом. Но убедительных признаков такого намерения нет — несмотря на заявления Чжоу Эньлая и переброску войск в Маньчжурию. С военной точки зрения, пишут аналитики, самый удобный момент для вмешательства уже упущен. Вывод: если Советский Союз не решится на глобальную войну, полномасштабное вмешательство Китая в 1950 году не вероятно. Скорее всего, Пекин ограничится тайной помощью северокорейцам.",
  "shots": [CIA_TITLE, CIA_IND, CIA_CONC, C("notprob", ["ВМЕШАТЕЛЬСТВО КИТАЯ", "*«НЕ ВЕРОЯТНО»"], "chosin.jpg", "ЦРУ — президенту, 12 октября 1950")],
  "quote": "«…такие действия не вероятны в 1950 году». Записка ЦРУ, 12.10.1950"},
 {"text": "Позже в Госдепартаменте напишут об этом с горечью. Директор отдела по делам Китая Эдмунд Клабб первого декабря предупреждает: наша разведка о намерениях Москвы имеет серьёзные пробелы. И приводит пример — китайским коммунистам удалось скрытно проникнуть в Корею. Следующий «Пёрл-Харбор», пишет он, может оказаться ещё неожиданнее предыдущего.",
  "shots": [P("d927", "...we cannot be assured that we are adequately informed of the direction, scope and timing of Soviet intentions. ...the next \"Pearl Harbor\" may be even more surprising than the last. ...the Chinese Communist success in concealed penetration of Korea suggests possibilities...", FR + ", doc. 927 — Clubb to Rusk, December 1, 1950", "MEMORANDUM — OFFICE OF CHINESE AFFAIRS", hl=["concealed penetration", "Pearl Harbor"]), F("A180"), CHOSIN]},
 {"chapter": "Оценка в день наступления",
  "text": "Двадцать четвёртого ноября ЦРУ выпускает новую национальную оценку разведки — NIE-2/1, «Вмешательство китайских коммунистов в Корее». Китайские части уже воюют на севере полуострова. Но выводы осторожные: имеющиеся данные не позволяют сказать, решился ли Китай на полномасштабное наступление. И главное: по оценке разведки, у китайцев нет военных возможностей вытеснить силы ООН с полуострова. В тот же день, двадцать четвёртого ноября, войска Макартура начинают последнее большое наступление к реке Ялу. Через сутки китайская армия наносит ответный удар.",
  "shots": [NIE_COVER, NIE_CONC, NIE_CAP, F("A45")],
  "quote": "«…у них нет военных возможностей вытеснить силы ООН с полуострова». NIE-2/1, 24.11.1950"},
 {"chapter": "«Совершенно новая война»",
  "text": "Двадцать восьмого ноября из Токио в Вашингтон приходит телеграмма Макартура. Китайские войска действуют в Северной Корее крупными и всё растущими силами. Никакие ссылки на «добровольцев» больше не имеют ни малейшего смысла. «Мы столкнулись с совершенно новой войной». В тот же день в Белом доме собирается Совет национальной безопасности. Вице-президент Албен Баркли спрашивает: правда ли, что Макартур обещал вернуть солдат домой к Рождеству? И если обещал, знал ли он, что готовится? Трумэн отвечает: да, генерал это сказал, а выводы вице-президент может сделать сам. Баркли замечает: вернуть ребят домой он бы всё равно не смог.",
  "shots": [P("d888", "The Chinese military forces are committed in North Korea in great and ever increasing strength. No pretext of minor support under the guise of volunteerism or other subterfuge now has the slightest validity.\nWe face an entirely new war.", FR + ", doc. 888 — MacArthur to JCS, November 28, 1950", "COMMANDER IN CHIEF, FAR EAST — TO JOINT CHIEFS OF STAFF", hl=["entirely new war"]), F("A210"), CORSAIR,
            P("d893", "The Vice President spoke of General MacArthur's statement about getting the troops home by Christmas. ... The President said that MacArthur did make the statement and the Vice President would have to draw his own conclusions as to why.", FR + ", doc. 893 — National Security Council, November 28, 1950", "MEMORANDUM OF CONVERSATION — NSC MEETING", hl=["home by Christmas"])],
  "quote": "«Мы столкнулись с совершенно новой войной». Макартур, 28.11.1950"},
 {"chapter": "«Включая любое оружие»",
  "text": "Тридцатое ноября, утренняя пресс-конференция Трумэна. Президент говорит: мы предпримем все шаги, необходимые для военной обстановки. Журналист спрашивает: включая атомную бомбу? «Включая любое оружие, которое у нас есть». — «Значит, применение атомной бомбы активно рассматривается?» — «Оно рассматривалось всегда. Я не хочу, чтобы её применяли. Это ужасное оружие». В тот же день Белый дом срочно выпускает разъяснение: по закону применить бомбу может разрешить только президент, и такого разрешения не давалось. Но слова уже облетели мир. Премьер-министр Индии Неру через своего представителя в ООН передаёт американцам: упоминание атомной бомбы вызвало огромную тревогу.",
  "shots": [P("d909", "Q. Will that include the atomic bomb?\nThe President: That includes every weapon that we have.\nQ. ...Does that mean that there is active consideration of the use of the atomic bomb?\nThe President: There has always been active consideration of its use. I don't want to see it used. It is a terrible weapon...", FR + ", doc. 909 — President's news conference, November 30, 1950", "THE PRESIDENT'S NEWS CONFERENCE", hl=["every weapon", "active consideration"]), C("atom", ["«ВКЛЮЧАЯ ЛЮБОЕ", "*ОРУЖИЕ»"], "missouri.jpg", "Гарри Трумэн, 30 ноября 1950"), F("A285")],
  "quote": "«Применение рассматривалось всегда. Я не хочу, чтобы её применяли». Трумэн, 30.11.1950"},
 {"chapter": "Воскресенье, 3 декабря",
  "text": "Третье декабря, воскресенье. Госсекретарь Ачесон, министр обороны Маршалл и генерал Брэдли, глава Объединённого комитета начальников штабов, совещаются с президентом. Записи этих разговоров рассекречены. Маршалл говорит: положение очень плохое. Брэдли ещё мрачнее: через сорок восемь — семьдесят два часа может наступить обвал. Десятый корпус на северо-востоке, считает он, можно эвакуировать дней за пять. Порт Вонсан, вероятно, потеряем, но Хыннам, может быть, удержим. Маршалл добавляет: если китайцы бросят в бой авиацию, под угрозой окажется даже эвакуация в духе Дюнкерка. В тот же день Макартур телеграфирует: перед нами совершенно новая война против совершенно новой державы огромной военной силы.",
  "shots": [P("d940", "General Bradley also took an extremely pessimistic view of the military situation and thought that not more than 48 to 72 hours would elapse before it reached a crash state. ... He thought we might lose Wonsan but might hold Hungnam.\nGeneral Marshall said that even a Dunkirk type of evacuation might be prejudiced if the Chinese brought in their air.", FR + ", doc. 940 — meeting with the President, December 3, 1950", "MEMORANDUM — MEETING HELD ON DECEMBER 3, 1950", hl=["48 to 72 hours", "Dunkirk"]), F("A225"), C("crash", ["48–72 ЧАСА", "*ДО ОБВАЛА"], "chosin.jpg", "Генерал Омар Брэдли, 3 декабря 1950")],
  "quote": "«Не более 48–72 часов, прежде чем положение рухнет». Брэдли, 3.12.1950"},
 {"text": "Ачесон в тот вечер формулирует главный политический выбор. Если мы бросим корейцев и их перебьют, мы рискуем стать величайшими умиротворителями всех времён. А если будет Дюнкерк и нас вытеснят силой — это катастрофа, но не позор. Он же предлагает объявить в стране чрезвычайное положение, чтобы американцы поняли всю серьёзность момента. Шестнадцатого декабря Трумэн его объявит.",
  "shots": [P("d949", "There is danger of our becoming the greatest appeasers of all time if we abandon the Koreans and they are slaughtered; if there is a Dunkirk and we are forced out it is a disaster but not a disgraceful one.", FR + ", doc. 949 — Jessup, December 3, 1950", "MEMORANDUM OF CONVERSATION", hl=["greatest appeasers", "not a disgraceful one"]), F("A255"), F("A345")],
  "quote": "«Если будет Дюнкерк и нас вытеснят — это катастрофа, но не позор». Ачесон, 3.12.1950"},
 {"chapter": "Слово без подписи",
  "text": "Четвёртого декабря в Вашингтон прилетает британский премьер Клемент Эттли. Его встревожили слова об атомной бомбе. Военные готовят для него справку: войска ООН соберутся на трёх плацдармах, а Десятый корпус будет эвакуирован с северо-востока Кореи. Седьмого декабря Трумэн говорит Эттли: мы не можем оставить корейцев на убийство. Если нас разобьют в Корее — что ж, британцы после Дюнкерка не сдались. В тот же день, по секретной записи Филипа Джессапа, президент обещает: не будет рассматривать применение бомбы без консультаций с Британией. Эттли спрашивает: может, записать это? Трумэн отвечает: нет. Если слово человека ничего не стоит, бумага его не улучшит. Запись хранилась в единственном экземпляре.",
  "shots": [ATTLEE, P("d1003", "The Prime Minister asked whether this agreement should be put in writing, and the President replied no that it would not be in writing, that if a man's word wasn't any good it wasn't made any better by writing it down.", FR + ", doc. 1003 — Jessup, memorandum for the record, December 7, 1950", "TOP SECRET — EXCERPT FROM MEETING BETWEEN THE PRESIDENT AND PRIME MINISTER", hl=["not be in writing"]), C("word", ["«ЕСЛИ СЛОВО НИЧЕГО НЕ СТОИТ —", "*БУМАГА НЕ ПОМОЖЕТ»"], "attlee.jpg", "Трумэн — Эттли, 7 декабря 1950")],
  "quote": "«Если слово человека ничего не стоит, запись его не улучшит». Трумэн, 7.12.1950"},
 {"chapter": "Обещания Москвы",
  "text": "А что стояло за решением Пекина? Девятнадцатого декабря ЦРУ рассылает информационное донесение «Советские обещания по поводу вмешательства китайских коммунистов в корейскую войну». Источник засекречен, информация помечена как непроверенная. По её словам, до окончательного решения Москва заверила Пекин: после вступления китайских войск в войну помощь будет расширена. Вооружить и обучить двадцать четыре пехотные дивизии, две танковые и одну парашютно-десантную. Поставить новейшие самолёты, в том числе сто двадцать истребителей. Причём управлять ими для обороны китайской территории будут советские лётчики — пока не подготовят китайские экипажи. Ещё в ноябрьской оценке ЦРУ допускало, что СССР даст самолёты, советников и, возможно, «добровольцев». А посольство США в Сеуле в эти дни докладывает о воздушных боях с МиГами.",
  "shots": [SOV_HEAD, SOV_PTS, SOV_2, C("migs", ["120 ИСТРЕБИТЕЛЕЙ", "*И СОВЕТСКИЕ ЛЁТЧИКИ"], "corsair.jpg", "Донесение ЦРУ, 19 декабря 1950 (непроверенная информация)")],
  "quote": "«…советский лётный состав будет управлять этими самолётами для обороны территории Китая». ЦРУ, 19.12.1950"},
 {"chapter": "Плацдарм Хыннам",
  "text": "Седьмого декабря Макартур приказывает отходить на юг рубеж за рубежом, а Десятому корпусу — уходить из района Хыннама. На следующий день Объединённый комитет начальников штабов план утверждает. Начальник штаба армии генерал Лоутон Коллинз летает в Хыннам и докладывает в Белом доме: Седьмая дивизия, дошедшая было до Ялу, уже вся на плацдарме у Хамхына. Морская пехота с боями пробивается от Чосинского водохранилища к морю, по морозу. С девятого декабря флот начинает вывозить войска. Восемнадцатого посол США Джон Мучио телеграфирует: Десятый корпус продолжает отход из Хыннама, китайцы давят всё сильнее. Двадцать третьего к кораблям огневой поддержки присоединяется линкор «Миссури».",
  "shots": [CHOSIN, F("A75"), F("B30"), P("d1065", "Eighth Army and ROK forces remain out of contact with Chinese Communist forces. Tenth corps continues withdrawal from Hungnam with increasing CCF pressure reported.", FR + ", doc. 1065 — Ambassador Muccio, Seoul, December 18, 1950", "AMEMBASSY SEOUL — TELEGRAM 585", hl=["withdrawal from Hungnam"]), MISSOURI],
  "quote": "«Десятый корпус продолжает отход из Хыннама». Посол Мучио, 18.12.1950"},
 {"chapter": "Корабль чудес",
  "text": "К причалам и на берег тем временем стекаются тысячи корейцев. Они бегут от войны на юг и грузятся на всё, что держится на воде: десантные корабли, рыбацкие лодки, баржи. Флот США вывез из Хыннама около девяноста одной тысячи мирных жителей. Самая известная история — грузовое судно «Мередит Виктори» капитана Леонарда Ларю. Такие суда строили на тридцать пять человек экипажа и двенадцать пассажиров. Ларю взял на борт больше четырнадцати тысяч беженцев. Люди стояли вплотную на палубе и в трюмах, кто-то устроился прямо на бочках с авиатопливом. Через минные поля судно дошло до Пусана в Сочельник, а на Рождество высадило людей на острове Кочжедо. По данным морской администрации США, в пути родились пятеро детей, и ни один человек не погиб.",
  "shots": [FLOAT, F("C255"), LST, F("C495"), C("ship", ["14 000 БЕЖЕНЦЕВ", "*НА СУДНЕ ДЛЯ 12 ПАССАЖИРОВ"], "float_ref.jpg", "«Мередит Виктори», Рождество 1950")],
  "quote": "Флот США вывез из Хыннама около 91 000 мирных жителей (NHHC)"},
 {"chapter": "Сочельник",
  "text": "К Сочельнику флот вывозит сто пять тысяч военных, семнадцать с половиной тысяч танков и других машин и триста пятьдесят тысяч тонн грузов. Двадцать четвёртого декабря, когда корабли отходят от берега, сапёры подрывают всё, что осталось. Причалы, краны, склады превращаются в груду искорёженного металла — так описывает это история ВМС США. На снимке — эсминец-транспорт «Бегор» на фоне взрывов. Солдаты, которым обещали Рождество дома, встречают его на кораблях. А накануне, двадцать третьего декабря, в автокатастрофе погибает командующий Восьмой армией генерал Уолтон Уокер. Двадцать шестого его место займёт генерал Мэтью Риджуэй.",
  "shots": [F("B45"), SUPPLIES, F("C120"), BLAST, F("C360"), BEG3],
  "quote": "105 000 военных, 17 500 машин, 350 000 тонн грузов — к 24.12.1950 (ВМС США)"},
 {"chapter": "После праздника",
  "text": "Двадцать девятого декабря Объединённый комитет начальников штабов отправляет Макартуру сообщение с пометкой: содержание — только вам, начальнику штаба и Риджуэю. Похоже, говорится там, китайцы способны вытеснить силы ООН из Кореи, если захотят. Корея — не то место, где стоит вести большую войну. И условие: если войска отступят к реке Кымган и китайцы соберут против них крупные силы, придётся дать приказ об отходе в Японию. Через день Макартур отвечает своим планом: блокировать побережье Китая, разрушить его промышленность корабельной артиллерией и авиацией, привлечь войска с Формозы. Вашингтон на это не пошёл. В апреле 1951 года Трумэн отстранит Макартура от командования. Эвакуации в Японию так и не понадобилось: фронт остановился недалеко от тридцать восьмой параллели, и в 1953 году там подписали перемирие.",
  "shots": [P("d1099", "It appears from all estimates available that the Chinese Communists possess the capability of forcing United Nations forces out of Korea if they choose to exercise it. ... We believe that Korea is not the place to fight a major war.", FR + ", doc. 1099 — JCS to MacArthur, December 29, 1950", "TOP SECRET — OPERATIONAL IMMEDIATE — JCS 99935", hl=["not the place to fight a major war"]),
            P("d1101", "...we could: (1) Blockade the coast of China; (2) Destroy through naval gunfire and air bombardment China's industrial capacity to wage war; (3) Secure reinforcements from the Nationalist garrison on Formosa...", FR + ", doc. 1101 — MacArthur to the Department of the Army, December 30, 1950", "PERSONAL FOR JCS — C-52391", hl=["Blockade the coast of China"]), F("B450"), F("A405")],
  "quote": "«Корея — не то место, где стоит вести большую войну». ОКНШ, 29.12.1950"},
 {"text": "Вот такое Рождество 1950 года: оценки, которые не сбылись, атомная бомба в ответах на вопросы журналистов и самая большая морская эвакуация той войны. А как думаете вы: разведка ошиблась — или генералы не хотели слышать неудобные выводы? Напишите в комментариях. И подпишитесь и нажмите на колокольчик, чтобы не пропустить новые выпуски.",
  "shots": [BEG4, F("B585"), C("end", ["РАЗВЕДКА ОШИБЛАСЬ —", "*ИЛИ ЕЁ НЕ СЛУШАЛИ?"], "hungnam_blast.jpg", "Пишите в комментариях")]},
]

shorts = [
 {"out": "/home/claude/hn/out/short_cia.mp4", "hook": "ЦРУ: КИТАЙ\\N{\\c&H3030E0&}НЕ ВМЕШАЕТСЯ", "endcard": "ЧЕМ ВСЁ ЗАКОНЧИЛОСЬ —\\NВ ПОЛНОМ ДЕЛЕ.\\NССЫЛКА ПОД ВИДЕО",
  "segments": [
   {"text": "«Не вероятно». Так ЦРУ в октябре 1950 года оценило шансы, что Китай вступит в Корейскую войну.", "cap": "«Не вероятно» — ЦРУ о Китае, октябрь 1950.",
    "shots": [CV("s_notprob", ["«НЕ ВЕРОЯТНО»", "*ЦРУ, 1950"], "chosin.jpg"), hi("mfp-06.png", [0, 300, 1275, 620])]},
   {"text": "Генерал Макартур говорит президенту Трумэну: шансы очень малы. И надеется вывести армию к Рождеству.", "cap": "Макартур: шансы «очень малы». Армию выведем к Рождеству.",
    "shots": [WAKE2, F("A15")]},
   {"text": "Двадцать четвёртого ноября новая оценка разведки: вытеснить войска ООН из Кореи у Китая сил нет. В тот же день Макартур начинает наступление.", "cap": "24 ноября разведка: у Китая нет сил вытеснить ООН. Макартур наступает.",
    "shots": [hi("nie-5.png", [620, 560, 1275, 900]), F("A45")]},
   {"text": "Через несколько дней он телеграфирует: мы столкнулись с совершенно новой войной.", "cap": "Через 4 дня: «совершенно новая война».",
    "shots": [CV("s_newwar", ["«СОВЕРШЕННО", "*НОВАЯ ВОЙНА»"], "corsair.jpg", "Макартур, 28.11.1950"), F("A180")]},
   {"text": "А Трумэн на вопрос об атомной бомбе отвечает: применение рассматривалось всегда.", "cap": "Трумэн об атомной бомбе: «рассматривалось всегда».",
    "shots": [CV("s_atom", ["АТОМНАЯ БОМБА:", "*«РАССМАТРИВАЛАСЬ ВСЕГДА»"], "missouri.jpg", "Трумэн, 30.11.1950"), F("C315")]},
   {"text": "Чем всё закончилось — в полном деле. Жмите на ссылку под видео.", "cap": "Чем всё закончилось — в полном деле. Ссылка под видео.",
    "shots": [CV("s_end", ["РОЖДЕСТВО 1950", "*ПОЛНОЕ ДЕЛО — ПО ССЫЛКЕ"], "begor4.jpg")]},
  ]},
]

spec = {"out": "/home/claude/hn/out/hungnam1950_long.mp4", "workdir": "/home/claude/hn/work",
        "title": "РОЖДЕСТВО 1950", "subtitle": "КОРЕЙСКИЙ ДЮНКЕРК", "title_bg": I + "begor3.jpg", "title_after": 1,
        "intro_chapter": "Сочельник в Хыннаме",
        "voice": {"gtts": "ru-RU-Chirp3-HD-Zephyr", "rate": 1.0},
        "music": [M + "loc-jukebox-762933-largo.mp3", M + "loc-jukebox-133349-andante.mp3", M + "loc-jukebox-659763-memories-of-christmas.mp3", M + "loc-jukebox-262192-nearer-my-god-to-thee.mp3"],
        "endcard": "ПОДПИШИТЕСЬ, ЧТОБЫ НЕ ПРОПУСТИТЬ\\NНОВЫЕ ДЕЛА\\N{\\c&H3030E0&}ПИШИТЕ В КОММЕНТАРИЯХ!",
        "segments": segs, "shorts": shorts}
json.dump(spec, open("/home/claude/backyard/tools/docs/specs/hungnam1950.json", "w"), ensure_ascii=False, indent=1)
n = sum(len(s["text"]) for s in segs); ns = sum(len(s["text"]) for s in shorts[0]["segments"])
print("long chars", n, "short chars", ns)
