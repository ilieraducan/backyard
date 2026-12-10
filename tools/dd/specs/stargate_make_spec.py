#!/usr/bin/env python3
"""Spec for The Declassified Desk Type A: STARGATE — 20+ years of CIA, Army and DIA psychic spies.
Facts only from documents opened for this build (all U.S. government records, CIA Reading Room mirror on archive.org):
 kress     K. Kress, "Parapsychology in Intelligence: A Personal Review and Conclusions", Studies in Intelligence, Winter 1977 (CIA-RDP96-00791R000200030040-0)
 scanate   SRI, "Project SCANATE: Exploratory Research in Remote Viewing", 1973 (CIA-RDP79-00999A000400050002-4)
 jup       Sherman & Swann, "An Experimental Psychic Probe of the Planet Jupiter", 27 April 1973 (NSA-RDP96X00790R000100040010-3)
 urdf      Los Alamos analyst, "An Analysis of a Remote-Viewing Experiment of URDF-3", 4 Dec 1975 (CIA-RDP96-00791R000200240001-0)
 cob       DIA, "Controlled Offensive Behavior - USSR", July 1972 (CIA-RDP96-00787R000100120001-9)
 gondola   902d MI Group, "GONDOLA WISH Assessment Report", 25 Aug 1978 (CIA-RDP96-00788R002000160001-3)
 human     "Human Use Review of Project GRILL FLAME", 1979-80 (CIA-RDP96-00788R001100440028-3)
 secagr    GRILL FLAME Security Agreement form (CIA-RDP96-00788R001200010005-4) — only the oath text is shown
 iran      "GRILL FLAME Evaluation in Support of Iranian Hostage Situation", 16 Mar 1981 (CIA-RDP96-00788R001000340001-4)
 rose      "INSCOM GRILL FLAME Briefing for Congressman Rose", 17 Apr 1981 (CIA-RDP96-00788R001100190004-7)
 clbrief   "CENTER LANE briefing to Commander, USAINSCOM", 24 Aug 1983 (CIA-RDP96-00788R001700220005-6)
 clxfer    "Transfer of the CENTER LANE Project", 1984 (CIA-RDP96-00788R001500090026-0)
 ssdci     "Briefing Support for 17 June 1985 SUN STREAK Briefing to the DCI" (CIA-RDP96-00789R003800030001-7)
 sseval    DIA "Special Report - SUN STREAK Evaluation", Nov 1989 (CIA-RDP96-00789R000700260003-4)
 air       American Institutes for Research, "An Evaluation of Remote Viewing: Research and Applications", 29 Sep 1995 (CIA-RDP96-00791R000200180006-4)
 transfer  "Complete Star Gate Transfer Chronology", 18 May 1995 (CIA-RDP96-00791R000200030002-2)
 cdares    "Star Gate - Final Response to CDA", 27 Sep 1995 (CIA-RDP96-00791R000100150004-8)
 appraisal "Review and Appraisal of STAR GATE Collection" (C05284228)
Image: NASA poster "Pioneer Encounters Jupiter, December 3, 1973" (public domain mark), archive.org PioneerEncountersJupitermed.
"""
import json, sys
sys.path.insert(0, '/home/claude/dd/sg')
from lib import F, page, band, box

D = '/home/claude/dd/sg'
JUP = {'img': D + '/img/jupiter_poster.jpg'}
FIG = box('kress', 8, 0.17, 0.15, 0.93, 0.76)          # Figure 1 (target site + crane comparison)
SITE = box('kress', 8, 0.18, 0.16, 0.93, 0.41)         # (a) target site
CRANES = box('kress', 8, 0.20, 0.45, 0.92, 0.71)       # (b) crane comparison
DRAW = box('kress', 8, 0.57, 0.46, 0.92, 0.70)         # Price's sketch
REAL = box('kress', 8, 0.20, 0.45, 0.56, 0.71)         # artist's view of the real crane

S = []
def seg(text, shots, chapter=None, quote=None):
    s = {'text': ' '.join(text.split()), 'shots': shots}
    if chapter: s['chapter'] = chapter
    if quote: s['quote'] = quote
    S.append(s)

# 0 HOOK
seg("""July, nineteen seventy four. Stanford Research Institute, California. A man sits at a table
with a pencil. He has been given nothing but a pair of map coordinates, and told that somewhere at that point lies a Soviet
weapons research site. He has never been there. He closes his eyes. And he draws a giant crane on rails, so big, he says, that
a man walking past only comes up to the axles of its wheels. Months later, a nuclear analyst at Los Alamos compares the
drawing with the real crane, and writes that it seems inconceivable that he could have drawn such a
likeness, unless he actually saw it, or someone told him what to draw. For more than twenty years, the C I A, the Army and the
Defense Intelligence Agency paid people to spy with their minds. This is the entire declassified story of Stargate.""",
    [CRANES, DRAW, F('urdf', 'It seems inconceivable to imagine'), FIG])

# 1 THE FILES
seg("""Everything in this film comes from the government's own paperwork. In nineteen ninety five the C I A declassified its
part in the program, and over the following years the Agency released the rest of the Star Gate collection. A C I A memo
describes it as a twenty year Intelligence Community program focusing on the use of paranormal phenomena, the use of psychics
and remote viewing, with records spanning nineteen seventy two to nineteen ninety six, about forty five boxes of material.
Session transcripts, training manuals, security oaths, budget fights and evaluations. We will lean most on two documents. A
personal history written in nineteen seventy seven by the C I A officer who ran the early project, and the final evaluation
written for the C I A in nineteen ninety five. Where the documents are blacked out, or where they disagree, we will say so.""",
    [F('appraisal', 'was a 20-year Intelligence'), page('kress', 1), page('air', 1), F('appraisal', 'program records span')],
    chapter="The Files",
    quote="“The STAR GATE program was a 20-year Intelligence Community program, focusing on the use of paranormal phenomena.”")

# 2 HITLER'S SEERS
seg("""The officer was Kenneth Kress, a physicist. His article, Parapsychology in Intelligence, a personal review and
conclusions, appeared in the winter nineteen seventy seven issue of the C I A's classified journal, Studies in Intelligence.
He starts with a warning about the subject itself. There tend to be two reactions to parapsychology, he writes, positive or
negative, with little in between. Some people instantly reject it, saying in effect, I would not believe this stuff even if
it were true. Others, who have had personal conversion experiences, become convinced that one unexplained success
establishes a phenomenon.""",
    [page('kress', 2), F('kress', 'The Central Intelligence Agency has investigated'), F('kress', 'I would not believe this stuff')],
    chapter="A Personal Review",
    quote="“...saying, in effect, ‘I would not believe this stuff even if it were true.’” — CIA, 1977")
seg("""According to Kress, reports of extrasensory perception had reached U S national security agencies at least since the
Second World War, when Hitler was said to rely on astrologers and seers. In nineteen fifty two the Department of Defense was
lectured on the possible usefulness of extrasensory perception in psychological warfare. And in nineteen sixty one the chief of
the C I A's Technical Services Division became interested. Under the auspices of Project Ultra, an Oxford parapsychologist
prepared a review which claimed that E S P had been demonstrated, but was not understood or controllable. The report, Kress
writes, was read with interest, but produced no further action for another decade.""",
    [F('kress', 'Anecdotal reports of'), F('kress', 'induced one of the earliest'), F('kress', 'Under the auspices of Project')],
    quote="“...ESP was demonstrated but not understood or controllable.” — review for CIA, 1960s")
seg("""Kress does not pretend to have the answer. His summary is careful. The C I A took the initiative by sponsoring serious
parapsychological research, he writes, but circumstances, biases, and fear of ridicule prevented it from completing a scientific
investigation. He even names one of the fears: the Proxmire effect, the worry that a senator would hold a government research
contract up for public scorn. Tantalizing but incomplete data were generated, he concludes, data which show that on occasion,
unexplained results of genuine intelligence significance occur. This is not to say, he adds, that parapsychology is a proven
intelligence tool. It is to say that the evaluation is not yet complete.""",
    [F('kress', 'The Agency took the initiative'), F('kress', 'The “ Proxmire Effect'), F('kress', 'Tantalizing but incomplete data')],
    quote="“...on occasion unexplained results of genuine intelligence significance occur.” — CIA, 1977")

# 3 TWO LASER PHYSICISTS
seg("""What woke the subject up again were two laser physicists. Doctor Russell Targ had been interested in parapsychology
for most of his adult life. Doctor Harold Puthoff, a theoretician, had come to the field in the early nineteen seventies after
years of work in quantum electronics. In April nineteen seventy two, Targ met C I A officers from the Office of Scientific
Intelligence. He told them he had contacts who had seen and documented Soviet investigations of psychokinesis. Films of
Soviets moving inanimate objects by mental powers were made available to Agency analysts. An officer from the Office of Research
and Development went to see Targ, who had just joined the Stanford Research Institute, S R I, in Menlo Park, California.""",
    [F('kress', 'Two laser physicists'), F('kress', 'In April of 1972'), F('kress', 'Films of Soviets moving')],
    chapter="Two Laser Physicists",
    quote="“Films of Soviets moving inanimate objects by ‘mental powers’ were made available to analysts...”")
seg("""Then came a demonstration. Targ and Puthoff had found a man who apparently had psychokinetic abilities. They took him,
on a surprise visit, to a superconducting magnetometer in the Stanford physics department, used in experiments to hunt for
quarks, and shielded as well as technology would allow. According to the C I A account, when the man placed his attention on the
interior of the magnetometer, the output signal was visibly disturbed. Several other correlations of his mental efforts with
the signal were observed, variations never seen before or after the visit. Puthoff summarized the event in a letter to the
C I A in June nineteen seventy two.""",
    [F('kress', 'These proposals were quickly followed'), F('kress', 'the magnetometer be as well'), F('kress', 'indicating a change in the internal')],
    quote="“...the output signal was visibly disturbed, indicating a change in the internal magnetic field.”")

# 4 EIGHT HUNDRED SEVENTY FOUR DOLLARS
seg("""The C I A's first payment for psychic research was tiny. For a cost of eight hundred and seventy four dollars, one
officer from Technical Services and one from Research and Development spent a few days at S R I in August nineteen seventy two
with Targ, Puthoff and the same man. He was asked to describe objects hidden out of sight by the C I A personnel. The descriptions
were so startlingly accurate, Kress writes, that the two officers recommended the work be continued and expanded. Another two
thousand five hundred dollars was approved. By October nineteen seventy two Kress himself was the project officer, chosen
because of his physics background, and the Office of Technical Service funded a fifty thousand dollar expanded effort.""",
    [F('kress', 'For a cost of'), F('kress', 'The descriptions were so startlingly'), F('kress', 'By October, 1972')],
    chapter="$874",
    quote="“For a cost of $874... The descriptions were so startlingly accurate...” — CIA, 1977")
seg("""And then the data started to misbehave. The abilities seemed individualistic. One subject, by mental effort, apparently
raised the temperature measured by a thermistor, something the second subject could not do. The second subject could reproduce,
with impressive accuracy, information sealed inside envelopes, while the first could reproduce nothing. Worse, repeating the
same experiment with the same subject did not give consistent results. Kress puts it plainly. I began to have serious feelings
of being involved with a fraud.""",
    [F('kress', 'included tests of several abilities'), F('kress', 'I began to have serious'), F('kress', 'subject did not yield consistent')],
    quote="“I began to have serious feelings of being involved with a fraud.” — Kenneth Kress, CIA")

# 5 JUPITER
seg("""Some of the experiments from this period sound like science fiction. On the evening of April twenty seventh, nineteen
seventy three, two men tried to visit the planet Jupiter with their minds. One was Harold Sherman, in Arkansas. The
other was Ingo Swann, on the West Coast, with Puthoff and Targ recording on video. The idea was that NASA's Pioneer
ten probe was on its way to Jupiter, and would one day send back data to check against. The two men worked for half an hour at the
same moment, then compared notes by telephone. The transcript was typed up, and a copy ended up in government files.""",
    [JUP, page('jup', 1), F('jup', 'Based on this situation'), F('jup', 'The psychic probes thus took')],
    chapter="A Probe of Jupiter",
    quote="“...it was decided to probe psychically the planet Jupiter.” — Sherman & Swann, 27 April 1973")
seg("""Both men saw a glowing, crystal laden atmosphere, deep clouds and violent winds. Sherman saw huge volcanic peaks.
Swann saw an enormous mountain range, about thirty one thousand feet high, and liquid like water. Sherman also predicted that
Pioneer ten was on a collision course with one of Jupiter's largest moons. Pioneer ten flew past Jupiter in December nineteen
seventy three and kept going. And Jupiter, as far as science knows, has no solid surface for mountains to stand on. To their
credit, the paper itself says that neither man claimed validity for the results. But it shows what the early program was
willing to try.""",
    [F('jup', 'The atmosphere seems unusually'), F('jup', 'There is an enormous mountain'), F('jup', 'Collision of Pioneer 10'), JUP],
    quote="“Neither Mr. Sherman nor Mr. Swann claim validity for their results...”")

# 6 SCANATE
seg("""The work that mattered to the C I A was closer to home. It was called Scanate, scanning by coordinate. Ingo Swann had
suggested that a person could view a remote place given nothing but its latitude and longitude. S R I tested it. In a training
series, one hundred targets on the earth's surface were chosen at random, ten a day for ten days. Swann was given a coordinate
and had to answer immediately. Forty five north, one hundred fifty west. Ocean, beautiful blue green waves. Sixty four north,
nineteen west. Volcano to the southwest. The target was near Mount Hekla in Iceland. S R I itself warned that the training runs
could be explained by memory, so the real test had to be double blind.""",
    [page('scanate', 1), F('scanate', 'For the first experiment'), F('scanate', 'Table 1. Run 10'), F('scanate', 'We must, of course')],
    chapter="Scanning by Coordinate",
    quote="“...given a target location by latitude and longitude only, for which he had to provide an immediate response...”")
seg("""In May nineteen seventy three, a scientist at the sponsoring agency sent S R I a set of coordinates in the mountains
of Virginia. Swann described rolling hills, lawns like those around a military base, and old bunkers, or maybe a covered
reservoir. The next morning he wrote: is this a former Nike base or something like that? I seem to get the impression of
something underground, but I'm not sure. The same coordinates were given separately, by telephone, to a second subject, a
businessman who wanted to stay anonymous. The S R I report calls him simply, Pat. Pat mailed back pages. A road cut under the
trees, looks deliberately so. Underground storage areas behind aluminum roll up doors. Records, file cabinets, computers,
large maps.""",
    [F('scanate', 'Virginia Site'), F('scanate', 'This seems to be some sort'), F('scanate', 'Perceived that peak area'), F('scanate', 'storage area, microfilm')],
    quote="“Perceived that peak area has large underground storage areas.” — subject ‘Pat’, June 1973")
seg("""Asked to go back for codewords, Pat listed folder labels: Cueball, Fourteen Ball, Eight Ball, Rackup, and names of
officers. The C I A's later account says what happened next. The coordinates were really those of an officer's vacation
property. Both subjects had described a military like facility, which looked like a miss. But the two descriptions matched each
other so closely that the officer drove out to look. A few miles from the vacation property he found a sensitive government
installation. In Kress's words, Price provided a list of project titles, including one of extreme sensitivity, and the
codename of the site. Other information about the layout was accurate. Some, such as the names of people at the site, proved
incorrect.""",
    [F('scanate', 'Top of desk had papers'), F('kress', 'During the summer of 1973'), F('kress', 'To the surprise of the OSI'), F('kress', 'The evaluation was, as usual')],
    quote="“To the surprise of the OSI officer, he soon discovered a sensitive government installation a few miles from the vacation property.”")
seg("""Pat did not stop there. In the same report, he volunteered that he had scanned the other side of the globe for a Soviet
bloc equivalent of the Virginia site, and found one in the Ural mountains. He gave his own coordinates and described an underground
site of reinforced concrete with steel roll up doors, helipads, light rail tracks running into the mountain, an unusually high ratio of
women to men, at least at night, and thirty miles to the north, a radar installation with one large dish and two smaller ones. All of it
went to the sponsoring agency for evaluation. The released file does not include the answer.""",
    [F('scanate', 'Urals Site'), F('scanate', 'underground, reinforced concrete'), F('scanate', '30 miles north'), F('scanate', 'The above reports were submitted')],
    quote="“...he scanned the other side of the globe for a Bloc equivalent, and found one in the Urals...” — SRI, 1973")

# 7 PAT PRICE
seg("""That anonymous businessman was Pat Price, named in the C I A history as the third sensitive subject at S R I, who
became available in early nineteen seventy three. According to Kress, he had no military or intelligence background. In the
same S R I report Swann went further afield. Given coordinates deep in the southern Indian Ocean, a spot that falls on the
remote Kerguelen islands, he said: my initial response is that it's an island, maybe a mountain sticking up through a cloud
cover. He drew a coastline, buildings, a radar antenna, two large white tanks and a small airstrip. S R I noted that the results
with sponsor coordinates were being evaluated separately at the sponsoring agency.""",
    [F('kress', 'About this time, a third sensitive'), F('scanate', 'Island Site'), F('scanate', 'something like a radar antenna'), F('scanate', 'For security and logistical')],
    chapter="Pat Price",
    quote="“My initial response is that it's an island, maybe a mountain sticking up through a cloud cover.” — Ingo Swann, July 1973")

# 8 TOO SENSITIVE
seg("""Back at headquarters, the project had hit politics. The contract needed management review. In April nineteen seventy
three William Colby, then running clandestine operations, sent it to the Executive Management Committee. An approval memo
was written for the signature of the Director, James Schlesinger. Kress was soon told not to increase the scope and not to
expect any follow on. The project was too sensitive and potentially embarrassing. It should be tabled. Kress notes the timing.
His office was then being investigated for involvement in Watergate, and in May nineteen seventy three the Director had asked
every employee to report anything that might be illegal or improper. As project officer, he writes, clearly my sense of timing
had not been guided by useful paranormal abilities.""",
    [F('kress', 'The contract required additional'), F('kress', 'The project was too sensitive'), F('kress', 'involvement in the Watergate')],
    chapter="Too Sensitive",
    quote="“The project was too sensitive and potentially embarrassing. It should be tabled.”")
seg("""The Virginia results changed minds. By then Colby was Director, and the new heads of the technical offices were
favorably impressed. A jointly funded program began in February nineteen seventy four, with Kress again as project officer.
The premise was remarkable. The project proceeded on the premise that the phenomena existed. The objective was to develop and
utilize them. Research and Development would study what made psychics different and design rigorous experiments. Technical
Services would test whether psychics were useful in operations, without worrying how it worked.""",
    [F('kress', 'These experiments took several months'), F('kress', 'The project proceeded on the premise'), F('kress', 'The ORD funds were devoted')],
    quote="“The project proceeded on the premise that the phenomena existed; the objective was to develop and utilize them.”")

# 9 THE SOVIET THREAT
seg("""Why would serious people fund this? Part of the answer is fear of the Soviet Union. In July nineteen seventy two the
Defense Intelligence Agency published a secret study called Controlled Offensive Behavior, U S S R, written by an Army medical
intelligence officer. It covered Soviet research on sound, light, drugs and hypnosis, and a whole section on parapsychology. It
reported that a Soviet scientist, Doctor Vasilev, claimed to have run long distance telepathy experiments between Leningrad
and Sevastopol in nineteen sixty three, and quoted his view that the discovery of the energy behind telepathy would be equivalent
to the discovery of atomic energy.""",
    [page('cob', 1), F('cob', 'This report summarizes the information'), F('cob', 'Since 1962, Doctor Vasilev'), F('cob', 'In 1963, Doctor Vasilev claimed')],
    chapter="The Soviet Threat",
    quote="“The discovery of the energy underlying telepathic communication will be equivalent to the discovery of atomic energy.” — quoted by DIA, 1972")
seg("""The study's summary went further. Based on their head start and financial support, it said, it could be concluded that
Soviet knowledge in this field is superior to that of the U S. Much of its evidence came from books, magazines and émigré
scientists, and the report says so in its references. But in Washington the conclusion was what counted. If the Soviets were
working on psychic spying, someone had to find out whether it worked. The C I A history confirms that the Defense
Intelligence Agency, from nineteen seventy three on, was basically interested in the Soviet activities, and in the Agency's
fledgling results.""",
    [F('cob', 'Parapsychological research in the USSR'), F('cob', 'Start" and financial'), F('kress', 'parapsychology was discussed with several members of DIA')],
    quote="“...it could be concluded that Soviet knowledge in this field is superior to that of the US.” — DIA, 1972")

# 10 THE ESP MACHINE
seg("""Inside the C I A, the fight was about rigor. Kress gives one example: the E S P teaching machine, a four state random
number generator. A subject presses a button to guess the machine's current state. Guessing should be right twenty five percent
of the time. S R I had a subject who averaged a statistically very significant twenty nine percent over more than two thousand
five hundred trials. Two skeptical officers argued that the machine was probably not random, and the subject had learned its
patterns. Kress had the Agency's computer services redo the analysis using the machine's actual output. The conclusion: no
evidence of nonrandomness was discovered. He had the subject retested. Another two thousand five hundred trials. More than
twenty eight percent.""",
    [F('kress', 'As an example of the kinds of disputes'), F('kress', 'SRI had a'), F('kress', 'I disagreed. I had the Office')],
    chapter="The ESP Machine",
    quote="“...no evidence of nonrandomness was discovered...” — CIA computer analysis, 1975")
seg("""The skeptics answered that there must be yet another flaw in the experiment or the analysis, but it was not worth finding.
Then new directors arrived. The new head of Research and Development told Kress that he could not accept the reality of
paranormal functioning, but that he understood his own bias, and would simply follow his staff. Support for the project,
Kress writes, was vanishing rapidly. And at exactly that moment, the C I A tried its first real intelligence collection
operation using a psychic.""",
    [F('kress', 'Project Officers, who maintained'), F('kress', 'reviewed the parapsychology project'), F('kress', 'Support for the project was vanishing')],
    quote="“Support for the project was vanishing rapidly.”")

# 11 URDF-3
seg("""The target was in Soviet Kazakhstan, near Semipalatinsk, the main Soviet nuclear test area. American analysts called it
the Semipalatinsk Unidentified Research and Development Facility number three, U R D F three, formerly known as P NUTS. From
reconnaissance photographs they knew it had a huge gantry crane and four structures that looked like oil well derricks. Kress designed
what he called a noisy channel protocol. Pat Price produced bad data as well as good. So first the channel had to prove it was
working: if Price described the crane and the derricks, he would be made witting and asked for real intelligence. Then he would
be tested again and again on features the C I A already knew, to estimate how much of the rest could be trusted.""",
    [F('kress', 'the first intelligence collection operation'), SITE, F('kress', 'An elaborate protocol was designed'), F('kress', 'Secondly, after a working')],
    chapter="URDF-3",
    quote="“...these features were the tall crane and the four structures resembling oil well derricks.”")
seg("""The experiment began on July ninth, nineteen seventy four. Price was given the geographic coordinates, a world atlas
marked with the approximate location, and told only that it was a Soviet research, development and test site. Overnight he
produced a drawing of a crane. It was, he said, a damned big crane, because he saw a person walk by who only came up to the
axles on the wheels. The Los Alamos analysis of the session tapes adds a detail Kress leaves out. On the first day Price saw a
gantry crane, but failed on the layout, and twice avoided drawing the perimeter fence when asked. That evening an experimenter
phoned him and told him to concentrate on the crane.""",
    [F('kress', 'Initially Price was given only'), DRAW, F('urdf', 'During the first day'), F('urdf', 'Price was contacted by phone')],
    quote="Price called it a “damned big crane” — a passing man “only came up to the axles on the wheels.”")
seg("""On the second day, Price drew a rail mounted gantry crane. Look at the two pictures side by side, from the C I A's own
figure. On the left, an artist's rendering of the real crane at U R D F three. On the right, the drawing by the remote viewer.
The Los Alamos analyst wrote that it seems inconceivable to imagine how he could have drawn such a likeness to the actual crane,
unless one, he actually saw it through remote viewing, or two, he was informed of what to draw by someone knowledgeable of the
site. He added that the second possibility is mentioned only because the experiment was not controlled to rule out Price talking
to other people.""",
    [CRANES, REAL, DRAW, F('urdf', 'It seems inconceivable to imagine')],
    quote="“It seems inconceivable to imagine how he could have drawn such a likeness to the actual crane...” — Los Alamos, 1975")

# 12 KEN KRESS. WORKS FOR CIA
seg("""The crane was impressive enough that Kress and his branch chief relaxed the rule about the derricks, and decided to make
Price witting. First, Kress tested him. Targ and Puthoff brought a smiling Pat Price into a conference room. Kress, who was then
a covert employee, was introduced only as the sponsor. He immediately asked Price if he knew him. Yes. Name? Ken Kress. Occupation?
Works for C I A. Since I was then a covert employee, Kress writes, the response was meaningful.""",
    [F('kress', 'When the decision was made to make Price'), F('kress', 'Ken Kress'), F('kress', 'Since I was then a covert')],
    chapter="“Works for CIA”",
    quote="“Name? — Ken Kress. Occupation? — Works for CIA.”")
seg("""After Price signed a secrecy agreement, Kress unrolled a large picture of the site and asked why he had not seen the four
derricks. Wait, I'll check, said Price. He closed his eyes, put on his glasses, because he sees better that way, and after a few
seconds answered: I didn't see them because they are not there any more. Kress's photographs were three or four months old, so he
had no comeback. A few weeks later, the latest reconnaissance came in. Two derricks were partially disassembled, but basically
all four were visible.""",
    [F('kress', 'Why didn’t you see the four derricks'), F('kress', 'Price closed his eyes'), F('kress', 'In a few weeks, the latest URDF-3')],
    quote="“I didn’t see them because they are not there any more.” — Pat Price. (All four were still there.)")

# 13 THE VERDICT FROM LOS ALAMOS
seg("""The full analysis, written at Los Alamos in December nineteen seventy five, reviewed two cassette tapes, seventy nine
pages of transcripts and thirty sketches. Its first line is blunt: the remote viewing experiment of U R D F three by Pat Price
proved to be unsuccessful. On the second day, Price mentioned several landmark type objects that simply did not exist at the site.
The analyst offered an explanation. If he mentioned enough specific objects, he would surely hit on one that is actually present.
And that, he wrote, would make it difficult for any user of the data, who would not know how to tell the fact from the fiction.""",
    [page('urdf', 1), F('urdf', 'The remote-viewing experiment of URDF-3'), F('urdf', 'Price commented that he was seeing'), F('urdf', 'This discrepancy between what Price')],
    chapter="The Verdict from Los Alamos",
    quote="“The remote-viewing experiment of URDF-3 by Pat Price proved to be unsuccessful.” — Los Alamos, 1975")
seg("""The most damaging moment came on the third day. Price was shown a sketch of the site's operations area. The main building
there was underground, with four structures sticking up through the surface. Price saw them as four separate buildings standing
on a concrete apron. Asked directly whether they might be the surface parts of an underground building, he answered: No, that's
a concrete apron, and there's nothing subterranean right in that particular area. Kress's own summary in the C I A history is more
balanced: most of Price's data were wrong or could not be evaluated, but he produced some amazing descriptions, like buildings then
under construction, spherical tank sections, and the crane.""",
    [F('urdf', 'Price was shown a sketch'), F('urdf', 'that\'s a concrete apron'), F('kress', 'In general, most of'), page('urdf', 8)],
    quote="“No, that’s a concrete apron, and there’s nothing subterranean right in that particular area.” — Pat Price")
seg("""The overall result, Kress concluded, was not considered useful. As proof of remote viewing, the data are at best
inconclusive. The skeptical officers in Research and Development went further: since there were no control experiments to
compare with, the data were nothing but lucky guessing. Kress began to doubt his own objectivity. He hired a disinterested
consultant, a theoretical physicist, to review the field first without the C I A data, then with it. The consultant's verdict was
that a large body of reliable experimental evidence points to the inescapable conclusion that extrasensory perception does exist
as a real phenomenon, albeit characterized by rarity and lack of reliability.""",
    [F('kress', 'remote viewing, the data are at best'), F('kress', 'since there were no control'), F('kress', 'reliable experimental evidence')],
    quote="“...albeit characterized by rarity and lack of reliability.” — consultant to CIA, 1975")

# 14 THE EMBASSIES
seg("""Management issued a final challenge. The Office of Technical Service is not in the research business, it said. Do
something of genuine operational significance. The idea came from the audio teams, the people with the difficult and dangerous job
of planting bugs. Two foreign embassies had been entered by C I A audio teams years before, so their interiors were known. Price
was given exterior photographs and coordinates, and asked to visit them with his mind and find the code rooms.""",
    [F('kress', 'Because of the general skepticism'), F('kress', 'An intriguing idea was selected'), F('kress', 'The interiors of two foreign')],
    chapter="The Embassies",
    quote="“OTS is not in the research business; do something of genuine operational significance.”")
seg("""In both cases, according to the C I A history, Price correctly located the code rooms. He produced copious data, such as the
location of interior doors and the colors of marble stairs and fireplaces, that were accurate and specific. As usual, much was
also vague and incorrect. The operations officer involved concluded: it is my considered opinion that this technique, whatever it
is, offers definite operational possibilities. The embassies are not named in the released text.""",
    [F('kress', 'In both cases, Price correctly'), F('kress', 'the operations officer involved concluded'), F('kress', 'This result was reviewed within OTS')],
    quote="“It is my considered opinion that this technique—whatever it is—offers definite operational possibilities.”")

# 15 LIBYA AND THE DEATH OF PAT PRICE
seg("""Even so, the reviews went against the research. According to the Research and Development officers, it was not
productive or even competent, and all Agency funding for paranormal research stopped. Testing with S R I was dropped, a personal
services contract was signed with Price alone, and because Kress was judged to be, in his own words, a positively biased advocate,
Price was handed to a more pragmatic operations psychologist. The new tasking came from the C I A's Libya desk. Earlier, a group
of Agency engineers who had volunteered as viewers had been given a Libyan site by coordinates, and described new construction that
could be a surface to air missile training site. The Libya desk officer was impressed. An agent, he said, had reported essentially
the same story.""",
    [F('kress', 'According to the ORD Project Officers'), F('kress', 'Since I was judged to be'), F('kress', 'The OTS engineers described new')],
    chapter="Libya",
    quote="“The OTS engineers described new construction which could be an SA-3 missile training site.”")
seg("""A second set of Libyan coordinates went to Pat Price. He quickly returned a report describing a guerrilla training site,
with a map like drawing, and a related underwater sabotage training facility several hundred kilometers away on the coast. Some of it
was checked with special reconnaissance. New information produced by Price, the history says, was verified. The Libya desk
escalated: what was going on inside those buildings, the plans and intentions. The second list of requirements was passed to Pat
Price. Price died of a heart attack a few days later, and the program stopped. There have been no further C I A sponsored
intelligence collection tests.""",
    [F('kress', 'The second set of Libyan'), F('kress', 'New information produced by Price'), F('kress', 'Price died of a heart attack')],
    quote="“Price died of a heart attack a few days later, and the program stopped.” — CIA, 1977")

# 16 BUSH, TURNER AND THE POINT MEN
seg("""Kress dates the end of real C I A interest to July nineteen seventy five. In November nineteen seventy six, Director
George Bush learned that official Soviets were visiting S R I and questioning Puthoff and Targ about their work. He asked for and
received a briefing on the C I A's investigations, then left the Agency before anything happened. Later, Director Stansfield Turner
revealed publicly that the C I A had had operational interest in parapsychology. Kress's postscript lists the other agencies that
came and went. The Navy funded a replication at S R I, got a different effect the second time, then grew worried the research was
mind warfare related, and stopped. A meeting at DARPA turned into a several hour confrontation with officials convened especially to
debunk the results.""",
    [F('kress', 'Since July, 1975'), F('kress', 'During November of'), F('kress', 'The Defense Advanced Research'), F('kress', 'The Navy reviewed part')],
    chapter="The Point Men",
    quote="“...a several-hour confrontation with an assemblage of hostile DARPA people who had been convened especially to debunk our results.”")
seg("""The strangest entry concerns the Army. Its interest, Kress writes, was generated by data from Vietnam. Certain point men,
the soldiers who led patrols into hostile territory, had far fewer casualties from booby traps and ambushes than average. The Army
gave extensive physical and psychological tests to a group of unusually successful point men, and came to no conclusion other than
that perhaps paranormal capabilities may be the explanation. Meanwhile active funding had shifted to the Air Force's Foreign
Technology Division, which was trying to send and receive signals by paranormal means. The C I A was out. The military was about to
come in.""",
    [F('kress', 'The Army Materiel Command learned'), F('kress', 'point men'), F('kress', 'The active funding for parapsychology')],
    quote="“...came to no conclusion other than perhaps that paranormal capabilities may be the explanation!”")

# 17 GONDOLA WISH
seg("""The Army's first program had a peculiar goal: to think like a Soviet psychic spy. In September nineteen seventy seven the
nine hundred and second Military Intelligence Group began investigating the intelligence threat posed by Soviet parapsychology.
Its assessment report of August nineteen seventy eight says the investigation revealed a serious threat, and a need for a
comprehensive countermeasures program. The plan was to train Army intelligence personnel to mimic Soviet collectors, then use
them to see which American secrets could be exposed by parapsychological means. The project was called Gondola Wish.""",
    [page('gondola', 1), F('gondola', 'This office has been investigating'), F('gondola', 'GONDOLA WISH is a program designed')],
    chapter="Gondola Wish",
    quote="“This investigation revealed a serious threat posed by the Soviet parapsychological intelligence collection capability.” — U.S. Army, 1978")
seg("""The technique chosen was not even remote viewing as S R I defined it. It was the out of the body experience, which the
report defines as an experience in which one's center of consciousness seems to be in a spatial location separate from that of one's
physical body. After liaison with the C I A, the Defense Intelligence Agency and the Air Force, and security checks on the
staff, the Army chose the Monroe Institute of Applied Sciences in Afton, Virginia. Its director, Robert Monroe, agreed to train
Military Intelligence personnel on a confidential basis, in October and November nineteen seventy eight, for a fee of two thousand
dollars.""",
    [F('gondola', 'The parapsychological technique to be used'), F('gondola', 'Intense liaison with CIA'), F('gondola', 'Robert A. Monroe')],
    quote="“...one’s center of consciousness seems to be in a spatial location separate from that of one’s physical body.”")

# 18 GRILL FLAME
seg("""By nineteen seventy nine the Army effort had a new code name: Grill Flame. And with it came a legal problem. At the
request of Army intelligence, the Office of the Army General Counsel asked whether Grill Flame raised human use issues. On
February fifteenth, nineteen seventy nine, it answered that Grill Flame could be classified as one involving testing on human
subjects. Army activities were to be discontinued until the Surgeon General had reviewed them. Eight days later the order went
out: no further experiments are to be conducted until actions are taken to comply with Army guidelines.""",
    [F('human', 'The Office of the Army General Counsel'), F('human', 'could be classified as one'), F('human', 'No further experiments are to be')],
    chapter="Grill Flame",
    quote="“Project GRILL FLAME could be classified as one involving testing on human subjects.” — Army General Counsel, 1979")
seg("""In March nineteen seventy nine, Puthoff and Targ presented their protocol to a Surgeon General's board in a Pentagon
conference room. The board decided it was technology transfer, not research. But when it reviewed an Army missile command protocol
later that year, it found real research on human subjects, with minimal risk, and asked for two unusual warnings in the consent
form. First, the risks subjects may face if they come to believe they possess the capability to use their powers for personal profit.
Second, the possibility that they may lose the esteem or respect of colleagues, and suffer career damage.""",
    [F('human', 'Mr. Targ and Dr. Puthoff presented'), F('human', 'found the MICOM protocol'), F('human', 'The risks and responsibilities')],
    quote="“...if they come to believe they possess the capability to use their ‘powers’ for personal profit.”")
seg("""Everyone who joined signed an oath. The Grill Flame security agreement reads: I do solemnly swear that I will never divulge,
publish, or reveal, by word, conduct, or by any other means, such classified information or knowledge. The obligation, it says,
remains binding even after the end of government service. Hundreds of pages of session transcripts survive from these years, coded
sessions, sketches, summaries, each one stamped Grill Flame.""",
    [F('secagr', 'I do solemnly swear'), F('secagr', 'I understand that no change'), F('secagr', 'reservation or purpose of evasion')],
    quote="“I do solemnly swear that I will never divulge, publish, or reveal... such classified information.” — GRILL FLAME oath")

# 19 THE HOSTAGES
seg("""Then came the biggest operational test in the program's history. On November fourth, nineteen seventy nine, the U S
embassy in Tehran was seized and Americans were taken hostage. From November twenty third, nineteen seventy nine to January
thirteenth, nineteen eighty one, the Army's Grill Flame unit worked for the Joint Chiefs of Staff on the hostage
crisis. The Joint Chiefs' evaluator, a lieutenant colonel, rated every report. In March nineteen eighty one the project manager sent
the final scorecard up the chain.""",
    [F('iran', 'GRILL FLAME Evaluation in Support'), F('iran', 'We have now received the final'), page('iran', 1)],
    chapter="The Hostages",
    quote="“...our work in support of the Iranian hostage situation. The evaluation covers the period 23 November 1979 through 13 January 1981.”")
seg("""There were two hundred and two reports. The Joint Chiefs rated seven positive. Fifty nine possible or partial. One hundred
and twelve negative. The unit itself, rereading the same comments, scored them more kindly. The memo admits it is very dangerous for
an office to evaluate its own work, then argues anyway. When the viewers said hostages were in a specific building and they were
not, the report was negative, and the unit agreed. But when the viewers said buildings were empty, and they were, the evaluator still
did not call it positive. By the Joint Chiefs' count, thirty seven percent of the reports had some correlation or use. By the unit's
own count, forty five.""",
    [page('iran', 5), F('iran', 'It is interesting to note'), F('iran', 'in several cases our reports'), page('iran', 5)],
    quote="JCS: 7 positive, 59 possible/partial, 112 negative of 202 reports — “JCS rates 37%... we raise that percentage to only 45%.”")
seg("""The same memo is unusually honest about the cost to the people involved. This specific project, it says, created numerous
personal as well as psychological problems for individual members. The unit did not know how to handle a long range requirement,
or the media coverage. Viewers tried to isolate themselves from the news, but it was impossible. Several sources became very tired
working the same problem over and over, always without any proper feedback. Among the lessons learned: extreme or protracted
duration of a project will generally lead to negative results. And for targets about which little is known, remote viewing
information must only be used for guiding other intelligence collection.""",
    [F('iran', 'This specific project created numerous'), F('iran', 'Extreme or protracted duration'), F('iran', 'For targets about which little is known')],
    quote="“This specific project created numerous personal as well as psychological problems for individual members.”")
seg("""And yet the memo ends on a confident note. One must keep in mind the relative low cost of this project versus the
information gained, it says. The information provided to the user apparently could not be obtained through normal intelligence
collection channels. The degree of success appears to at least equal, if not surpass, other collection methods. Remember who wrote
that sentence: the manager of the unit, grading his own work, about a mission in which the Joint Chiefs had marked more than half of the
reports negative.""",
    [F('iran', 'One must keep in mind the relative'), F('iran', 'The degree of success appears'), page('iran', 5)],
    quote="“The degree of success appears to at least equal, if not surpass, other collection methods.” — unit manager, 1981")

# 20 CONGRESSMAN ROSE
seg("""The program now had a friend in Congress. On April sixteenth, nineteen eighty one, the Grill Flame project manager briefed
Congressman Charlie Rose, chairman of the evaluation subcommittee of the House Intelligence Committee. Rose opened by saying research
in the field had to continue in an orderly manner, and had to be funded properly. He stated, again, that remote viewing potentially
was a most valuable asset for the intelligence community. But he also expressed concern about the unit being operational on what might
be a premature basis. The answer: every tasking agency was warned not to use the information as single source, and every report said
so.""",
    [page('rose', 1), F('rose', 'Congressman Rose opened the meeting'), F('rose', 'Remote Viewing potentially'), F('rose', 'He expressed concern with us')],
    chapter="Congressman Rose",
    quote="“...Remote Viewing potentially was a most valuable asset for the intelligence community and that work in that area had to continue.”")
seg("""The project manager closed with a recommendation. Civilian organizations, he said, all had their own special interests,
which had led to a very disjointed effort. If the Department of Defense was going to seriously study the value of parapsychology,
then someone must decide to undertake and manage a serious effort designed to settle once and for all any questions concerning this
field. Congressman Rose thanked them and told them to keep up the outstanding work. It would take fourteen more years to settle it.""",
    [F('rose', 'I summarized my presentation'), F('rose', 'settle once and for all'), F('rose', 'expressed his thanks for a very')],
    quote="“...a serious effort designed to settle once and for all any questions concerning this field.” — Army, 1981")

# 21 CENTER LANE
seg("""In the early nineteen eighties the Army unit was renamed again: the I N S C O M Center Lane Project. Its patron was the
commander of Army Intelligence and Security Command, Major General Stubblebine. A memo of August nineteen eighty three
schedules a briefing for him on the Monroe Institute, with the project manager, the operations officer, and a Mr Joe McMoneagle. Interview summaries from these years carry project numbers like eight three zero seven. Then, in nineteen eighty
four, the Army decided to discontinue the Center Lane Project and transfer its operational effort to the Defense Intelligence Agency.""",
    [F('clbrief', 'MG Stubblebine requested a briefing'), page('clbrief', 1), F('clxfer', 'ORIGIN OF ACTION'), F('clxfer', 'The ICLP manager has held')],
    chapter="Center Lane",
    quote="“...discontinue INSCOM CENTER LANE Project (ICLP) and transfer appropriate operational and R&D efforts...” — 1984")
seg("""The transfer papers describe the future plainly: a concept that will permit the continuation of intelligence collection
through psychoenergetics within the Department of Defense, in a program managed by the Defense Intelligence Agency, and coordinated
across the intelligence community, including the National Security Agency and the C I A. The Army's medical research command would
do the science, to validate the psychoenergetic phenomena. The new program would operate under strict security.""",
    [F('clxfer', 'These discussions resulted in a concept'), F('clxfer', 'DIA and USAMRDC signed'), F('clxfer', 'Discussions to date with DIA')],
    quote="“...the continuation of intelligence collection through psychoenergetics within DoD in a program that will be managed by DIA.”")

# 22 SUN STREAK
seg("""Under the Defense Intelligence Agency it became Sun Streak. A nineteen eighty nine evaluation gives the history: D I A
received operational control of the six person Army unit in nineteen eighty five, and twelve billets were authorized in nineteen
eighty six. Sun Streak became a special access program, and won human use approval. In June nineteen eighty five the unit prepared
a briefing for the Director of Central Intelligence, with a blue briefing book on what it called successful intelligence collection
projects of Grill Flame and Center Lane.""",
    [page('sseval', 1), band('sseval', 6, 'up'), F('ssdci', 'The following material is provided')],
    chapter="Sun Streak",
    quote="“SUN STREAK is an in-house DIA project for developing an operational psychoenergetics (i.e., remote viewing) capability.”")
seg("""The training example chosen for the Director is a good illustration of the method. From a set of geographic coordinates
alone, a trainee identified the Saint Louis Arch. He was then told to describe what was located fourteen point eight kilometers
southwest of the arch. He wrote: the building has a somber, quiet, official feel. People go to this place to seek knowledge. The
history deals with old colonial America. It was this man's home. A historical military leader, about five foot ten, black hair and a
beard. I see a picture in my mind of U S Grant. The site, the briefing notes, was indeed the farm once owned by Ulysses S Grant. It is
worth remembering this was a training exercise, chosen to impress.""",
    [F('ssdci', 'FROM A SET OF GEOGRAPHIC'), F('ssdci', 'THE BUILDING 14.8'), F('ssdci', 'MAN. THIS MAN'), F('ssdci', 'AS YOU CAN SEE')],
    quote="“...IN THINKING ABOUT THE ABOVE INFORMATION I SEE A PICTURE IN MY MIND OF U. S. GRANT.” — DIA briefing, 1985")

# 23 STAR GATE
seg("""In the early nineteen nineties the program got the name it is remembered by: Star Gate. The nineteen ninety five evaluation
describes three objectives. Operations, using remote viewing to collect intelligence against foreign targets. Research and
development, laboratory studies to improve remote viewing. And foreign assessment, analysis of other countries' efforts to exploit
the paranormal. From nineteen eighty six to early nineteen ninety five, the program received more than two hundred tasks from
operational military organizations. The targets were identified with as little detail as possible, to avoid telegraphing the
answer.""",
    [F('air', 'Star Gate" is a Defense Intelligence'), F('air', 'world; and "Foreign Assessment'), F('air', 'From 1986 to the first quarter')],
    chapter="Star Gate",
    quote="“‘Star Gate’ is a Defense Intelligence Agency (DIA) program which involved the use of paranormal phenomena...”")
seg("""By nineteen ninety five, only three viewers were left at Fort Meade. Each had worked in the program for at least five years.
Their techniques differed. One used coordinate viewing coupled with meditation. The second relied on relaxation and meditation. The
third relied on channelling and automatic writing. They said all the techniques were physically and emotionally draining, and that
the results were somewhat ambiguous or vague. They admitted something else. When they had background information about a target,
they sometimes changed the content of their reports to bring it into line with what they knew. And they said earlier managers had
edited or changed their reports.""",
    [F('air', 'The viewers had worked in the program'), F('air', 'TECHNIQUES: Each of the three'), F('air', 'when they had background information it sometimes')],
    quote="“The third viewer relied on channelling and automatic writing.” — AIR, 1995")
seg("""The viewers also told the reviewers what hurt their accuracy. The quality suffered when they were given a large number of
repetitive tasks in a short time, when the targets lacked intrinsic interest, and when outside evaluations put too much pressure on
them. Some targets were particularly difficult, and nobody knew exactly why. What they asked for was a manager who understood the
process, and a steadier workload, rather than periods of boom and bust. Even in their own description, the work sounds less like
spying than like an art form that nobody could control.""",
    [F('air', 'CONDITIONS PROMOTING ACCURACY'), F('air', 'they felt that the quality of viewing suffered'), F('air', 'rather than periods of boom and bust')],
    quote="“...the quality of viewing suffered when they were presented with a large number of repetitive taskings over a short period of time.”")

# 24 THE SCORECARD
seg("""For the first time, in nineteen ninety four, the customers were asked to grade the product. By May first, nineteen
ninety five, the three viewers had answered forty tasks from five organizations. On accuracy, on a six point scale where one is best,
most scores were twos and threes, with thirteen ones. On value, on a five point scale, most scores were threes and fours. There were no
ones at all. The reviewers concluded that the utility of remote viewing for operational intelligence collection cannot be
substantiated.""",
    [F('air', 'In 1994, the DIA Star Gate program office'), F('air', 'Ninety-nine accuracy scores'), F('air', 'After careful study of the RV')],
    chapter="The Scorecard",
    quote="“...there are no ‘1’s’ and 11 scores of ‘2’.” — value scores, Star Gate tasking, 1995")
seg("""The customer interviews are worse. One unit commander had asked for help in a suspected espionage case. Four viewings came
back. They did not agree with each other, they were broad and ambiguous, and they missed the most important evidence in the case, the
suspect's finances. The information was not used. Another customer, who worked on criminal organizations and ships, found the viewings
useful for background, but not for specific questions, like where something was on a ship. The last program manager told the
reviewers that, in his experience, no viewings served as the primary input into an operational decision.""",
    [F('air', 'The target in this case was a person'), F('air', 'of the case, particularly financial'), F('air', 'In the manager')],
    quote="“In the manager’s experience, no viewings served as the primary input into an operational decision.”")
seg("""The reviewers also pointed out a deeper problem. The conditions under which remote viewing was studied in the laboratory did
not apply to intelligence work. In the lab, viewers described one of five photographs and got feedback afterwards. In operations,
viewers often could not be given feedback at all, and real targets might not have the features that produce hits. Even if the
laboratory effect were completely real, the report argued, it would not follow that it could find a hostage, a ship's cargo, or a spy.""",
    [F('air', 'The conditions under which the remote viewing phenomenon'), F('air', 'viewers cannot be provided with feedback'), F('air', 'Further, even if it could be demonstrated')],
    quote="“...viewers cannot be provided with feedback and targets may not display the characteristics needed to produce hits.”")

# 25 TWO SCIENTISTS
seg("""The laboratory side was reviewed by two scientists picked to represent both sides. Jessica Utts, a statistician at the
University of California at Davis, had published work favorable to the paranormal. Ray Hyman, a psychologist at the University of
Oregon, represented the skeptics. Utts's conclusion could not be stronger. Using the standards applied to any other area of science, it
is concluded that psychic functioning has been well established. The statistical results are far beyond what is expected by chance.""",
    [F('air', 'To evaluate the research program'), F('air', 'psychic functioning has been well'), page('air', 31)],
    chapter="Two Scientists",
    quote="“Using the standards applied to any other area of science, it is concluded that psychic functioning has been well established.” — J. Utts, 1995")
seg("""Hyman agreed on more than you might expect. The later experiments were free of the obvious flaws of the early S R I work,
and the effects were too large and consistent to be statistical flukes. But he argued that a real scientific claim needs more than a
difference from chance. It needs a phenomenon that varies lawfully under specified conditions. Parapsychology, he wrote, still rests
on significant effects under conditions that are still not reliably specified, and it is premature to try to explain them. The joint
conclusion of the panel: a statistically significant laboratory effect has been demonstrated, but it is unclear whether it can be
attributed to paranormal ability, rather than the judges, the targets, or the methods.""",
    [page('air', 79), F('air', 'A statistically significant laboratory'), F('air', 'It is unclear whether the observed')],
    quote="“Evidence has not been provided that clearly demonstrates that the causes of hits are due to the operation of paranormal phenomena.”")

# 26 THE VERDICT
seg("""The final judgment was delivered on September twenty ninth, nineteen ninety five. The end users had found some accuracy on
broad background, but no concrete, specific information. The reports were inconsistent, inaccurate with regard to specifics, and
required substantial subjective interpretation. And then the sentence that ended the program. In no case had the information
provided ever been used to guide intelligence operations. Thus, remote viewing failed to produce actionable intelligence. Continued
use of remote viewing in intelligence gathering operations, the report concluded, is not warranted.""",
    [band('air', 8, 'up'), F('air', 'The information provided was inconsistent'), band('air', 8, 'mid'), F('air', 'sufficient quality and accuracy')],
    chapter="The Verdict",
    quote="“In no case had the information provided ever been used to guide intelligence operations.” — AIR report for CIA, 1995")
seg("""Behind the scenes, the end had been months in the making. In January nineteen ninety five Congress directed that Star Gate
be transferred from the Defense Intelligence Agency to the C I A. The Agency's chronology shows archives of twenty years of files being
gathered, a site visit to Fort Meade, and the National Research Council turning down a request to do the review, citing its earlier
study, and stating that the case for remote viewing is virtually nonexistent. On September twenty seventh, nineteen ninety five, the
C I A's Director of Research and Development sent his recommendations. Terminate remote viewing operations within the intelligence
community. Terminate research and development. Declassify the files for the National Archives.""",
    [page('transfer', 1), F('transfer', 'the case for remote'), F('cdares', 'Terminate remote viewing operations'), F('cdares', 'Perform a comprehensive declassification')],
    quote="“...the case for remote viewing...is virtually nonexistent.” — National Research Council, as quoted by CIA, 1995")
seg("""The same memo records two more pieces of the ending. A separate assessment of Russian parapsychology, the old fear that
started the Army's program, was completed in parallel by the National Intelligence Officer for science and technology, with help from
the Star Gate staff. And Congress itself had written that the time had come for a re evaluation of the classification of the program.
On the first of July, nineteen ninety five, Star Gate was officially transferred from the Defense Intelligence Agency to the C I A, the
first step of the order from Congress. The C I A then spent years declassifying the files, in two batches, for the public archive where we
read them today.""",
    [F('cdares', 'parapsychology with the assistance of DIA'), F('cdares', 'the time has come for a re-evaluation'), F('appraisal', 'On 1 July 1995'), F('appraisal', 'CDC has developed a schedule')],
    quote="“On 1 July 1995, the STAR GATE program was officially transferred from the DIA to CIA...”")

# 27 WHAT REMAINS
seg("""Let us put it all together. Nineteen seventy two: two laser physicists, Soviet films, and eight hundred seventy four
dollars. Nineteen seventy three: a probe of Jupiter, and a secret site in Virginia. Nineteen seventy four: the crane at U R D F three.
Nineteen seventy five: two embassies, a Libyan camp, and the death of Pat Price. Nineteen seventy eight: Gondola Wish. Nineteen seventy
nine: Grill Flame, human use, and the hostages in Tehran. Nineteen eighty four: Center Lane goes to D I A. Nineteen eighty six: Sun
Streak. The early nineteen nineties: Star Gate. And nineteen ninety five: in no case had the information ever been used to guide
intelligence operations.""",
    [page('kress', 1), CRANES, page('iran', 1), page('sseval', 1), F('air', 'The information provided was inconsistent')],
    chapter="The Timeline",
    quote="1972 SRI • 1974 URDF-3 CRANE • 1979 GRILL FLAME • 1984 CENTER LANE • 1986 SUN STREAK • 1990s STAR GATE • 1995 TERMINATED")
seg("""Kenneth Kress ended his nineteen seventy seven history by saying the subject should be allowed to rise or fall on its merits,
and not stumble over bureaucratic charters and people who are irrevocably on one side or the other. Twenty three years of documents
later, both sides still claim the files prove them right. Some viewers hit things nobody can easily explain, like the crane. And most of
what they said was wrong. So here is my question for you. Was Stargate a real intelligence tool that was never given a fair chance,
or a twenty year lesson in how smart people fool themselves? Tell me in the comments. And if you want the next declassified file,
told only from the documents, subscribe to The Declassified Desk. Thank you for watching.""",
    [F('kress', 'es, can then rise or fall'), DRAW, F('air', 'sufficient quality and accuracy'), FIG])
seg("""Kress also left a warning that is easy to miss. After the first S R I results were published, there was an explosion of
public interest in psychic research, books, television reports, sessions at professional societies. He thought that was mostly
healthy. But there was, he wrote, a less positive aspect. Before adequate assessment was made by the C I A and others, we may have
allowed some important national security information out into the public domain. Whatever you believe about the phenomenon, the
interest of foreign governments was real. Soviet officials, as we saw, came to S R I to ask about it.""",
    [F('kress', 'In the non-government world'), F('kress', 'There is a less positive aspect'), F('kress', 'During November of')],
    quote="“...we may have allowed some important national security information out into the public domain.” — CIA, 1977")

spec = {
    'out': D + '/stargate_long.mp4', 'workdir': D + '/work', 'title': 'PROJECT STARGATE',
    'subtitle': "THE CIA AND PENTAGON'S PSYCHIC SPIES", 'title_bg': CRANES['img'], 'title_after': 1,
    'intro_chapter': 'The Crane',
    'font_title': 'Anton', 'font_text': 'Roboto',
    'voice': {'model': '/home/claude/odd/voice/en_US-libritts-high.onnx', 'length_scale': 1.08},
    'music': ['/home/claude/long/music/loc-jukebox-762792-elegie.mp3',
              '/home/claude/long/music/loc-jukebox-762933-largo.mp3',
              '/home/claude/long/music/loc-jukebox-301205-lohengrin-prelude.mp3',
              '/home/claude/long/music/loc-jukebox-121490-tannh-user-overture.mp3'],
    'segments': S,
    'endcard': 'SUBSCRIBE FOR MORE\\NDECLASSIFIED FILES\\N{\\c&H3030E0&}COMMENT BELOW!',
    'shorts': [{
        'out': D + '/stargate_short.mp4',
        'hook': 'THE CIA ASKED\\NA PSYCHIC TO SPY\\N{\\c&H3030E0&}ON THE SOVIETS',
        'endcard': 'FULL DOCUMENTARY\\N{\\c&H3030E0&}ON OUR CHANNEL',
        'segments': [
            {'text': "Nineteen seventy four. The C I A gives a psychic nothing but map coordinates of a secret Soviet weapons site.",
             'cap': "1974. The CIA gives a psychic nothing but map coordinates of a secret Soviet weapons site.",
             'shots': [SITE]},
            {'text': "He has never been there. He closes his eyes, and draws a giant crane on rails.",
             'cap': "He has never been there. He closes his eyes, and draws a giant crane on rails.",
             'shots': [DRAW]},
            {'text': "Here is his drawing, next to the real crane, from the C I A's own files. A Los Alamos analyst wrote that the likeness was inconceivable, unless he really saw it, or someone told him what to draw.",
             'cap': "Here is his drawing, next to the real crane, from the CIA's own files. A Los Alamos analyst called the likeness inconceivable, unless he really saw it, or someone told him what to draw.",
             'shots': [CRANES]},
            {'text': "The C I A, the Army and the Defense Intelligence Agency kept paying psychics for more than twenty years. Did it ever work? The full declassified story is on our channel.",
             'cap': "The CIA, the Army and the DIA kept paying psychics for more than 20 years. Did it ever work? Full documentary on our channel.",
             'shots': [FIG]},
        ]}],
}
json.dump(spec, open(D + '/stargate.json', 'w'), indent=1, ensure_ascii=False)
print(len(S), 'segments', sum(len(s['text'].split()) for s in S), 'words', sum(1 for s in S if s.get('chapter')), 'chapters')
