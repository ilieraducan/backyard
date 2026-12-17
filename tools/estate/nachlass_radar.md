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
