"""Animations for 'The Real Saint Nicholas' (The World Meanwhile, Christmas 2026)."""
import sys; sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *

BARI = (16.87, 41.13); MYRA = (29.98, 36.25); PATARA = (29.32, 36.26)

def lycia():
    m = Map(27.3, 32.7, 35.2, 37.8)
    route_clip('sn_lycia', m, [(PATARA, 'Patara', 'dot', 'l'), (MYRA, 'Myra', 'dot', 'r')], 8,
               'LYCIA · ROMAN ASIA MINOR', 'Born in Patara, bishop of Myra (modern Demre, Turkey)')

def heist():
    m = Map(12, 34, 31, 44)
    route_clip('sn_heist', m, [(BARI, 'Bari', 'dot', 'l'), ((20.0, 37.6), None, None, 'r'), ((26.5, 35.6), None, None, 'r'),
                               (MYRA, 'Myra', 'dot', 'r'), ((24.0, 35.4), None, None, 'r'), ((19.5, 38.4), None, None, 'r'),
                               (BARI, None, None, 'l')], 12, '1087 · THE RELIC RAID', 'Three ships from Bari to Myra and back')

def journey():
    m = Map(-80, 38, 12, 70)
    route_clip('sn_journey', m, [(MYRA, 'Myra', 'dot', 'r'), (BARI, 'Bari', 'dot', 'r'), ((4.9, 52.37), 'Amsterdam', 'dot', 'l'),
                                 ((-74.0, 40.7), 'New York', 'dot', 'r')], 12,
               'FROM MYRA TO NEW YORK', 'Saint Nicholas · Sinterklaas · Santa Claus')

def globes():
    globe_clip('sn_globe_intro', (-30, 25), BARI, 10, 'Bari', 'THE WORLD MEANWHILE', 'Spring 1087 · let’s spin the globe', home=(*BARI, 'Bari'))
    globe_clip('sn_globe_normandy', BARI, (1.1, 49.4), 11, 'Normandy', '1087 · NORMANDY', 'William the Conqueror’s last campaign', home=(*BARI, 'Bari'))
    globe_clip('sn_globe_mahdia', (1.1, 49.4), (11.06, 35.5), 11, 'Mahdia', '1087 · NORTH AFRICA', 'Pisa and Genoa raid Mahdia', home=(*BARI, 'Bari'))

def cards():
    cards_clip('sn_daughters', [('THREE DAUGHTERS', 'No dowry, no marriage, no future'), ('ONE BAG OF GOLD', 'thrown through the window at night'),
                                ('AND AGAIN', 'for the second daughter'), ('CAUGHT', '“Tell no one.”')], 16, 'THE OLDEST CHRISTMAS GIFT')
    cards_clip('sn_legends', [('THE STORM', 'sailors pray, the sea goes calm'), ('THREE GENERALS', 'saved from execution'),
                              ('NICAEA, 325?', 'a much later legend')], 15, 'LEGENDS OF NICHOLAS')
    cards_clip('sn_death', [('6 DECEMBER', 'around AD 343'), ('MYRA', 'a tomb that drew pilgrims for 700 years')], 10, 'THE FEAST DAY')
    cards_clip('sn_heistcards', [('SPRING 1087', 'three ships from Bari'), ('A FEW MONKS', 'guarding the tomb'), ('THE TOMB BROKEN', 'the bones carried to the ships'),
                                 ('9 MAY 1087', 'a hero’s welcome in Bari')], 16, 'THE GREAT RELIC HEIST')
    cards_clip('sn_william', [('MANTES, 1087', 'the town burns'), ('9 SEPTEMBER', 'William dies near Rouen'), ('CAEN', 'the coffin is too small'),
                              ('“IT BURST”', 'as told by Orderic Vitalis')], 16, 'MEANWHILE IN NORMANDY')
    cards_clip('sn_mahdia', [('PISA + GENOA', 'a fleet of hundreds of ships'), ('AUGUST 1087', 'Mahdia is stormed'), ('THE RANSOM', 'paid by the Zirid ruler Tamim'),
                             ('6 AUGUST', 'feast of Saint Sixtus')], 16, 'MEANWHILE IN NORTH AFRICA')
    cards_clip('sn_names', [('SAINT NICHOLAS', 'Myra, 4th century'), ('SINTERKLAAS', 'the Netherlands'), ('SANTA CLAUS', 'New York, 1820s')], 12, 'ONE MAN, THREE NAMES')
    cards_clip('sn_poem', [('1809', 'Washington Irving: a flying wagon'), ('1821', '“Old Santeclaus” and one reindeer'),
                           ('23 DEC 1823', '“A Visit from St. Nicholas”'), ('EIGHT TINY REINDEER', 'and a trip down the chimney')], 16, 'NEW YORK INVENTS SANTA')
    cards_clip('sn_bone', [('2017', 'University of Oxford'), ('A PELVIS FRAGMENT', 'kept in Illinois'), ('4TH CENTURY AD', 'the right age to be his')], 12, 'IS IT REALLY HIM?')

if __name__ == '__main__':
    for f in (sys.argv[1:] or ['lycia', 'heist', 'journey', 'globes', 'cards']):
        globals()[f](); print('done', f, flush=True)
