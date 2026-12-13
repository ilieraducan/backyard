import sys; sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *
GRECCIO = (12.77, 42.45, 'Greccio')
P = 'gre_'

def fix():
    pass

def clips():
    m = Map(8, 18, 38.5, 46.5)
    route_clip(P + 'route_rule', m, [((12.61, 43.07), 'Assisi', 'dot', 'r'), ((12.50, 41.90), 'Rome · Nov 29, 1223', 'dot', 'l'),
               ((12.86, 42.40), 'Rieti valley', 'dot', 'r'), ((12.77, 42.45), 'Greccio', 'dot', 'l')], 9,
               'AUTUMN 1223', 'The Rule approved in Rome, then back to the mountains')
    m2 = Map(4, 40, 24, 48)
    route_clip(P + 'route_egypt', m2, [((12.61, 43.07), 'Assisi', 'dot', 'l'), ((13.52, 43.62), 'Ancona', 'dot', 'r'),
               ((35.08, 32.93), 'Acre', 'dot', 'r'), ((31.81, 31.42), 'Damietta · 1219', 'battle', 'l')], 9,
               'A JOURNEY TO THE EAST', 'Francis sails with the crusaders to Egypt, 1219', dashed=True)
    m3 = Map(28, 72, 30, 53)
    route_clip(P + 'route_mongols', m3, [((66.96, 39.65), 'Samarkand', 'dot', 'l'), ((51.4, 35.7), 'Persia', 'dot', 'l'),
               ((44.8, 41.7), 'Georgia', 'dot', 'l'), ((47.5, 43.0), 'Caucasus', 'dot', 'r'), ((37.5, 47.25), 'Kalka River · May 31, 1223', 'battle', 'r')], 10,
               'THE GREAT RAID', 'Jebe and Subutai ride west, 1220–1223', color=RED)
    m4 = Map(112, 138, 24, 40)
    route_clip(P + 'route_dogen', m4, [((130.40, 33.59), 'Hakata', 'dot', 'r'), ((121.55, 29.87), 'Ningbo', 'dot', 'l'),
               ((121.78, 29.80), 'Mount Tiantong', 'dot', 'r')], 8, 'ACROSS THE EAST CHINA SEA', 'Dogen and Myozen sail to Song China, 1223')
    globe_clip(P + 'globe_intro', (-20, 30), GRECCIO[:2], 6, 'Greccio', 'CHRISTMAS 1223', 'Greccio, central Italy', home=GRECCIO)
    globe_clip(P + 'globe_kalka', GRECCIO[:2], (37.5, 47.25), 7, 'Kalka River', 'MEANWHILE ON THE STEPPE', 'May 1223 · the Mongols meet the Rus\'', home=(12.77, 42.45, ''))
    globe_clip(P + 'globe_china', (37.5, 47.25), (121.55, 29.87), 7, 'Ningbo', 'MEANWHILE IN CHINA', '1223 · a Japanese monk and an old cook', home=(12.77, 42.45, ''))
    cards_clip(P + 'cards_1223', [('NOV 29, 1223', 'Pope Honorius III approves the Rule'), ('15 DAYS', 'before Christmas, Francis sends for John'), ('DEC 24, 1223', 'a manger in the hermitage of Greccio')], 9, 'THE YEAR 1223')
    cards_clip(P + 'cards_scene', [('A MANGER', 'filled with hay'), ('AN OX', 'and a donkey'), ('NO STATUES', 'Celano mentions no figures at all')], 9, 'A NEW BETHLEHEM')
    cards_clip(P + 'cards_voice', [('BETH-LE-HEM', '"like the bleating of a lamb"'), ('THE BABE', 'of Bethlehem'), ('A VISION', 'a child in the manger, woken from sleep')], 9, 'THE SERMON · Thomas of Celano, c. 1229')
    cards_clip(P + 'cards_kalka', [('MAY 31, 1223', 'the Battle of the Kalka River'), ('1 IN 10', 'came home, says a Russian chronicle'), ('1237', 'the Mongols return — and stay')], 9, 'MEANWHILE · THE STEPPE')
    cards_clip(P + 'cards_dogen', [('5TH MONTH, 1223', 'Dogen\'s ship in the harbor of Ningbo'), ('ABOUT 60', 'a monastery cook comes to buy mushrooms'), ('1237', 'Dogen writes "Instructions for the Cook"')], 9, 'MEANWHILE · CHINA')
    cards_clip(P + 'cards_hay', [('THE HAY', 'kept after Christmas night'), ('AN ALTAR', 'built over the manger'), ('A CHURCH', 'dedicated on the spot')], 9, 'AFTER THE NIGHT')
    cards_clip(P + 'cards_end', [('1224', 'the stigmata on La Verna'), ('OCT 3, 1226', 'Francis dies, about 45'), ('1228', 'declared a saint')], 9, 'THE LAST YEARS')
    cards_clip(P + 'cards_spread', [('c. 1295', 'Greccio painted on the walls of Assisi'), ('1700s', 'the great painted cribs of Naples'), ('2019', 'a pope signs a letter at Greccio')], 9, 'FROM GRECCIO TO EVERY HOME')
    cards_clip(P + 'cards_walls', [('EVEN THE WALLS', 'should eat meat on Christmas'), ('GRAIN ON THE ROADS', 'for the birds, especially the larks'), ('EXTRA HAY', 'for the oxen and the donkeys')], 9, 'FRANCIS AND CHRISTMAS')

if __name__ == '__main__':
    import sys as _s
    if len(_s.argv) > 1: [globals()[x]() for x in _s.argv[1:]]
    else: clips()
