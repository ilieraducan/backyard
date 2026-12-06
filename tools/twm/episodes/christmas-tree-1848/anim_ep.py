import sys; sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *
WIN=(-0.60,51.48,'Windsor')
def clips():
    m=Map(-80,20,30,60)
    route_clip('tree_route', m, [((10.96,50.26),'Coburg 1819','dot','r'),((-0.60,51.48),'Windsor 1840','dot','l'),((-0.12,51.51),'London 1848','dot','r'),((-75.16,39.95),'Philadelphia 1850','dot','r')], 9, 'HOW THE TREE TRAVELLED', 'Coburg · Windsor · London · Philadelphia')
    globe_clip('tree_globe_intro', (-0.6,51.5), (-0.6,51.5), 5, 'Windsor', 'DECEMBER 1848', 'Windsor Castle, England', home=WIN)
    globe_clip('tree_globe_cal', (-0.6,51.5), (-120.89,38.80), 7, 'California', 'MEANWHILE IN AMERICA', 'December 5, 1848 · Washington confirms the gold', home=WIN)
    globe_clip('tree_globe_paris', (-120.89,38.80), (2.35,48.86), 7, 'Paris', 'MEANWHILE IN FRANCE', 'December 10, 1848 · a Bonaparte elected', home=WIN)
    cards_clip('tree_cards_godey', [('150,000','subscribers to Godey\'s by 1860'),('NO CROWN','no tiara, no royal moustache'),('1870s','the tree is in American homes')], 9, 'PHILADELPHIA · 1850')
    cards_clip('tree_cards_1800', [('1800','Queen Charlotte\'s yew tree at Windsor'),('1832','young Victoria: two trees, lights, sugar ornaments'),('1840','Albert marries Victoria')], 9, 'BEFORE THE PICTURE')
if __name__=='__main__': clips()
