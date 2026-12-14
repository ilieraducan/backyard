import sys; sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *
ROME = (12.45, 41.90, 'Rome')
P = 'cha_'

def clips():
    m = Map(-6, 24, 38, 56)
    route_clip(P + 'route_wars', m, [((6.08, 50.78), 'Aachen', 'dot', 'r'), ((8.75, 51.72), 'Saxony · 772–804', 'battle', 'r'),
               ((9.16, 45.19), 'Pavia · Lombards 774', 'battle', 'r'), ((-1.32, 43.01), 'Roncevaux · 778', 'battle', 'r'),
               ((6.08, 50.78), '', None, 'r'), ((19.0, 47.0), 'Avars · 790s', 'battle', 'l')], 11,
               'THIRTY YEARS OF WAR', 'Charlemagne\'s campaigns, 772–804', color=RED, dashed=True)
    m2 = Map(2, 20, 40, 54)
    route_clip(P + 'route_leo', m2, [((12.45, 41.90), 'Rome · Apr 25, 799', 'battle', 'l'), ((12.74, 42.73), 'Spoleto', 'dot', 'r'),
               ((11.0, 46.6), 'the Alps', None, 'r'), ((8.75, 51.72), 'Paderborn · summer 799', 'dot', 'r')], 9,
               'A POPE ON THE RUN', 'Leo III flees north to Charlemagne, 799', dashed=True)
    route_clip(P + 'route_rome', m2, [((6.08, 50.78), 'Aachen', 'dot', 'l'), ((8.27, 50.0), 'Mainz · Aug 800', 'dot', 'r'),
               ((12.20, 44.42), 'Ravenna', 'dot', 'r'), ((12.64, 42.06), 'Mentana · Nov 23', 'dot', 'r'), ((12.45, 41.90), 'Rome · Nov 24, 800', 'dot', 'l')], 9,
               'THE ROAD TO ROME', 'Charlemagne travels to Rome, autumn 800')
    m3 = Map(-2, 48, 26, 54)
    route_clip(P + 'route_elephant', m3, [((44.36, 33.31), 'Baghdad', 'dot', 'l'), ((35.23, 31.78), 'Jerusalem', 'dot', 'r'),
               ((29.92, 31.20), 'Alexandria', 'dot', 'r'), ((10.10, 35.68), 'Kairouan · Ifriqiya', 'dot', 'l'),
               ((9.83, 44.05), 'Porto Venere · Oct 801', 'dot', 'r'), ((8.42, 45.32), 'Vercelli', 'dot', 'l'),
               ((6.08, 50.78), 'Aachen · Jul 20, 802', 'dot', 'r')], 11,
               'THE ELEPHANT\'S JOURNEY', 'Abul-Abbas, Harun al-Rashid\'s gift to Charlemagne', dashed=True)
    m4 = Map(132, 142, 32.5, 37.5)
    route_clip(P + 'route_fuji', m4, [((135.77, 35.01), 'Heian-kyo (Kyoto) · 794', 'dot', 'l'), ((138.73, 35.36), 'Mount Fuji · spring 800', 'battle', 'r'),
               ((139.03, 35.33), 'Ashigara road buried', 'dot', 'r'), ((139.02, 35.20), 'Hakone route · 802', 'dot', 'r')], 9,
               'MOUNT FUJI ERUPTS', 'The Enryaku eruption, 800–802', color=RED)
    globe_clip(P + 'globe_intro', (-20, 30), ROME[:2], 6, 'Rome', 'CHRISTMAS 800', 'Old St Peter\'s, Rome', home=ROME)
    globe_clip(P + 'globe_baghdad', ROME[:2], (44.36, 33.31), 7, 'Baghdad', 'MEANWHILE IN BAGHDAD', '800 · the city of Harun al-Rashid', home=(12.45, 41.90, ''))
    globe_clip(P + 'globe_japan', (44.36, 33.31), (138.73, 35.36), 7, 'Mount Fuji', 'MEANWHILE IN JAPAN', 'spring 800 · the sacred mountain erupts', home=(12.45, 41.90, ''))
    cards_clip(P + 'cards_799', [('APR 25, 799', 'Pope Leo III attacked in a Roman street'), ('SUMMER 799', 'Leo meets Charlemagne at Paderborn'), ('NOV 23, 800', 'the Pope rides out 12 miles to greet him')], 9, 'THE ROAD TO THE CROWN')
    cards_clip(P + 'cards_dec', [('DEC 1, 800', 'an assembly opens in St Peter\'s'), ('DEC 23, 800', 'Leo swears his innocence on the Gospels'), ('SAME DAY', 'the keys of the Holy Sepulchre arrive')], 9, 'ROME, DECEMBER 800')
    cards_clip(P + 'cards_xmas', [('DEC 25, 800', 'Leo III crowns Charles in St Peter\'s'), ('"LIFE AND VICTORY"', 'to the great and peaceful emperor'), ('476 → 800', 'the West has an emperor again')], 9, 'CHRISTMAS DAY · Royal Frankish Annals')
    cards_clip(P + 'cards_einhard', [('"I WOULD NOT', 'have entered the church that day…"'), ('IF I HAD KNOWN', 'the Pope\'s plan — so Einhard says'), ('813', 'Charles crowns his son Louis himself')], 9, 'DID HE KNOW? · Einhard, Life of Charles, ch. 28')
    cards_clip(P + 'cards_baghdad', [('JULY 800', 'Ibrahim ibn al-Aghlab made emir of Ifriqiya'), ('40,000 DINARS', 'a year, paid to the caliph'), ('JUL 20, 802', 'an elephant walks into Aachen')], 9, 'MEANWHILE · BAGHDAD')
    cards_clip(P + 'cards_fuji', [('794', 'a new capital: Heian-kyo, today\'s Kyoto'), ('SPRING 800', 'Mount Fuji erupts for more than a month'), ('802', 'a new road over the Hakone pass')], 9, 'MEANWHILE · JAPAN')
    cards_clip(P + 'cards_two', [('797', 'Irene rules Byzantium alone'), ('800', 'a second emperor in Rome'), ('812', 'Constantinople recognizes Charles')], 9, 'TWO EMPERORS')
    cards_clip(P + 'cards_end', [('813', 'Louis crowned co-emperor at Aachen'), ('JAN 28, 814', 'Charlemagne dies at Aachen'), ('843', 'the empire is split in three')], 9, 'THE LAST YEARS')
    cards_clip(P + 'cards_legacy', [('843', 'Treaty of Verdun'), ('1804', 'Napoleon crowns himself in Paris'), ('1806', 'the Holy Roman Empire ends')], 9, 'A THOUSAND-YEAR CROWN')

if __name__ == '__main__':
    import sys as _s
    if len(_s.argv) > 1: [globals()[x]() for x in _s.argv[1:]]
    else: clips()
