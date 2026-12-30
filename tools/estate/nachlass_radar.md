# Радар наследственных распродаж (Haushalts-/Wohnungs-/Nachlassauflösung) — с 07.12.2026

Пользователь (Ilie, Iltan Räumung, Stade) 07.12.2026 попросил «запусти радар наследственных распродаж и кляйненцаген тоже проверь».
Цель: находить распродажи целых квартир/домов (мебель, техника, инструмент, антиквариат) дёшево или даром — для склада/перепродажи.
Только поиск и чтение: никому не писать, ничего не покупать, не резервировать, не принимать cookie-баннеры.

## Где искать
1. Kleinanzeigen через Claude in Chrome (сайт закрыт для WebFetch). Открыть https://www.kleinanzeigen.de/s-21682/haushaltsaufloesung/k0l2827r100
   и со страницы через fetch() + DOMParser пройти запросы (стр. 1–2):
   haushaltsaufloesung, wohnungsaufloesung, hausaufloesung, nachlass, nachlassaufloesung, alles-muss-raus,
   raeumungsverkauf, garagenflohmarkt, hofflohmarkt, zu-verschenken-wohnungsaufloesung
   URL-шаблон: /s-21682/[seite:2/]<запрос>/k0l2827r100 (l2827 = Stade, r100 = 100 км (с 17.12 по просьбе пользователя; раньше 50)). Объявления: article[data-href].
   Детали объявления: #viewad-price, #viewad-locality, #viewad-description-text.
2. WebSearch: «Haushaltsauflösung <город> Termin», «Nachlassverkauf Stade», «Hausflohmarkt Buxtehude» и т.п.

## Фильтр
- Оставлять: распродажа ЦЕЛОГО хозяйства (заголовок «Haushaltsauflösung/Wohnungsauflösung/Hausauflösung/Nachlassauflösung»,
  «Alles muss raus», «viele Möbel», дата/время распродажи, «zu verschenken» мебель целиком).
- Убирать: фирмы-конкуренты (Entrümpelung-Service, Profi, Entsorgung, Sperrmüll, Ankauf, Festpreis…), одиночные вещи,
  поиск «suche Trödel» (это скупщики, не клиенты).
- Приоритет: ближе к Штаде (Niedersachsen 216xx/217xx), затем Гамбург (через Эльбтуннель). Шлезвиг-Гольштейн за Эльбой — только если крупное.
- Отдельно отмечать ЛИДЫ для Iltan Räumung: люди, которые ищут, кто освободит квартиру («suche Entrümpelung», «wer räumt», «muss bis … leer sein»).

## Учёт
tools/estate/nachlass_seen.json — {id: {first_seen, title, ort, km}}. Новое = id не в файле. Коммитить (git -c user.name=ilieraducan -c user.email=katovski32@gmail.com; pull --rebase перед push).

## Отчёт (по-русски)
Только НОВЫЕ: км | город | что продают | цена | дата/время распродажи | ссылка. Лиды — первыми с пометкой 🔔.
Если нового нет — одна строка «новых распродаж нет». Также в Drive: папка 190ckr7gAZvjXTnLaIk2nIeKcj9-3dM5m, «<YYYY-MM-DD HH:MM> Радар распродаж».

## ♻️ Модуль «Цветмет / лом» (решение пользователя 29.12.2026 «да, добавь»)
Цель: дешёвый или бесплатный цветной металл (медь/Kupfer, латунь/Messing, алюминий, кабель, бронза, цинк, свинец, электромоторы, радиаторы) — купить/забрать, рассортировать, почистить и сдать в приёмку. Только поиск и чтение: никому не писать, ничего не покупать и не ставить ставки.

### Источники (каждый запуск)
1. Kleinanzeigen (тем же способом, радиус r100 от Штаде l2827): запросы
   kupfer-schrott, kupferkabel, kabelreste, kupferrohr, messing-schrott, messing-armaturen, alu-schrott, aluprofile, buntmetall, altmetall-abholung, schrott-zu-verschenken, elektromotor-schrott, heizkoerper-kupfer.
   URL: /s-21682/<запрос>/k0l2827r100 (стр. 1). Оставлять: продают/отдают металл (лучше «zu verschenken», «Abholung», «Selbstabholer», большие количества кг/ведра/паллеты). Убирать: скупщики («kaufe», «Ankauf», «suche», «hole kostenlos ab» — это конкуренты), инструменты/сантехнику новую.
2. VEBEG (vebeg.de, через WebFetch/WebSearch или Chrome): текущие тендеры в категориях «Schrott», «NE-Metalle», «Kabel», «Altmetall» по всей Германии; отмечать лоты в Нижней Саксонии/Гамбурге/Шлезвиг-Гольштейне/Бремене, вес, срок подачи (Gebotsfrist).
3. Аукционы банкротств/распродаж цехов (WebSearch, раз в день достаточно): «Kupfer Schrott Auktion», «Kabel Restposten Auktion Insolvenz», «Buntmetall Auktion Niedersachsen», площадки netbid.com, surplex.com, industrie-auktionen.de, zoll-auktion.de (категория Metall/Schrott). Только лоты с реальным металлом, в пределах ~150 км от Штаде или с доставкой.

### Оценка
Для каждой находки: что за металл, примерный вес (если указан), цена/«даром», км, грубая выгода по текущим ценам приёмки (ориентир: meltvalue.com/de/schrottpreise — Kupfer Millberry, Messing gemischt, Alu Profil/gemischt; брать нижнюю границу, это не цена приёмки). Помечать ⚠️, если происхождение сомнительно (дёшево много кабеля/меди без объяснения — риск краденого, Hehlerei).

### Учёт и отчёт
Тот же nachlass_seen.json (id с префиксом «m:» для металла, «vebeg:» / «auk:» для аукционов). В отчёте радара отдельный блок «♻️ Цветмет» (только новое): км | город | металл | вес | цена | ссылка; аукционы — с датой окончания. Если нового нет — строка «цветмет: нового нет». Блок идёт в тот же пост в чате со ссылками.

Заметка 30.12.2026: bash-окружение само открывает kleinanzeigen.de (urllib с User-Agent, 200) — seen.json удобно обновлять скриптом из bash по data-adid. Первый прогон модуля Цветмет (30.12) внёс ~250 старых металл-объявлений с префиксом m: в seen.
