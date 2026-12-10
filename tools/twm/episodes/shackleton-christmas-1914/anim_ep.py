import sys; sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *
SG=(-36.5,-54.3,'South Georgia')
def clips():
    globe_clip('sh_globe_intro', (-36.5,-54.3), (-36.5,-54.3), 5, 'South Georgia', 'DECEMBER 1914', 'Grytviken, South Georgia', home=SG)
    globe_clip('sh_globe_truce', (-36.5,-54.3), (2.9,50.8), 7, 'Flanders', 'MEANWHILE IN EUROPE', 'Christmas 1914 · the Western Front', home=SG)
    globe_clip('sh_globe_falk', (2.9,50.8), (-57.9,-51.7), 7, 'Falkland Islands', 'MEANWHILE IN THE SOUTH ATLANTIC', 'December 8, 1914 · Battle of the Falklands', home=SG)
    cards_clip('sh_cards_plan', [('1,800 MILES','across Antarctica, coast to coast'),('28 MEN','on the Endurance'),('~70 DOGS','to pull the sledges')], 9, 'THE PLAN · 1914')
    cards_clip('sh_cards_menu', [('TURTLE SOUP','whitebait · jugged hare'),('PUDDING','mince pies · dates · figs'),('RUM & STOUT','then a sing-song')], 9, 'CHRISTMAS DINNER · DEC 25, 1914')
    cards_clip('sh_cards_truce', [('DEC 24–25','carols across no man\'s land'),('HANDSHAKES','gifts, tobacco, buttons'),('UNOFFICIAL','and never repeated on that scale')], 9, 'MEANWHILE · THE CHRISTMAS TRUCE')
    cards_clip('sh_cards_falk', [('DEC 8','British battlecruisers arrive first'),('4 SHIPS','of von Spee\'s squadron sunk'),('~900 MILES','from South Georgia, where Endurance had just been')], 9, 'MEANWHILE · THE FALKLANDS')
    cards_clip('sh_cards_caird', [('22½ FT','the lifeboat James Caird'),('6 MEN','in an open boat'),('~800 MILES','to South Georgia')], 9, 'APRIL 24, 1916')
    cards_clip('sh_cards_end', [('AUG 30, 1916','the Yelcho reaches Elephant Island'),('22 OF 22','men alive on the beach'),('2022','wreck found, 3,008 m deep')], 9, 'ALL SAFE, ALL WELL')
if __name__=='__main__': clips()
