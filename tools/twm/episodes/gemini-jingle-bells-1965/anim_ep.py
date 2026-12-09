import sys; sys.path.insert(0, '/home/claude/backyard/tools/twm')
from anim import *
CAPE=(-80.6,28.5,'Cape Kennedy')
def clips():
    globe_clip('gem_globe_intro', (-80.6,28.5), (-80.6,28.5), 5, 'Cape Kennedy', 'DECEMBER 1965', 'Cape Kennedy, Florida', home=CAPE)
    globe_clip('gem_globe_baikonur', (-80.6,28.5), (63.3,45.9), 7, 'Baikonur', 'MEANWHILE IN THE USSR', 'November 16, 1965 · Venera 3 leaves for Venus', home=CAPE)
    globe_clip('gem_globe_tv', (63.3,45.9), (-74.0,40.7), 7, 'New York', 'MEANWHILE ON AMERICAN TV', 'December 9, 1965 · A Charlie Brown Christmas', home=CAPE)
    cards_clip('gem_cards_plan', [('OCT 25','the target rocket explodes — mission cancelled'),('DEC 4','Gemini 7 launches for 14 days'),('DEC 15','Gemini 6A must catch it')], 9, 'A NEW PLAN')
    cards_clip('gem_cards_abort', [('DEC 12','engines ignite — and stop'),('1.2 SEC','the shortest flight that never was'),('3 DAYS','to fix the rocket and try again')], 9, 'CAPE KENNEDY')
    cards_clip('gem_cards_meet', [('4','people in orbit at once — a first'),('1 FOOT','closest distance between the ships'),('5+ HRS','flying side by side')], 9, 'DECEMBER 15, 1965')
    cards_clip('gem_cards_instr', [('HOHNER','"Little Lady" harmonica, 8 notes'),('4 cm','long — it fits in a palm'),('BELLS','a small string of sleigh bells')], 9, 'SMUGGLED ABOARD')
    cards_clip('gem_cards_venera', [('NOV 16','Venera 3 launches from Baikonur'),('105 DAYS','across the solar system'),('MAR 1, 1966','first object from Earth to hit another planet')], 9, 'MEANWHILE · VENERA 3')
    cards_clip('gem_cards_cb', [('DEC 9','A Charlie Brown Christmas airs on CBS'),('15 MILLION','households tune in'),('NO LAUGH TRACK','and a jazz piano score')], 9, 'MEANWHILE · ON TV')
if __name__=='__main__': clips()
