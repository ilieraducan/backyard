#!/usr/bin/env python3
"""Spec for The Declassified Desk Type A: Project AZORIAN (Hughes Glomar Explorer, Soviet submarine 722 / K-129).
Facts only from documents opened for this build (all on archive.org, CIA Reading Room mirror):
- "Project AZORIAN: The Story of the Hughes Glomar Explorer", Studies in Intelligence, Fall 1978 (C05301269, released 2010)
- "Engineering for AZORIAN", Studies in Intelligence (C05607353, released 2014)
- "Security: Hidden Shield for Project AZORIAN", Studies in Intelligence (C05301273, released 2014)
- White House transcript, Rose Garden Q&A, April 13, 1976 (CIA-RDP79M00467A003100070027-2)
- Declaration of a CIA official, 2017, footnote on the origin of the "Glomar" response (C06672504)
- CIA FOIA final response letter, 2009 (C05444742) — only the "neither confirm nor deny" paragraph is shown
Film: "Deep Sea Drilling Project" (Glomar Challenger, public domain mark) and USIA "That Very Special Ship" (1974).
"""
import json
from PIL import Image
D = '/home/claude/dd/az'
SRC = D + '/src'
C = D + '/img/crops'
_sz = {}

BANDS = {'top': (0.08, 0.38), 'mid': (0.33, 0.63), 'low': (0.58, 0.90), 'up': (0.08, 0.50), 'down': (0.46, 0.92)}

def _page(p, part):
    if part is None:
        return {'img': p}
    if p not in _sz:
        _sz[p] = Image.open(p).size
    w, h = _sz[p]
    a, b = BANDS[part]
    return {'img': p, 'box': [int(w * 0.06), int(h * a), int(w * 0.94), int(h * b)]}

def pg(n, part=None):   # main history, 1978
    return _page(f'{SRC}/hi/p-{n:02d}.png', part)

def en(n, part=None):   # Engineering for AZORIAN
    return _page(f'{SRC}/eng/e-{n:02d}.png', part)

def se(n, part=None):   # Security: Hidden Shield
    return _page(f'{SRC}/sec/s-{n:02d}.png', part)

def cr(i):
    return {'img': f'{C}/c{i:02d}.png'}

def im(path, box=None):
    s = {'img': path}
    if box: s['box'] = box
    return s

def ds(t):   # Deep Sea Drilling Project film (Glomar Challenger), graded
    return {'clip': D + '/film/dsdp_g.mp4', 'ss': t}

def sp(t):   # USIA "That Very Special Ship" (1974)
    return {'clip': D + '/film/special_g.mp4', 'ss': t}

SCHEM = im(C + '/schem.png')
FORD = im(SRC + '/misc/rg-1.png', [60, 560, 1250, 870])
FORD_P = im(SRC + '/misc/rg-1.png')
GLOMAR = im(SRC + '/misc/gl-1.png', [170, 770, 1160, 1010])
SHINER = im(SRC + '/misc/sh-03.png', [120, 1310, 1210, 1530])

S = []
def seg(text, shots, chapter=None, quote=None):
    s = {'text': ' '.join(text.split()), 'shots': shots}
    if chapter: s['chapter'] = chapter
    if quote: s['quote'] = quote
    S.append(s)

# 0 HOOK
seg("""July eighteenth, nineteen seventy four. The middle of the Pacific Ocean, more than fifteen hundred miles from Hawaii.
A Soviet naval ship, the missile range instrumentation ship Chazhma, comes out of the fog and closes in on an American vessel.
Its helicopter makes pass after pass, taking photographs from every angle. Then the Soviet ship sends a message.
We are on our way home and heard your fog horn. What are you doing here? The Americans answer: we are conducting
deep ocean mining tests. The Soviets sign off with: I wish you all the best. Three miles below them lies a Soviet
submarine. And the American ship has come to steal it. This is the entire declassified story of Project Azorian.""",
    [ds(1556), pg(39, 'down'), pg(40, 'top'), cr(29), ds(1600)])

# 1 THE FILES
seg("""Almost everything you will hear in this film comes from three articles written inside the C I A, for its own
classified journal, Studies in Intelligence. The first, the story of the Hughes Glomar Explorer, was written in nineteen
seventy eight and stamped secret. The Agency approved it for release in two thousand and ten, with whole paragraphs
still blacked out. Two more articles, on the engineering and on the security of the project, were released in two
thousand and fourteen. The first page of the history opens with a warning to its own readers. Despite widespread media
publicity in nineteen seventy five, almost all aspects of the project are still classified, and it is important that
they remain so. Where the documents are silent, or redacted, we will say so.""",
    [pg(1), pg(1, 'top'), en(1, 'top'), se(1, 'top'), pg(1, 'mid')], chapter="The Files",
    quote="“Almost all aspects of the Hughes Glomar Explorer project are still classified, and it is important that they remain so.” — CIA, 1978")

# 2 SUBMARINE 722
seg("""The story begins with a submarine. The documents call her by her pennant number, seven twenty two. History knows
her as K one twenty nine. She was a diesel powered Soviet ballistic missile submarine of the class NATO called Golf two.
On about the first of March, nineteen sixty eight, she sailed from Petropavlovsk, on the Kamchatka peninsula, to take a
patrol station northeast of Hawaii, where, in the words of the C I A history, she would be available for nuclear attack
on U S targets in event of war.""",
    [ds(1570), pg(2, 'low'), pg(3, 'top'), ds(1590)], chapter="Submarine 722")
seg("""She never arrived. The submarine suffered an accident, cause unknown, and sank one thousand five hundred and sixty
miles northwest of Hawaii, with all hands, sixteen thousand five hundred feet below the surface. That is more than three
miles of water. With seven twenty two out of contact and overdue, the Soviets undertook a massive two month search,
covering a broad area from Petropavlovsk to the patrol area. The Soviet search was fruitless. The next line of the
document is blacked out. But the following sentence tells us that senior officials in the Department of Defense and
the C I A now realized something. If they could recover important components of that submarine, extremely valuable
information on Soviet strategic capabilities would be obtained.""",
    [pg(3, 'top'), ds(1580), pg(3, 'mid'), pg(1, 'mid')],
    quote="“The submarine suffered an accident—cause unknown—and sank 1,560 miles northwest of Hawaii.”")

# 3 PACKARD'S LETTER
seg("""Talks between C I A and Pentagon engineers went on through the end of nineteen sixty eight. On the first of April,
nineteen sixty nine, the Deputy Secretary of Defense, David Packard, wrote to the Director of Central Intelligence,
Richard Helms. He asked for a study of what could be done in the next few years to recover significant components of
the sunken submarine, and he asked the C I A to take the lead. Helms gave the job to Carl Duckett, the Agency's Deputy
Director for Science and Technology. By July, a task force was at work. On the eighth of August, nineteen sixty nine,
a high level Executive Committee, Packard as chairman, Helms, and the President's Science Adviser Lee DuBridge, approved
the new organization. Henry Kissinger informed President Nixon. On the nineteenth of August the formal agreement was
signed.""",
    [pg(3, 'mid'), pg(4, 'top'), pg(4, 'mid'), pg(5, 'top')], chapter="Packard's Letter",
    quote="Packard asked “for a study of what could be done in the next few years to recover significant components.” — 1 April 1969")

# 4 JENNIFER
seg("""When the story finally broke in the newspapers, the project had a name: Jennifer. That name was wrong. The C I A
history says so in its first pages: the Glomar project was code named Azorian, not Jennifer as stated in the press.
Jennifer was the name of the security system, the compartment that protected every scrap of paper about the program.
And because the word Jennifer was stamped on the cover of every Azorian document, people on the fringes of the program
came to think it was the project itself. From the beginning, the history says, extraordinary security was imposed, and
clearances were severely limited to those with an absolute need to know. The project had to be leak proof, so that the
mission could be conducted without diplomatic or physical interference from the Soviets.""",
    [pg(2, 'low'), pg(5, 'top'), se(1, 'down'), pg(5, 'mid')], chapter="Code Name JENNIFER",
    quote="“...code-named AZORIAN, not ‘JENNIFER’ as stated in the press.”")
seg("""To run it, the Agency created the Special Projects Staff, inside its Directorate of Science and Technology. Its chief
was John Parangosky, a man who had already held key jobs in two of the C I A's most famous secret programs: the U two
spy plane, and the A twelve Oxcart. The engineering group that would manage the whole system was astonishingly small. Its
chief, whose name is still redacted, his deputy, and only seven more engineers. Needless to say, the engineering article
adds, each of them was a rambling wreck and a helluva engineer.""",
    [pg(5, 'down'), en(5, 'down'), cr(9)])

# 5 THE THINK TANK
seg("""Parangosky's engineers were shut in a big room every day that they called the think tank. Their problem had no
precedent. As the history puts it, no country in the world had ever succeeded in raising an object of this size and
weight from such a depth. They studied three families of ideas. The first was brute force: giant floating winches with
wire ropes strong enough to lift the whole wreck. The second was trading ballast for buoyancy: carry buoyant material to
the bottom, drop the ballast, and let the wreck float up. The third was generating buoyancy at depth, by making gas three
miles down. They looked at electrolysis of sea water, at liquid hydrogen and nitrogen, at hydrazine, and at chemical
reactions with sodium, lithium and lithium hydride.""",
    [pg(5, 'down'), pg(6, 'top'), pg(6, 'mid'), ds(1610)], chapter="The Think Tank",
    quote="“No country in the world had ever succeeded in raising an object of this size and weight from such a depth.”")
seg("""The first concept to be costed used pentane, a light liquid, in tanks for buoyancy, with special salvage barges, one
barge lifting the wreck inside a larger one, and the submarine to be studied later in a safe harbor. Then came the tank
tests. They showed that the two barges interacted in ways that were impossible to control, and that pentane lift was simply
too dangerous. The buoyancy idea was abandoned. And one more idea was thrown out early: lifting the wreck on a string of
drill pipe. The engineers believed the pipe could not even hold its own weight, let alone a submarine. They would soon
change their minds.""",
    [en(41, 'mid'), en(41, 'low'), pg(6, 'top'), ds(135)])

# 6 TEN PERCENT
seg("""By late July, nineteen seventy, the favorite was a heavy lift system after all: a huge surface ship, lowering a
string of pipe three miles long, with a giant claw on the end. On the thirtieth of October, nineteen seventy, the plan
went to the Executive Committee. It would lift an estimated one thousand seven hundred and fifty ton target from sixteen
thousand five hundred feet, using a ship five hundred and sixty five feet long. At the same time, a cover story was
taking shape to explain everything the ship would do at sea: deep ocean mining.""",
    [pg(11, 'top'), ds(900), pg(11, 'mid'), cr(29)], chapter="Ten Percent")
seg("""How likely was it to work? The program manager, whose name is still blacked out, gave his estimate to the committee.
The probability of success, at that time, was about ten percent. The history itself calls it a not very assuring number.
That number would climb as design and testing went on, and just before the mission he would put it at about ninety
percent. The President's Science Adviser, Edward David, asked what assurance there was that the material they wanted
would even be in exploitable condition. Packard's answer was to go ahead. Helms said he was more confident about this
project than about some others, because of the thorough work already done.""",
    [pg(11, 'low'), pg(12, 'top'), pg(12, 'mid'), ds(914)],
    quote="“...estimated the probability of success at about 10 percent, a not very assuring number.”")

# 7 THREE QUESTIONS
seg("""The engineering article lists three questions that had to be answered. The first was whether a big ship could hold
its position over one exact spot on the ocean floor. The answer came from a sister ship of the same company, Global
Marine's drilling ship Glomar Challenger, working for the National Science Foundation. Early in nineteen seventy she
drilled a hole in the deep ocean floor, pulled out the drill bit, and then found the same hole again and re entered it.
To do that, she had to stay inside a circle with a radius of about fifteen feet. The pictures you are seeing now are of
the Challenger, from a government film about her work.""",
    [ds(30), ds(146), en(3, 'mid'), ds(272), sp(106)], chapter="Three Questions",
    quote="The Glomar Challenger had to stay “within a circle whose radius was of the order of 15 feet.”")
seg("""The other two questions were about the pipe. Could pipe that strong be made in large numbers? And what would happen
to the ship if the pipe broke while carrying the full load? A controlled load of seventeen million pounds would suddenly
become an uncontrolled one. When a Pentagon nuclear physicist was first told how much energy would be released, he
said: that's the energy equivalent of setting off a nuclear explosive of eight kilotons. Needless to say, the article adds,
such an analogy did not lessen the concerns of management.""",
    [en(3, 'low'), ds(864), en(3, 'mid'), ds(886)],
    quote="“That’s the energy equivalent of setting off a nuclear explosive of 8 kilotons.”")
seg("""In the fall of nineteen seventy, the managers made a decision that proved vital. They would not wait for
answers. Design and construction would go on at the same time. In October nineteen seventy the engineers faced eleven
major unknowns. Solving them one by one would have taken some sixty months. And there was the weather. The operation
could only be done in a short summer window. A delay of two months in design meant a slip of twelve months at sea. To
wait until every risk was resolved, the engineers wrote, would mean not only more dollars, but perhaps no mission at
all.""",
    [en(3, 'low'), en(5, 'top'), SCHEM, ds(956)],
    quote="“To wait until all technical risks were resolved would mean not only more dollars, but perhaps no mission at all.”")

# 8 HOWARD HUGHES' MINING SHIP
seg("""Now the C I A needed a story big enough to hide a ship six hundred feet long. It chose one of the most famous and most
mysterious men in America: the billionaire Howard Hughes. The cover was a commercial venture. Hughes, the public was told,
was going to mine the deep ocean floor for manganese nodules, potato sized lumps of metal lying on the bottom. In April
nineteen seventy one, the chairman of Global Marine announced that his company would build a six hundred foot mining ship
for the Hughes Tool Company. Even the choice of contractors had to make sense as cover. It would be almost inconceivable,
the engineers wrote, that a Hughes mining venture would not buy its drill pipe from Hughes Tool.""",
    [pg(19, 'down'), ds(1600), en(30, 'low'), cr(12)], chapter="Howard Hughes' Mining Ship",
    quote="“Hughes Tool Company was the right combination of technical expertise and cover logic.”")
seg("""The cover was so good that the press sometimes helped it without knowing. When the giant barge that would hide the
claw first appeared in San Francisco Bay, a local newspaper ran the headline: The Claw is in the Bay. The Claw was a local
nickname for Howard Hughes. What a surprise it must have been to the writers, the C I A article says, when they found out
how close their headline actually was.""",
    [en(24, 'top'), cr(13), cr(15)],
    quote="“The Claw is in the Bay” — local newspaper headline, quoted in “Engineering for AZORIAN”")

# 9 THE CRUCIAL MEETING
seg("""Then the money started to run. On the fourth of August, nineteen seventy one, Packard opened the Executive Committee
meeting by saying he considered it necessary to terminate Azorian, because of the risks, the escalating costs and the
budget situation. In less than a year the estimate had jumped by more than fifty percent. The exact figures are still
redacted. After a long discussion, Packard let the project go on for a few months, ordered a full cost review, and said
that the keel of the ship must not be laid without further approval. It was the first of many times, the history says,
that Azorian nearly foundered. Each time, the intelligence potential carried the day.""",
    [pg(13, 'top'), pg(13, 'mid'), pg(14, 'top'), en(42, 'mid')], chapter="The Crucial Meeting",
    quote="“Packard opened by stating he considered it necessary to terminate AZORIAN...” — 4 August 1971")
seg("""Part of the cost growth came from the wreck itself. After a year long computer study of photographs of the target,
the analysts concluded that the submarine was lying more nearly on its side than they had thought, which made it wider.
The well in the middle of the ship had to grow from sixty nine to seventy four feet, and the ship's beam from one hundred
and six to one hundred and sixteen feet. That one change meant the ship would never fit through the Panama Canal. On the
first of October, nineteen seventy one, the committee decided to proceed. The keel was laid on the sixteenth of November.""",
    [en(42, 'low'), en(8, 'low'), cr(0), cr(1)])

# 10 ADMIRALS AGAINST
seg("""In nineteen seventy two, the fight moved higher. The Chief of Naval Operations, Admiral Elmo Zumwalt, the Pentagon's
intelligence chief, and the director of the Defense Intelligence Agency all wrote memos. To varying degrees, all three
judged that the intelligence value of the mission was less than estimated, pointed to the rising costs and political
risks, and generally felt the program should be terminated. On the twenty eighth of August, the Chairman of the Joint
Chiefs, Admiral Thomas Moorer, wrote that he could not support the mission. The submarine had been on the bottom since
nineteen sixty eight, the costs kept rising, and the Soviets might react strongly if they suspected what was going on.""",
    [pg(16, 'low'), pg(17, 'top'), pg(17, 'mid'), ds(1590)], chapter="Admirals Against",
    quote="Adm. Moorer “could not support the proposed AZORIAN mission.” — 28 August 1972")
seg("""Helms fought back. On the fourteenth of September he argued that the technical risks were acceptable, and that the
political decision could only be made at mission time. Four days later, the new Deputy Secretary of Defense, Kenneth Rush,
gave his own verdict. With negotiations under way with the Soviet Union, he believed it undesirable to carry out the
mission as planned. He predicted that the Soviets would react strongly with physical force if they learned of it
beforehand. And he put the chance of technical success at twenty to thirty percent. Rush set up a review panel. Its
report called the program a bold engineering undertaking which staggered the imagination, and a high risk venture.""",
    [pg(17, 'mid'), pg(17, 'low'), pg(18, 'top'), pg(18, 'low')],
    quote="Rush “estimated the chances of technical success at 20 to 30 percent.” — 18 September 1972")

# 11 THE PRESIDENT DECIDES
seg("""The decision went all the way to the top. On the eleventh of December, nineteen seventy two, after what the history
calls the most intensive, detailed and broad based examination to date, the final decision was made by the President: to
continue the Azorian project. In a memo that day, Henry Kissinger wrote that the President was impressed by the project's
creative and innovative approach to a complicated task. The engineering article adds that President Nixon wrote a letter
praising the project. All debate on Azorian ended. Almost four years after the first talks, the program had its green
light.""",
    [pg(19, 'top'), pg(19, 'top'), en(43, 'top'), cr(8)], chapter="The President Decides",
    quote="“...the final decision, made by the President, was to continue the AZORIAN project.” — 11 December 1972")

# 12 BUILDING THE EXPLORER
seg("""The ship was built by Sun Shipbuilding and Drydock Company in Chester, Pennsylvania. Its designer was John Graham of
Global Marine, a man the engineering article calls often frustrating to work with, but single minded in building a ship
to do a salvage job heretofore believed impossible. The first look at the shipyard was taken from the window of a train
rumbling past on the way to Philadelphia. On the fourth of November, nineteen seventy two, the Hughes Glomar Explorer was
launched with the usual champagne christening and speeches. A press release told the world about Howard Hughes's new
mining ship.""",
    [cr(2), cr(3), cr(4), cr(7), cr(8)], chapter="Building the Explorer",
    quote="“On 4 November 1972, the Hughes Glomar Explorer was launched with the usual champagne christening ceremony...”")
seg("""Inside, it was like no other ship. In the middle was a well one hundred and ninety nine feet long and seventy four feet
wide, with movable gates in the bottom, the largest ever built. Above it stood a towering derrick, two hundred and thirty
six feet above the waterline, and a heavy lift system rated at eight thousand tons, the most powerful ever built. Huge
gimbals and heave compensators, the largest in the offshore industry, were there to cancel out the roll and the up and
down motion of the sea. One detail adds a touch of irony. Some of the giant cylinders for this secret anti Soviet machine
were delivered by a Communist bloc freighter.""",
    [cr(9), cr(10), en(18, 'top'), cr(11), cr(5)],
    quote="The heavy lift system was “the largest and most powerful (8000 tons) lift system ever built.”")

# 13 CLEMENTINE
seg("""The one piece of equipment that could not survive public scrutiny was the claw itself. Officially it was the capture
vehicle. Its giant arms could serve only one purpose: encircling something huge. The engineers christened it Clementine.
It was too big to be built inside the ship, and it could never be seen. So the C I A built the world's largest
submersible, a covered barge called H M B one, the Hughes Mining Barge. Clementine would be assembled inside it, in secret,
at Redwood City on San Francisco Bay. Then the barge would be towed to Catalina Island and sunk, and the Explorer would
moor over it, and lift the claw up into its well, hidden under the water.""",
    [en(23, 'low'), cr(13), cr(14), cr(16), cr(28)], chapter="Clementine",
    quote="“No unauthorized individual ever saw Clementine.”")
seg("""There was one surprise nobody planned. While the barge was being built in San Diego, President Nixon was photographed
in front of it, giving a speech about government support for American shipbuilding. The C I A had twenty four hours'
notice of the visit. Fortunately, the article says, no undue attention resulted from the photograph and speech, which
were featured in many newspapers.""",
    [en(18, 'low'), cr(15), cr(17)])
seg("""To explain the task, the engineers offered an image. Imagine standing on top of the Empire State Building, holding a
one inch steel rope with a grappling device on the end. Lower it to the street, snag a compact car full of gold, and pull
it back up to the top, without anyone noticing. Clementine had eight grabbers, five on one side and three on the other,
made of maraging steel, a high strength nickel steel. Four legs, twelve feet in diameter, would push the wreck out of the
sticky bottom. Eleven television cameras and twenty two lights were its eyes, and a transponder system could place the
whole machine within one foot, three miles down. When its first heavy frame ran into trouble, a team from Kelly Johnson's
U two Skunk Works designed a new one, the world's largest single welded structure.""",
    [en(24, 'low'), cr(18), cr(19), cr(20), cr(21)],
    quote="“Imagine standing on the top of the Empire State Building with a four by eight-foot grappling device...”")

# 14 HANGING BY A THREAD
seg("""Everything depended on one thing: the pipe. If it failed, the engineers wrote, the mission would end abruptly, and the
release of energy would create havoc on the drill floor. The nearest technology anyone knew was the making of sixteen inch
gun barrels for battleships. So the Army sent over a metallurgist from its Watervliet Arsenal, on such short notice that he
had no idea why, until two C I A officers picked him up at the Pentagon. Three steel companies forged five hundred and
ninety pieces, each thirty feet long, of a vanadium alloy steel. The pipe was made in six diameters, from fifteen and a
half inches down to twelve and a half, to save weight.""",
    [en(30, 'low'), en(31, 'top'), cr(24), ds(760)], chapter="Hanging by a Thread",
    quote="“There was clearly a single-point failure mechanism in the approved recovery scheme—the heavy lift pipe.”")
seg("""Every single piece was then pulled in a machine built just for the job, the largest tensile test machine ever made,
designed by the Battelle Memorial Institute. The largest pieces were loaded to twenty one million four hundred and sixty
thousand pounds. On the thirtieth of January, nineteen seventy two, with much trepidation, the design engineer started the
first full load test. Neither the pipe nor the machine failed. Nor did they ever fail, the article says, even once, in the
testing of all five hundred and eighty four finished pieces. They were screwed together into sixty foot doubles, about
fifteen tons each, and sent to the ship by rail.""",
    [en(32, 'mid'), cr(22), cr(23), cr(24)],
    quote="“Neither failed. Nor did they ever fail, even once, during the tensile testing of the 584 finished and delivered pieces.”")

# 15 AROUND SOUTH AMERICA
seg("""In April nineteen seventy three, the Explorer went to sea for the first time, with two hundred and three people on
board. Her derrick was so tall that, to pass under the Delaware Memorial Bridge, the top twenty eight feet had to be cut off
and laid on deck, and then put back by a floating crane on the other side. Then came the long voyage to the Pacific. The
ship was too wide for the Panama Canal, so she went the long way, around South America, through the Strait of Magellan.
Twelve thousand seven hundred and forty five nautical miles, in fifty days, seven hours and thirty minutes.""",
    [pg(20, 'top'), pg(20, 'low'), cr(11), sp(28), ds(1570)], chapter="Around South America",
    quote="“To get the ship under the 225-foot-high span, the top 28 feet of the derrick had to be removed...”")
seg("""On board was a senior U S government representative as commander, separate from the ship's captain. The government
men used aliases. Most of the crew had no idea what the ship was really for. The galley, with three cooks and two bakers,
produced what the history calls superb food. Two Chilean pilots took the ship through the Strait on the fifth and sixth of
September. Right after she entered the Pacific, she ran into sixty knot winds and twenty five foot seas, and had to heave
to. Throughout, the report says, the ship handled beautifully.""",
    [pg(22, 'low'), pg(23, 'top'), pg(23, 'mid'), ds(1580)])

# 16 A COUP IN VALPARAISO
seg("""The next stop was Valparaiso, in Chile, to pick up seven technicians and supplies. A Global Marine man, Tom Williams,
had flown ahead with twenty eight boxes of parts. On the morning of the eleventh of September, nineteen seventy three, the
Americans at the Hotel O'Higgins were woken by noise outside. Soldiers, tanks and armored cars were all over the city. It
was the military coup against the government of Salvador Allende. The hotel was surrounded and the guests were confined
for two or three days. The C I A's ship anchored in the harbor the next night, in the middle of a revolution.""",
    [pg(23, 'low'), pg(24, 'top'), pg(24, 'mid'), sp(121)], chapter="A Coup in Valparaiso",
    quote="“It was evident the revolution had started, as there were soldiers, tanks, armored cars... all over the city.”")
seg("""Williams's trip report, the history says, reads like a Hollywood script. In spite of a curfew, no communications and
general confusion, he got to the right people in the new government, and on the thirteenth of September all the men and
supplies were allowed aboard and the ship left for Long Beach. The C I A historian felt the need to add a note. The
presence of a covert U S intelligence ship in a Chilean port during the coup, he wrote, was a bizarre coincidence, quite
unrelated to the rumors about C I A agents in Chile. The Explorer arrived at Long Beach on a Sunday evening, the thirtieth
of September, and did not attract undue attention.""",
    [pg(24, 'mid'), pg(24, 'low'), cr(12), ds(1600)],
    quote="“...a bizarre coincidence quite unrelated to the rumors that ‘the CIA had 200 agents in Chile’...”")

# 17 WHITE TO BLACK
seg("""At Long Beach, the ship changed color, at least on the inside. Until then she had been white: nothing on board hinted
at intelligence work. Now she became black. Twenty four mission vans, eight by eight by twenty feet, were loaded under tight
security. Their purposes are listed in the history: cleaning and preserving items recovered from the submarine.
Decontamination rooms for people and materials with nuclear contamination. A facility for restoring the great volume of
manuals and documents expected from the target. A drying room. A darkroom. Waste handling. Packing crates for shipment to
laboratories in the United States. The crew for the mission was fixed at one hundred and seventy eight, limited by the
capacity of the lifeboats.""",
    [pg(25, 'top'), pg(26, 'mid'), pg(26, 'low'), pg(27, 'top')], chapter="White to Black",
    quote="“Paper processing: facility for processing and restoring the great volume of manuals, documents, and other papers expected from the target.”")
seg("""And the neighbors were Soviet. During the months at Pier E, Soviet merchant ships made routine calls at Long Beach,
almost always at Berth ten, about four hundred yards across the channel. There is no evidence, the history says, that the
Soviets learned anything. Meanwhile a maritime union, trying to organize Global Marine's crews, put up picket lines. On
the twelfth of November about one hundred people, including what the documents call strong arm types, massed at the pier.
Tires were slashed and nails were thrown on the road. The C I A had to stay neutral, while hoping the union would not ask
what the ship was really for.""",
    [pg(28, 'mid'), pg(27, 'mid'), se(6, 'mid'), se(7, 'top')],
    quote="“Soviet merchant ships... were docked at Berth 10, located some 400 yards across the channel.”")

# 18 TRIALS AND SQUID
seg("""The sea trials were a struggle. On the twenty third of January, nineteen seventy four, while the well was being flooded
and the giant gates opened, heavy surges damaged the gate machinery, and the trials had to stop. One small seal leak was
never fixed, and the Explorer lived with a small puddle in her starboard well. Then, during the deep pipe tests, some
threaded joints froze solid. A retired Navy engineering officer designed what was probably the world's largest spanner
wrench, able to deliver one million foot pounds. The cause turned out to be an accidental battery: the zinc coating on the
threads and red lead in the lubricant, with sea water in between.""",
    [pg(30, 'mid'), en(36, 'low'), cr(25), cr(26), cr(27)], chapter="Trials and Squid",
    quote="“Thus the Glomar Explorer lived with a small puddle in the starboard wing well.”")
seg("""The strangest problem came at Catalina Island, where the Explorer lifted Clementine out of the sunken barge. When the
well gates were shut and the pumps started, they clogged almost at once, with squid. It was the squid's mating season in
Isthmus Cove. In the middle of the night, the ship moved to deeper water, opened the gates and hung lights over the side to
lure the squid out. There had been, the engineers wrote, no textbook solution. There was also a tax problem. California
taxed commercial vessels in its waters on the first of March. So that day, the secret ship made sure to be in
international waters.""",
    [cr(28), en(37, 'low'), en(38, 'top'), pg(34, 'mid')],
    quote="“...the pumps were constantly clogged with ecstatic squid, and no headway could be made in removing the water.”")
seg("""Time was running out. The recovery could only be done between July and mid September, when the weather in the North
Pacific might hold long enough. If the ship could not leave by late June, the attempt would slip a whole year. In May the
managers decided that tests at about two thousand four hundred feet were enough, and waived a deep test to twelve thousand
feet. The system, they reasoned, was built for one operation only. More testing would add confidence, but also wear. And no
test, short of the mission itself, could ever duplicate the target.""",
    [pg(28, 'top'), pg(35, 'mid'), pg(35, 'low'), ds(844)],
    quote="“No test (short of the mission itself) could ever duplicate the target.”")

# 19 FINAL APPROVAL
seg("""In Washington, the U S Intelligence Board made one more assessment in May nineteen seventy four. Part of its memo is
still redacted. What can be read is this. Acquisition of the nuclear warheads and the S S N five missile system, together
with related documents, would provide a much improved baseline for estimates of the Soviet strategic threat. Recovered
documents would give insights into Soviet command and control. The submarine would provide information which can be
obtained from no other source. On the seventh of June, President Nixon approved the mission, with one condition: no
recovery before he returned from his trip to the Soviet Union, from the twenty seventh of June to the third of July.""",
    [pg(36, 'top'), pg(36, 'mid'), pg(36, 'low'), ds(1590)], chapter="Final Approval",
    quote="“Acquisition of the nuclear warheads and the SS-N-5 missile system, together with related documents, would provide a much-improved baseline...”")
seg("""On the twentieth of June the Explorer held a ceremony at sea, marking the acceptance of the ship by Hughes's Summa
Corporation, duly photographed for cover purposes. The same day she set course for the northwest Pacific. One of the men
on board later wrote: The sky was leaden, yet the crew had spirits that were as bright as polished silver. We would not
arrive until the Fourth of July. Mission impossible? Nonsense! Impossible was not in our vocabulary. On the way, they ran
drills for nuclear contamination, and an emergency drill for the destruction of classified documents and equipment.""",
    [pg(36, 'low'), pg(37, 'low'), ds(1556), pg(37, 'mid')],
    quote="“Mission impossible? Nonsense! ‘Impossible’ was not in our vocabulary.”")

# 20 ON STATION
seg("""On the fourth of July, Independence Day, at one minute past one in the afternoon, the Explorer arrived over the
target. President Nixon had left Moscow the day before. The crew laid a grid of six transponders on the bottom to fix the
ship's position. Then the Pacific pushed back. Typhoon Gilda sent long swells through the area, with some waves as high as
twenty two feet. On the fourteenth of July cracks were found in two of the docking leg structures, a serious problem that
took seventy two hours of welding behind canvas screens. Then came tropical storm Harriet, and the well gates had to be
closed again.""",
    [pg(37, 'top'), ds(1580), pg(38, 'top'), pg(38, 'low')], chapter="On Station",
    quote="“...on 4 July, Independence Day, the HGE arrived at the recovery site at 1301 local time.”")
seg("""In the middle of it all, a British freighter, the Bel Hudson, radioed for medical help: a crewman, they said, had had
a heart attack. The planners had foreseen exactly this. A suspicious captain could fake a medical emergency to get men on
board. After some soul searching, the ship's doctor went over, with a medical technician and the security officer. It was
not a heart attack. The man was in shock from a minor fall. He was treated on the Explorer and sent back. And when the
British ship asked, on the open radio, what the Explorer was doing, the answer was: deep ocean mining tests with a
prototype mining machine. It was hoped, the history says, that the Soviets were listening.""",
    [pg(38, 'mid'), se(8, 'mid'), se(8, 'low'), ds(1570)],
    quote="“It was hoped the Soviets were monitoring this exchange.”")

# 21 WHAT ARE YOU DOING HERE?
seg("""On the seventeenth of July the ship was warned that a Soviet naval vessel was heading her way: the missile range
instrumentation ship Chazhma, four hundred and fifty nine feet long, with a helicopter, based at Petropavlovsk. The
Mission Director ordered piles of canvas covered crates stacked on the Explorer's helicopter deck, so that the Soviet
helicopter could not land. On the eighteenth, the Chazhma closed to one mile. Soviet sailors took pictures with a binocular
camera. Then the helicopter took off and made many approaches, photographing the ship from all angles. The Mission
Director sent crew members to the bow, in case the helicopter tried to hover and lower men onto it.""",
    [pg(38, 'low'), pg(39, 'top'), se(8, 'top'), ds(1600), pg(39, 'mid')], chapter="What Are You Doing Here?",
    quote="“...piles of canvas-covered crates be placed on the HGE’s helicopter deck to preclude the possibility that the Soviet helicopter might land.”")
seg("""On board, the fear was real. The ship was alone in the vast Pacific, miles from any friendly forces. The officer in
charge was told to be ready to order the emergency destruction of sensitive material, if the Soviets tried to board. A team
was named to defend the control room long enough to destroy it. Guns were not issued. Then, at six forty seven in the
evening, the radio exchange. We are on our way home and heard your fog horn. What are you doing here? We are conducting
ocean mining tests. What kind of vessel are you? A deep ocean mining vessel. How much time will you be here? We expect to
finish testing in two to three weeks. I wish you all the best. That night the Chazhma sailed off to Petropavlovsk.""",
    [pg(39, 'low'), pg(39, 'down'), pg(40, 'top'), pg(40, 'top')],
    quote="“We are on our way home and heard your fog horn. What are you doing here?” — Soviet ship Chazhma, 18 July 1974")

# 22 THE TUG
seg("""Four days later another Soviet ship arrived, and this one stayed. The S B ten was a one hundred and fifty five foot
seagoing salvage tug. She passed within two hundred feet and ran up and down both sides of the Explorer. The Americans
counted forty three people on her deck, including one woman, dressed in fatigues, swim trunks and shorts, and about half a
dozen Soviet sailors with cameras. At night, whenever the tug came uncomfortably close, the Explorer lit her up with a
searchlight, and she backed off. In the morning the Soviets were seen measuring the height of the ship's structure with a
sextant and an alidade.""",
    [pg(40, 'mid'), pg(40, 'low'), pg(42, 'mid'), ds(1610)],
    quote="“HGE personnel observed (over time) 43 crew members (including one woman) on the deck of the SB-10.”")
seg("""The security article adds a detail the history leaves out. At first, classified paper on board was hand torn into
tiny pieces and dumped over the side at night, until one night the wind blew it all back onto the deck. And while the tug
was watching, the Global Marine supply man threw some old invoices overboard. They were promptly collected by the
inquisitive Soviet crew. After that, the security officer had a shredder, which turned classified paper into a powder like
material that went over the side at night.""",
    [se(7, 'mid'), se(7, 'low'), se(8, 'top')],
    quote="“...unclassified paper trash (mostly old invoices)... was promptly collected by the inquisitive Soviet crew.”")

# 23 THREE MILES OF PIPE
seg("""Under the eyes of the tug, the pipe went down, double after double. The machinery kept breaking. On the twenty fifth of
July the Mission Director reported frequent shutdowns, mostly in the heavy lift sensors and controls. On the twenty sixth,
sonar touched the ocean floor, with two hundred and thirty doubles, thirteen thousand eight hundred feet of pipe, deployed.
On the twenty eighth, something failed, and there was a display of noise, fire, sparks and smoke, and the derrick shook.
Many of the crew were nervous about the lift system, and unneeded men were kept away from it. The engineering article explains one failure
like this: worn out wires in the devices that kept the two giant heave compensators in step.""",
    [pg(41, 'mid'), pg(41, 'low'), ds(886), en(39, 'down')], chapter="Three Miles of Pipe",
    quote="“...the series of equipment breakdowns... was beginning to wear on the nerves of the recovery team.”")
seg("""The fix, the engineers proudly recorded, was a yardstick. Yardsticks were fixed to the ship next to the moving
cylinders, with a welding rod as the needle. One man with a headset telephone stood at each cylinder, reading out the
positions, so the operators could keep the cylinders in step by hand. Three miles below, the target appeared. On one sweep
of the sonar, an irregular hemispherical hump displaced the flat line on the screen. Then again, and again. It was the
submarine. Within hours the television cameras showed a clear picture of the wreck, and the Mission Director let the crew
file through, in small groups, to see it.""",
    [en(41, 'top'), pg(42, 'top'), pg(42, 'mid'), ds(398)],
    quote="“Then, on one pass, an irregular hemispherical hump displaced the flat line on the screen... We were on target.”")

# 24 LIFT-OFF
seg("""On the first of August, nineteen seventy four, the history records in a single short line, between redactions,
that the target was lifted from the bottom. By ten that night, recovery was under way. Then the lift began: two hundred and
seventy four doubles, sixteen thousand four hundred and forty feet of pipe, had to come back up, one double at a time. At
high pressure, the hydraulic pumps needed constant attention. Some of the fail safe circuits had to be bypassed, and the
crew had to rely on the operators instead. And for cover, a message went out on the open commercial radio: the ship's
nodule collector vehicle might have collided with a hard, silt covered outcrop on the sea floor.""",
    [pg(43, 'top'), pg(43, 'mid'), pg(43, 'low'), ds(900), pg(44, 'top')], chapter="Lift-off",
    quote="“On 1 August, [redacted] lifted from the bottom!”")
seg("""The Soviet tug stayed through it all, sometimes as close as seventy five yards. The Explorer signaled her to keep clear,
because she was maneuvering with difficulty. On the night of the sixth of August the tug came alongside once more, sounded
three long blasts of her whistle, and went around the stern. Her crew were seen waving. Then she headed for Petropavlovsk.
Her surveillance had lasted thirteen days and sixteen hours. The history notes the irony. As the tug left, the submarine
was coming up below the Explorer, and two Soviet Navy ships had, in effect, witnessed the recovery of their own lost
submarine.""",
    [pg(45, 'top'), pg(45, 'low'), pg(46, 'top'), ds(1600)],
    quote="“...two Soviet Navy ships were on the scene and, in effect, witnessed the recovery operation against their lost submarine.”")

# 25 WHAT CAME UP
seg("""What exactly came up is still the most heavily redacted part of the story. But the documents do say some things.
The first page of the history says that on the eighth of August, nineteen seventy four, the submarine was brought to the
surface, and the rest of that sentence is blacked out. The engineering article says that during the recovery, three of
Clementine's grabber arms failed. The nickel in their steel, it explains, made it less ductile than needed. And when the
C I A planned a second mission, the target remaining on the bottom was smaller, less than half the original estimated
weight of one thousand seven hundred and fifty tons.""",
    [pg(1, 'mid'), en(30, 'top'), en(26, 'low'), cr(20)], chapter="What Came Up",
    quote="“After the AZORIAN recovery operation, in which three of the grabber arms failed...”")
seg("""Inside the well, the Explorer's crew faced danger. Radiation monitors read five times background, even from a
distance. An inspection team found evidence of plutonium. The contamination came apparently from one or more nuclear
torpedoes, whose high explosive had detonated without creating a nuclear explosion. The warheads were one point safe, and
the plutonium was in a form that made airborne particles unlikely. One man remembered a strange sight: bobbing up in the
well came a full jerry can of what the crew called torpedo juice. It had traveled three miles to the bottom and back without
spilling a drop. The jumbled hulk, he wrote, was not going to reveal its secrets easily.""",
    [pg(46, 'mid'), pg(47, 'mid'), pg(47, 'low'), cr(20)],
    quote="“...the war heads were ‘one point safe.’”")
seg("""On the ninth of August a commercial message to Summa headquarters reported that Event thirty six A was complete: the
prearranged code for the end of the recovery phase. The ship sailed to Hawaii, and on the sixteenth of August anchored off
Lahaina, on the island of Maui, where the mission crew was relieved by a special team to handle the intelligence material.
The Honolulu Advertiser ran a front page story about the Hughes mining venture. The Mission Director later remembered what
D C I William Colby had told him before he sailed: that the man at the scene usually knows more than headquarters, and that
he should use his own judgment. He took that advice gratefully, and literally.""",
    [pg(46, 'low'), pg(48, 'top'), pg(48, 'mid'), sp(121)],
    quote="“...the HGE advised it had completed ‘Event 36-A,’ a prearranged code for the recovery phase.”")

# 26 THE BREAK-IN
seg("""The secret did not die at sea. It died in Los Angeles. In June nineteen seventy four, burglars broke into the Summa
Corporation's offices on Romaine Street and made off with cash and papers. The C I A feared that among them was a memo from
a senior Hughes official to Howard Hughes himself, describing the proposed attempt to recover a Soviet submarine. To get it
back, the Agency had to call in the F B I, which enlisted the Los Angeles police. The document never came to light. But the
search for it leaked. In February nineteen seventy five the Los Angeles Times combined, in one front page story, a robbery,
Howard Hughes, the C I A, and a sunken Soviet submarine.""",
    [pg(2, 'low'), se(8, 'low'), se(9, 'top'), pg(2, 'mid')], chapter="The Break-in",
    quote="“...four sure-fire attention grabbers: the unsolved Romaine Street robbery, Howard Hughes, the CIA, and the recovery of a sunken Soviet submarine.”")
seg("""The story was wrong in important facts. It even put the submarine in the Atlantic. But it focused every journalist's
attention on the Glomar Explorer. D C I Colby personally appealed to the heads of the nation's news media, and for a while
the line held. Then, in March nineteen seventy five, the columnist Jack Anderson broke the story on national television and
radio. Long Beach became, in the words of the security article, a fortress besieged. Television helicopters hovered over
the ship. Reporters worked the waterfront bars. Prostitutes were enlisted in attempts to buy crew lists. Contractor people were
offered as much as fifteen hundred dollars for their stories. None of the ship's crew sold out.""",
    [se(9, 'mid'), se(9, 'low'), se(3, 'top'), pg(2, 'mid')],
    quote="“The Glomar Explorer was soon a fortress besieged...”")
seg("""There was one internal leak, and security found it through a pair of boots. A New York Times story in April nineteen
seventy five mentioned, in passing, the issue of a pair of boots to a new crew member. The logistics records were searched,
the receipt for the boots was found, and the leaker was identified: an office worker who had been on the program for four
months, whose younger brother had been on the relief crew in Hawaii.""",
    [se(9, 'low'), se(10, 'top'), se(10, 'mid')],
    quote="“The logistics records were searched, the receipt for the boots found, and the leaker uncovered.”")

# 27 MATADOR
seg("""Even as the story broke, the C I A was preparing to go back. The second mission was code named Matador. Clementine got
five new arms, made of a heavier but more forgiving steel, and new legs, because the first set had been left on the bottom.
Cameras were moved to match the new target. Preparations continued for a start in early July nineteen seventy five. But
the Soviets now knew. As proof that the U S S R had gotten the message, the history says, the Soviets assigned one of their
ships to sit and monitor the site of their lost submarine. Clementine was ready for a new attempt, the engineers wrote, but
the second chance was not to be.""",
    [en(30, 'mid'), se(9, 'top'), pg(49, 'top'), cr(21)], chapter="MATADOR",
    quote="“Clementine was ready for a new attempt, but the second chance was not to be.”")

# 28 NEITHER CONFIRM NOR DENY
seg("""Officially, the government still said almost nothing. On the thirteenth of April, nineteen seventy six, in the Rose
Garden, a reporter asked President Gerald Ford about the link between Howard Hughes and the C I A. Ford answered: The only
link that I think I can comment on is the one that involved the Glomar, where one of his companies was involved in the
construction of that ship and its operation. Other than that, I don't think it is appropriate for me to discuss a
relationship that may or may not have existed.""",
    [FORD_P, FORD, FORD], chapter="Neither Confirm Nor Deny",
    quote="“...I don’t think it is appropriate for me to discuss a relationship that may or may not have existed.” — President Ford, 13 April 1976")
seg("""Someone asked the C I A, under the Freedom of Information Act, for its records about its contacts with the media
over the ship. The Agency answered that it could neither confirm nor deny that such records existed. In nineteen seventy
six a federal appeals court upheld that answer, in the case Phillippi versus C I A. Ever since, a government reply that
neither confirms nor denies has had a name. It is called a Glomar response. You can still find it today, in letters like
this one from two thousand and nine. The ship is gone from the headlines, but its name became a part of American law.""",
    [SHINER, SHINER, GLOMAR, GLOMAR],
    quote="“The origins of the Glomar response date back to... Phillippi v. CIA (D.C. Cir. 1976)...” — CIA declaration, 2017")

# 29 WHAT WAS IT WORTH?
seg("""So was it worth it? The total cost is still redacted in every document. The engineering article mentions only that
there was great pressure, in nineteen seventy two, to keep the total under two hundred million dollars, and it spends pages
defending the project against charges of cost escalation. The history admits that applying the cost benefit principle to
Azorian is one of the most difficult exercises there is. It quotes Packard's argument: if they waited until all the risks
were eliminated, the project would never get under way. And it concludes that a government too timid to undertake
calculable risks in pursuit of a proper objective would not be true to itself, or to the people it serves.""",
    [en(43, 'top'), en(44, 'top'), pg(49, 'mid'), pg(49, 'low')], chapter="What Was It Worth?",
    quote="“...a government or organization too timid to undertake calculable risks in pursuit of a proper objective would not be true to itself.”")
seg("""The machines outlived the secret. The Explorer was reactivated as an honest to goodness mining ship, used by a
consortium led by Lockheed to test a real mining machine. The National Science Foundation planned to turn her into a deep
ocean drilling ship. The giant barge was used by the Department of Energy. And one of Clementine's arms, the engineers
noted, ended up as part of a tensile test facility in Southern California. The biggest secret salvage operation in history
had come full circle: the cover story had become real.""",
    [en(44, 'low'), en(45, 'top'), cr(12), ds(1610)])

# 30 FINAL THOUGHTS
seg("""Let us put it all together. March nineteen sixty eight: submarine seven twenty two is lost with all hands. April
nineteen sixty nine: Packard asks the C I A to find a way to raise her. October nineteen seventy: a ten percent chance of
success. August nineteen seventy one: Packard wants to cancel. November nineteen seventy two: the Explorer is launched.
December nineteen seventy two: President Nixon says go on. September nineteen seventy three: a coup in Valparaiso. July
nineteen seventy four: the Chazhma asks what are you doing here. August nineteen seventy four: lift off. March nineteen
seventy five: Jack Anderson breaks the story. And two thousand and ten: the C I A releases its own history, still full of
black lines.""",
    [pg(1), pg(19, 'top'), pg(39, 'down'), pg(43, 'top'), pg(50, 'top')], chapter="The Timeline",
    quote="1968 SUB LOST • 1969 PACKARD • 1972 NIXON SAYS GO • 1974 LIFT-OFF • 1975 ANDERSON • 2010 RELEASED")
seg("""Even today, the C I A has not told us exactly what was in the part of the submarine it raised, or what it learned.
So here is my question for you. Was Project Azorian a triumph of engineering and nerve, or a fortune spent on a six year old
wreck? Tell me in the comments. And if you want the next declassified file, told only from the documents, subscribe to The
Declassified Desk. Thank you for watching.""",
    [cr(29), ds(1600), sp(121)])

spec = {
    'out': D + '/azorian_long.mp4', 'workdir': D + '/work', 'title': 'PROJECT AZORIAN',
    'subtitle': "THE CIA'S SECRET THEFT OF A SOVIET SUBMARINE", 'title_bg': C + '/c29.png', 'title_after': 1,
    'intro_chapter': 'What Are You Doing Here?',
    'voice': {'model': '/home/claude/odd/voice/en_US-libritts-high.onnx', 'length_scale': 1.08},
    'music': ['/home/claude/long/music/loc-jukebox-762933-largo.mp3',
              '/home/claude/long/music/loc-jukebox-301205-lohengrin-prelude.mp3',
              '/home/claude/long/music/loc-jukebox-762792-elegie.mp3',
              '/home/claude/long/music/loc-jukebox-121490-tannh-user-overture.mp3'],
    'segments': S,
    'endcard': 'SUBSCRIBE FOR MORE\\NDECLASSIFIED FILES\\N{\\c&H3030E0&}COMMENT BELOW!',
    'shorts': [{
        'out': D + '/azorian_short.mp4',
        'hook': 'THE CIA STOLE\\NA SOVIET SUB\\N{\\c&H3030E0&}WHILE SOVIETS WATCHED',
        'segments': [
            {'text': "July nineteen seventy four. A Soviet navy ship comes out of the fog in the Pacific, and circles an American ship.",
             'cap': "July 1974. A Soviet navy ship comes out of the fog in the Pacific and circles an American ship.",
             'shots': [ds(1556)]},
            {'text': "By radio, the Soviets ask: What are you doing here? The Americans answer: deep ocean mining tests.",
             'cap': "By radio, the Soviets ask: What are you doing here? The Americans answer: deep ocean mining tests.",
             'shots': [pg(39, 'low')]},
            {'text': "It was a lie. The ship was the C I A's Hughes Glomar Explorer, and three miles below lay a sunken Soviet submarine.",
             'cap': "It was a lie. The ship was the CIA's Hughes Glomar Explorer, and three miles below lay a sunken Soviet submarine.",
             'shots': [cr(29)]},
            {'text': "Two Soviet ships watched, and never knew they were witnessing the theft of their own sub. Full documentary on our channel.",
             'cap': "Two Soviet ships watched, and never knew they were witnessing the theft of their own sub. Full documentary on our channel.",
             'shots': [pg(46, 'top'), cr(20)]},
        ]}],
}
json.dump(spec, open(D + '/azorian.json', 'w'), indent=1, ensure_ascii=False)
print(len(S), 'segments', sum(len(s['text'].split()) for s in S), 'words', sum(1 for s in S if s.get('chapter')), 'chapters')
