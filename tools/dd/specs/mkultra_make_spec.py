#!/usr/bin/env python3
"""Spec for The Declassified Desk Type A: Project MKUltra. Facts only from:
- Senate joint hearing 'Project MKULTRA, the CIA's Program of Research in Behavioral Modification', Aug 3 1977
  (CIA Reading Room 00163357 on archive.org) incl. Appendix A = Church Committee Final Report Book I pp. 385-422
- Report to the President by the Commission on CIA Activities within the United States (Rockefeller), June 1975
"""
import json
from PIL import Image
D = '/home/claude/dd/mk'
H = D + '/src/hi'
I = D + '/img'
_sz = {}

def pg(n, part=None):
    p = f'{H}/p{n}-{n:03d}.png'
    if part is None:
        return {'img': p}
    if p not in _sz:
        _sz[p] = Image.open(p).size
    w, h = _sz[p]
    bands = {'top': (0.10, 0.40), 'mid': (0.35, 0.65), 'low': (0.60, 0.90), 'up': (0.10, 0.52), 'down': (0.48, 0.92)}
    a, b = bands[part]
    return {'img': p, 'box': [int(w * 0.24), int(h * a), int(w * 0.95), int(h * b)]}

def im(name, box=None):
    s = {'img': f'{I}/{name}'}
    if box: s['box'] = box
    return s

def bp(t):
    return {'clip': f'{I}/blueprint.mp4', 'ss': t}

S = []
def seg(text, shots, chapter=None, quote=None):
    s = {'text': ' '.join(text.split()), 'shots': shots}
    if chapter: s['chapter'] = chapter
    if quote: s['quote'] = quote
    S.append(s)

# 0 HOOK
seg("""November, nineteen fifty three. A cabin by a lake in the hills of Maryland. Ten scientists sit down after dinner,
and someone pours a glass of Cointreau. Twenty minutes later, they are told that the liqueur was laced with L S D.
Nine days later, one of those men falls from the tenth floor of a hotel in New York. For more than twenty years,
his family would not be told why. This is the story of Project M K Ultra, the C I A's secret program to find
a way to control the human mind. And we will tell it the only honest way: from the documents themselves.""",
    [pg(78, 'mid'), pg(79, 'top'), im('cia_hq.jpg'), pg(1)])

# 1
seg("""The main document on your screen is the record of a United States Senate hearing, held on August third,
nineteen seventy seven. Its title: Project M K Ultra, the C I A's Program of Research in Behavioral Modification.
It is a joint hearing of the Senate Select Committee on Intelligence, and of the Subcommittee on Health and
Scientific Research. The witness is the Director of Central Intelligence himself, Admiral Stansfield Turner.
And bound into the back of the same volume is a second document: the chapter of the Church Committee's final
report on the testing of drugs by American intelligence. Together, they are the closest thing we have to an
official history of M K Ultra. Everything you will hear in this film comes from these pages, and from one more:
the report of the Rockefeller Commission of nineteen seventy five. Where the documents are silent, we will say so.""",
    [pg(1), pg(5, 'top'), pg(69, 'top'), pg(69, 'mid')], chapter="The Files",
    quote="“Project MKULTRA, the CIA's Program of Research in Behavioral Modification.” Joint hearing, U.S. Senate, August 3, 1977")

# 2
seg("""To understand why the C I A went looking for a mind control drug, you have to go back to the late nineteen
forties. The Cold War has just begun. In the Soviet bloc, accused men stand up in show trials and confess.
Soon American soldiers will be fighting, and being captured, in Korea. In Washington, a question takes hold. Do the communists have a drug, or a technique, that can break a man's will? The Rockefeller
Commission put it plainly. The C I A's interest, it wrote, was prompted by reports that the Soviet Union was
experimenting with such drugs, and by speculation that the confessions introduced during trials in the Soviet
bloc in the late nineteen forties might have been elicited by drugs or hypnosis. Great concern over Soviet and
North Korean techniques in brainwashing, the Commission added, continued into the early nineteen fifties.""",
    [bp(1035), bp(1305), bp(990), bp(630)], chapter="Fear of Brainwashing")

# 3
seg("""Inside the Agency, the fear was real, and it was written down. In nineteen fifty two, the Chief of the C I A's
Medical Staff wrote a memorandum that the Church Committee later quoted in full. There is ample evidence, he
wrote, in the reports of innumerable interrogations, that the communists were utilizing drugs, physical duress,
electric shock, and possibly hypnosis against their enemies. With such evidence, it is difficult not to keep from
becoming rabid about our apparent laxity. We are forced by this mounting evidence to assume a more aggressive role
in the development of these techniques. And then a warning, which in hindsight reads like a prophecy. We must be
cautious, he wrote, to maintain strict, inviolable control, because of the havoc that could be wrought by such
techniques in unscrupulous hands.""",
    [pg(75, 'top'), pg(75, 'top'), bp(1260)],
    quote="“We are forced by this mounting evidence to assume a more aggressive role in the development of these techniques.” — Chief, CIA Medical Staff, 1952")

# 4
seg("""One drug in particular frightened them: L S D. The C I A, according to the Church Committee, had received reports
that the Soviet Union was engaged in intensive efforts to produce L S D, and that the Soviets had tried to purchase
the world's supply of the chemical. Years later, a C I A officer who had worked closely with the drug tried to
explain the mood of those days to Senate investigators. It is awfully hard, he said, in this day and age, to
reproduce how frightening all of this was to us at the time. We were literally terrified, because this was the
one material that we had ever been able to locate that really had potential fantastic possibilities if used wrongly.""",
    [pg(74, 'low'), pg(74, 'low'), pg(75, 'top')], chapter="The Terrifying Drug",
    quote="“We were literally terrified, because this was the one material that we had ever been able to locate that really had potential fantastic possibilities if used wrongly.”")

# 5
seg("""M K Ultra did not appear out of nowhere. It had ancestors, and the Church Committee lists them one by one.
The first was not even a C I A program. Project Chatter was run by the Navy, beginning in the fall of nineteen
forty seven. Responding to reports of amazing results achieved by the Soviets with so called truth drugs, the Navy
tested substances like scopolamine and mescaline on animals and on human subjects, to measure their speech
inducing qualities. The project grew during the Korean War, and ended in nineteen fifty three. Then came the
C I A's own program. Project Bluebird was approved by the Director in nineteen fifty. Its goals, as written in the
file, were to condition personnel against having information extracted from them, to investigate the possibility
of control of an individual by special interrogation techniques, to enhance memory, and to defend Agency people
against hostile control.""",
    [pg(69, 'mid'), pg(69, 'low'), pg(69, 'low')], chapter="Chatter, Bluebird, Artichoke",
    quote="“(b) investigating the possibility of control of an individual by application of special interrogation techniques” — Project BLUEBIRD")

# 6
seg("""In August nineteen fifty one, Bluebird got a new name: Artichoke. Artichoke ran in house experiments on
interrogation, and it also carried out interrogations overseas, combining the drug sodium pentothal with hypnosis.
Representatives of every Agency unit involved met almost monthly to discuss their progress, including the planning
of overseas interrogations. And the language of the program began to change. The Church Committee found that
chemical and biological agents were now to be studied in order to perfect techniques for the abstraction of
information from individuals whether willing or not, and to develop means for the control of the activities and
mental capacities of individuals, whether willing or not. The defensive orientation, the Committee concluded,
soon became secondary.""",
    [pg(70, 'top'), pg(75, 'mid'), pg(75, 'mid')],
    quote="“...develop means for the control of the activities and mental capacities of individuals whether willing or not.”")

# 7
seg("""Now we come to the man whose name is on this program. In April nineteen fifty three, Richard Helms, then the
Assistant Deputy Director for Plans, sent a proposal to the Director of Central Intelligence, Allen Dulles. He
asked for a special funding mechanism, for highly sensitive research into the use of biological and chemical
materials in altering human behavior. The proposal described it as research to develop a capability in the covert
use of biological and chemical materials. Aside from the offensive potential, it said, such a capability gives us
a thorough knowledge of the enemy's theoretical potential, thus enabling us to defend ourselves against a foe who
might not be as restrained in the use of these techniques as we are. On April thirteenth, nineteen fifty three,
Allen Dulles approved it. The program was given a cryptonym: M K Ultra.""",
    [im('dulles.jpg'), pg(72, 'top'), pg(72, 'mid')], chapter="April 13, 1953",
    quote="“MKULTRA was approved by the DCI on April 13, 1953 along the lines proposed by ADDP Helms.”")

# 8
seg("""What exactly did Helms want to build? The Church Committee quotes another passage from his proposal, and it is
one of the most chilling sentences in the entire file. We intend, Helms wrote, to investigate the development of a
chemical material which causes a reversible, non toxic, aberrant mental state, the specific nature of which can be
reasonably well predicted for each individual. This material could potentially aid in discrediting individuals,
eliciting information, and implanting suggestions and other forms of mental control. Read that list again.
Discrediting. Eliciting information. Implanting suggestions. This was not a plan to defend American soldiers
against brainwashing. It was a plan to do it.""",
    [pg(80, 'mid'), pg(80, 'mid'), pg(72, 'top')],
    quote="“This material could potentially aid in discrediting individuals, eliciting information, and implanting suggestions and other forms of mental control.”")

# 9
seg("""M K Ultra was built to stay invisible, even inside the C I A. The Agency's normal administrative controls were
waived for programs involving chemical and biological agents, to protect their security. The head of the C I A's
own Audit Branch later said these waivers produced gross administrative failures. And when the Inspector General
surveyed the program in nineteen sixty three, he listed the reasons it had to be kept so secret. Research in the
manipulation of human behavior, he wrote, is considered by many authorities in medicine and related fields to be
professionally unethical. Some M K Ultra activities raise questions of legality. A final phase of the testing
places the rights and interests of U S citizens in jeopardy. And public disclosure could induce a serious adverse
reaction in U S public opinion.""",
    [pg(72, 'mid'), pg(72, 'mid'), im('cia_1967.jpg')], chapter="Secret Even From the CIA",
    quote="“Research in the manipulation of human behavior is considered by many authorities in medicine and related fields to be professionally unethical.” — CIA Inspector General, 1963")

# 10
seg("""So how do you pay for research that no one is allowed to know about? M K Ultra was an umbrella. Under it sat
dozens of separate subprojects, each with its own number. The search for suitable materials was conducted through
standing arrangements with specialists in universities, pharmaceutical houses, hospitals, state and federal
institutions, and private research organizations. The annual grants to these specialists, the Church Committee
found, were made under ostensible research foundation auspices, thereby concealing the C I A's interest from the
specialist's own institution. Many scientists, in other words, did not know who was really paying for their work.
Over its ten year life, the program's charter expanded to cover radiation, electroshock, various fields of
psychology, psychiatry, sociology and anthropology, graphology, harassment substances, and paramilitary devices.""",
    [pg(72, 'low'), pg(73, 'top'), pg(72, 'low')], chapter="A Secret Umbrella")

# 11
seg("""The research moved in three phases. First, the search for materials. Second, laboratory testing on voluntary
human subjects in various types of institutions. And third, what the documents call the application of M K Ultra
materials in normal life settings. One of the first studies, the Church Committee wrote, was conducted at the
Addiction Research Center in Lexington, Kentucky. It was then known as the Lexington Rehabilitation Center, and it
was in fact a prison for drug addicts serving sentences for drug violations. The test subjects were volunteer
prisoners who, after a brief physical examination and signing a general consent form, were given hallucinogenic
drugs. And as a reward for taking part, the addicts were provided with the drug of their addiction. At the nineteen
seventy seven hearing, Senator Edward Kennedy put it in one sentence: heroin addicts were enticed into
participating in L S D experiments in order to get a reward, heroin.""",
    [pg(73, 'top'), pg(73, 'mid'), pg(6, 'top'), im('kennedy_1976.jpg')], chapter="Lexington, Kentucky",
    quote="“As a reward for participation in the program, the addicts were provided with the drug of their addiction.”")

# 12
seg("""Now we return to that cabin in Maryland. Frank Olson was a civilian employee of the Army, an expert in
aerobiology, assigned to the Special Operations Division at Camp Detrick. That division did three things: it
assessed the vulnerability of American installations to biological attack, it developed techniques for the
offensive use of biological weapons, and it carried out biological research for the C I A. Olson's colleagues
respected him. His superior, Colonel Vincent Ruwet, saw him almost daily, and said that before the experiment he
noticed nothing that would make him believe Olson was of unsound mind. Doctor Robert Lashbrook of the C I A, who had
met Olson monthly, said publicly that before Olson received L S D, as far as he knew, he was perfectly normal.
That, the Church Committee noted, directly contradicts some C I A memoranda written after his death.""",
    [pg(76, 'low'), pg(77, 'top'), pg(77, 'top')], chapter="The Cabin at Deep Creek Lake",
    quote="“As far as I know, he was perfectly normal.” — Dr. Robert Lashbrook, on Frank Olson before the experiment")

# 13
seg("""On November eighteenth, nineteen fifty three, ten scientists from the C I A and Camp Detrick met for a semi
annual review conference at a cabin at Deep Creek Lake, Maryland. Three of them were from the C I A's Technical
Services Staff. Months earlier, in May, Richard Helms had told a staff meeting that the drug was dynamite, and
that he should be advised at all times when it was intended to use it. The Deputy Director for Plans, Frank Wisner,
had ordered that he must personally approve any use of L S D. But Sidney Gottlieb, the C I A chemist who ran the
program, went ahead with only the approval of his immediate supervisor. On Thursday, November nineteenth, after
dinner, a small dose of L S D was placed in a bottle of Cointreau by Robert Lashbrook. All but two of the Detrick
participants received it. One did not drink. The other had a heart condition. About twenty minutes later, Gottlieb
told them what they had swallowed.""",
    [pg(77, 'mid'), pg(77, 'low'), pg(78, 'top'), pg(78, 'top')],
    quote="Helms “indicated that the drug [LSD] was dynamite and that he should be advised at all times when it was intended to use it.”")

# 14
seg("""According to Gottlieb, the drug had a definite effect on the group, to the point that they were boisterous
and laughing, and could not continue the meeting or engage in sensible conversation. The meeting went on until
about one in the morning. Olson, among others, complained of wakefulness during the night. The next Monday he was
waiting for Colonel Ruwet at work at half past seven. For two days his friends and family tried to help him snap
out of what looked like a serious depression. On Tuesday, after an hour long conversation, it was decided that he
needed medical help. Lashbrook arranged it. But the doctor he chose in New York, Harold Abramson, was an allergist
and immunologist. He held no degree in psychiatry. He was chosen, the report says, because he was the doctor
closest to Washington who was experienced with L S D, and cleared by the C I A.""",
    [pg(78, 'mid'), pg(78, 'low'), pg(79, 'top')], chapter="Nine Days",
    quote="“He held no degree in psychiatry, but was associated with research projects supported indirectly by the CIA.”")

# 15
seg("""On Thursday, November twenty sixth, Thanksgiving Day, Olson flew back toward Washington to be with his family.
On the way from the airport he told Ruwet that he was afraid to face them. So Olson and Lashbrook returned to New
York, and it was agreed that he would be placed under regular psychiatric care at an institution closer to home.
On Friday night they could not get a flight, so they checked into the Statler Hotel. According to Lashbrook, Olson
was cheerful. Almost, he said, the Doctor Olson I knew prior to the experiment. At eleven, Olson suggested they go to
bed, and left a wake up call with the hotel operator. At about two thirty in the morning on Saturday, November
twenty eighth, Lashbrook was woken by a crash of glass. Olson, he reported, had crashed through the closed window
blind and the closed window, and fell to his death from their room on the tenth floor.""",
    [pg(79, 'mid'), pg(79, 'low'), pg(79, 'low')],
    quote="“...he fell to his death from the window of our room on the 10th floor.” — Lashbrook report")

# 16
seg("""What happened next is, in its own way, as disturbing as the death itself. Lashbrook's first call was not to the
police. It was to Sidney Gottlieb, at home. When officers arrived, Lashbrook told them he did not know why Olson had
committed suicide, but that Olson suffered from ulcers. The C I A, the Church Committee found, made a substantial
effort to make sure the family received death benefits, but did not tell the Olsons the circumstances of his death.
It worked to prevent the death from being connected with the Agency, and gave Lashbrook complete cover. Inside the
C I A, the General Counsel wrote that he was not happy with the very casual attitude of the people involved, and
that failing to take prudent, reasonable measures when human life is at stake was culpable negligence.""",
    [pg(80, 'top'), pg(80, 'mid'), pg(80, 'low')], chapter="The Cover-Up",
    quote="“...failure to do so was culpable negligence.” — CIA General Counsel to the Inspector General, January 1954")

# 17
seg("""Allen Dulles did respond. In February nineteen fifty four he sent personal letters criticizing the officials
involved for poor judgment in authorizing the drug on such an unwitting basis and without proximate medical
safeguards. But the letters were hand carried, to be read and returned. And a note from the Deputy Director to Helms
told him to inform the men that these are not reprimands, and no personnel file notation is being made. The
Rockefeller Commission would later call them reprimands. The Church Committee disagreed: they were explicitly not
reprimands, and taking part in the events that led to Olson's death had no apparent effect on anyone's career. There
is one more detail worth noticing. The Rockefeller report includes a footnote saying the few remaining records
suggest Olson may have had a history of emotional instability. The Church Committee, as we heard, found his
colleagues describing a perfectly normal man.""",
    [pg(80, 'low'), pg(81, 'top'), pg(81, 'top')],
    quote="“These are not reprimands and no personnel file notation are being made.” — note from the DDCI to Richard Helms, 1954")

# 18
seg("""You might expect that after a man had died, the C I A would stop giving L S D to people without their knowledge.
It did not. On February twelfth, nineteen fifty four, the very day Dulles signed those letters, the Inspector
General reviewed a report on Subproject Number Three of M K Ultra. In it, the same officers who had just been
criticized described one of its purposes: to observe the behavior of unwitting persons being questioned after
having been given a drug. There is no evidence, the Church Committee wrote, that Subproject Three was ever stopped.
It used methods that showed even less concern for safety than the Olson experiment. And the evidence indicates it
continued until nineteen sixty three. The Rockefeller Commission dates the start of this testing on unsuspecting
subjects to nineteen fifty five, first on the West Coast, and from nineteen sixty one on the East Coast as well.""",
    [pg(80, 'mid'), pg(82, 'top'), pg(82, 'top')], chapter="Subproject Number Three",
    quote="...to “observe the behavior of unwitting persons being questioned after having been given a drug.”")

# 19
seg("""How did it work? The Church Committee describes it in a few dry sentences. The individual conducting the test
might make initial contact with a prospective subject selected at random in a bar. He would then invite the person
to a safehouse, where the test drug was given in a drink or in food. C I A personnel might debrief the man running
the test, or watch through a one way mirror, with a tape recorder in the next room. Prior consent was obviously not
obtained. There was no medical screening. There were no doctors present, and no follow up on the people tested.
The testing was carried out, the Committee found, by undercover officers of the Bureau of Narcotics acting for
the C I A. And the Agency's own description of the program boasted that the drugs had been tested on individuals
at all social levels, high and low, native American and foreign.""",
    [pg(82, 'mid'), pg(82, 'mid'), pg(73, 'mid'), pg(73, 'low')], chapter="The Safehouses",
    quote="“...the effectiveness of the substances on individuals at all social levels, high and low, native American and foreign, is of great significance”")

# 20
seg("""In nineteen seventy seven, new financial records gave the safehouses a face. Admiral Turner confirmed to the
Senate that there had been safehouses in San Francisco and New York City, and that three people, not one, were
involved in running them. Senator Kennedy read from the receipts. Two way mirrors, installed in the bedroom.
Decorations for the San Francisco apartment: pictures of French can can dancers, floral prints, drapery, three
framed Toulouse Lautrec posters with black silk mats, red bedroom curtains, and recording equipment. A long run of
cash payments, generally in the hundred dollar range, for undercover agents, operating expenses, drinks, and
entertainment. And on one document, the signature of the principal agent, who referred to the operation as
midnight, and climax. Kennedy asked the Admiral what conclusion he drew about what went on in those safehouses.
Turner answered: No, sir. The room laughed. There is a light side to it, Kennedy said, but there is also an
enormously serious side.""",
    [pg(51, 'mid'), pg(51, 'low'), pg(51, 'low'), im('kennedy_1979.jpg')], chapter="Midnight Climax",
    quote="Sen. Kennedy: “There is a light side to it, but there is also an enormously serious side.”")

# 21
seg("""The Inspector General himself saw the scientific problem. A significant limitation on the effectiveness of
such testing, he wrote in nineteen sixty three, is the infeasibility of performing scientific observation of
results. The people conducting the tests are not qualified scientific observers. Their subjects are seldom
accessible beyond the first hours of the test. In a number of instances, the test subject has become ill for hours
or days, including hospitalization in at least one case, and the agent could only follow up by guarded inquiry.
The Rockefeller Commission could not even learn the details of that hospitalization, because the records had been
destroyed and the witnesses were unavailable. And strangely, the Church Committee noted, greater care seems to have
been taken with foreign prisoners abroad, who in several cases received medical examinations before L S D was used
on them.""",
    [pg(82, 'low'), pg(82, 'low'), pg(83, 'top')], chapter="Subjects Seldom Accessible",
    quote="“Their subjects are seldom accessible beyond the first hours of the test.” — CIA Inspector General, 1963")

# 22
seg("""And the program did reach abroad. A special procedure called M K Delta governed the use of M K Ultra materials
overseas. Because the records were destroyed, the Church Committee wrote, it is impossible to reconstruct the
operational use of these materials, but it began by nineteen fifty three, and possibly as early as nineteen fifty.
Drugs were used mainly as an aid to interrogations, but also for harassment, discrediting, or disabling. An
Inspector General survey in nineteen fifty seven found that the C I A had developed six drugs for operational use,
used in six different operations on a total of thirty three subjects. By nineteen sixty three, the number had
increased substantially. In some interrogations abroad, local physicians were kept on call. They were not told that
hallucinogens had been given. The documents explain why: a physician might diagnose a mental breakdown, which
would be useful in discrediting the person the C I A was interested in.""",
    [pg(73, 'low'), pg(74, 'top'), pg(83, 'mid'), pg(83, 'low')], chapter="MKDelta: Operations Abroad",
    quote="“...six drugs for operational use and they had been used in six different operations on a total of thirty-three subjects.”")

# 23
seg("""The C I A's appetite went well beyond drugs. Under a related project, M K Naomi, the Army's Special Operations
Division at Fort Detrick helped the Agency develop and maintain biological agents and delivery systems. They made
darts coated with biological agents, and pills that could stay potent for weeks or months. They built a special
gun firing darts that could knock out a guard dog, so an agent could slip into an installation and wake the dog up
again on the way out. They tried to make a similar incapacitant for humans, and failed. And when President Nixon
ordered biological weapons and toxins destroyed in nineteen sixty nine and nineteen seventy, a C I A scientist
quietly obtained about eleven grams of shellfish toxin from Fort Detrick. It sat in a little used C I A laboratory,
undetected, for five years.""",
    [pg(70, 'mid'), pg(71, 'top'), pg(71, 'mid'), pg(71, 'low')], chapter="Darts, Pills and Shellfish Toxin",
    quote="“...approximately 11 grams of shellfish toxin ... stored in a little-used CIA laboratory where it went undetected for five years.”")

# 24
seg("""Some of the strangest entries are in Admiral Turner's list of the one hundred forty nine subprojects found in
nineteen seventy seven. Four of them dealt with aspects of magicians' art useful in covert operations. Senator
Richard Schweiker asked the obvious question: how do magicians get into the spook business? Turner answered that he
had interpreted it as how to slip the mickey into the finn. His aide, Al Brody, explained: surreptitious
administration of material to someone, deceptive practices, how to distract someone's attention while you are
doing something else. There was even a study of how magicians and their assistants might pass information to each
other without anyone noticing. Other subprojects covered hypnosis, sleep research, polygraph research, electroshock,
harassment techniques for offensive use, extrasensory perception, and the sabotage of crops and materials.""",
    [pg(45, 'mid'), pg(45, 'low'), pg(9, 'top'), pg(9, 'mid')], chapter="The Magician's Art",
    quote="Adm. Turner: “I have interpreted this as to how to slip the mickey into the finn.”")

# 25
seg("""In the spring of nineteen sixty three, during a routine survey of the Technical Services Division, a member of
the Inspector General's staff named John Vance learned about M K Ultra, and about the secret testing of L S D on
unwitting Americans. It was not easy to stop. The Deputy Director for Plans told the Inspector General that he had
briefed the Director, and that the Director indicated no disagreement, and therefore the testing would continue.
Only after the Inspector General's report was the unwitting testing suspended. In December nineteen sixty three,
Helms, now Deputy Director for Plans, argued to bring it back. The subjects, he wrote, must be unwitting, because
the operational targets will certainly be unwitting. Otherwise the program would only be pro forma, with a false
sense of accomplishment and readiness.""",
    [pg(74, 'top'), pg(83, 'mid'), pg(83, 'low'), pg(84, 'top')], chapter="The Inspector General",
    quote="Helms: testing on non-witting subjects would be only “pro forma” — “a false sense of accomplishment and readiness.”")

# 26
seg("""Helms kept pressing. In June nineteen sixty four, the acting Director, General Carter, approved
changes to M K Ultra, but added in his own handwriting that unwitting testing will be subject to a separate decision.
That decision never came. In November nineteen sixty four Helms tried again, warning that the Agency's positive
operational capability to use drugs was diminishing for lack of realistic testing. And then, in the same memo, he
wrote a line that may be the most honest sentence in the entire file. He noted that no better covert situation had
been devised than the one that had been used, and that, quote, we have no answer to the moral issue. Once again, no
formal action was taken. According to the Rockefeller Commission, from nineteen sixty three some drug testing went on,
but only on volunteers, mostly prison inmates, and in nineteen sixty seven all projects involving behavior
influencing drugs were terminated.""",
    [pg(84, 'mid'), pg(84, 'low'), pg(85, 'top')], chapter="“No Answer to the Moral Issue”",
    quote="“We have no answer to the moral issue.” — Richard Helms, Deputy Director for Plans, November 1964")

# 27
seg("""Now the question is: how do we know any of this? Because, by all rights, we should not. In January nineteen
seventy three, M K Ultra records were destroyed by Technical Services Division personnel, acting on the verbal
orders of Doctor Sidney Gottlieb. Gottlieb testified, and Helms confirmed, that in ordering the destruction Gottlieb
was carrying out the verbal order of Helms, then the Director of Central Intelligence. The Rockefeller Commission
counted what was lost: a total of one hundred fifty two separate files. And the Inspector General's report from
nineteen sixty three had already noted a remarkable habit: present practice is to maintain no records of the
planning and approval of test programs. When the investigators came in nineteen seventy five, almost everyone
connected to the program had left the Agency. No one, Senator Kennedy said, could be found who remembered the details.""",
    [pg(72, 'top'), pg(8, 'top'), pg(5, 'mid')], chapter="January 1973: Shred Everything",
    quote="“In January 1973, MKULTRA records were destroyed by Technical Services Division personnel acting on the verbal orders of Dr. Sidney Gottlieb.”")

# 28
seg("""The story might have ended there. It did not, because of one stubborn employee and the Freedom of Information Act.
In his statement to the Senate, Admiral Turner explained what happened. Seven boxes of documents had been sent to
the C I A's Retired Records Center outside Washington back in nineteen seventy, by the Budget and Fiscal Section,
instead of with the program files. That departure from normal procedure is why they escaped destruction in
nineteen seventy three, and why they were also missed in nineteen seventy five. An employee answering Freedom of
Information requests about behavioral drugs reviewed every listing of material stored at the records center,
including the financial ones, and found them. In Turner's words, he left no stone unturned. The Agency, Turner
admitted, failed to uncover these documents in nineteen seventy three while trying to destroy them, and failed to
locate them in nineteen seventy five for the Church Committee.""",
    [pg(7, 'low'), pg(8, 'mid'), pg(8, 'mid'), im('cia_hq.jpg')], chapter="Seven Boxes",
    quote="“The employee who located this material did so by leaving no stone unturned in his efforts to respond to FOIA requests.”")

# 29
seg("""They were finance folders: approvals for advances of funds, vouchers, accountings. Not very informative, Turner
said, about the nature of the activities. But money leaves a trail. The boxes covered one hundred forty nine M K Ultra
subprojects. They named one hundred eighty five non government researchers and assistants, and eighty institutions:
forty four colleges or universities, fifteen research foundations or chemical and pharmaceutical companies, twelve
hospitals or clinics, and three penal institutions. Most of them, Turner said, were not aware of Agency sponsorship.
The boxes also revealed that some unwitting testing was carried out on criminal sexual psychopaths confined at a
state hospital, and that a knock out drug was researched in parallel with pain killers for cancer patients. And they
showed a contribution of three hundred seventy five thousand dollars to the building fund of a private medical
institution, routed through an intermediary so that it looked private, and then matched with federal funds.""",
    [pg(8, 'low'), pg(9, 'top'), pg(10, 'mid'), pg(10, 'low')], chapter="149 Subprojects, 80 Institutions",
    quote="“The institutions include 44 colleges or universities, 15 research foundations ... 12 hospitals or clinics ... and 3 penal institutions.”")

# 30
seg("""On August third, nineteen seventy seven, Turner sat before the two committees, and he spoke of events twelve to twenty four years in the past. When Senator Walter Huddleston
asked whether the program had also looked for drugs that could debilitate or even kill, Turner answered: I have not
seen in this series of documentation evidence of desire to kill, but I think the project turned its character from
a defensive to an offensive one as it went along. Asked about the records, he said he could not imagine anyone
having the gall to think he could just blithely destroy records today. And he promised: the C I A is in no way
engaged in either witting or unwitting testing of drugs today.""",
    [pg(46, 'top'), pg(46, 'top'), pg(11, 'top')], chapter="The Admiral Testifies",
    quote="Adm. Turner: “The project turned its character from a defensive to an offensive one as it went along.”")

# 31
seg("""Then the committee called two former employees. Philip Goldman had been listed in an Agency document as a
monitor of the San Francisco program. Under questioning from Senator Kennedy, he said he knew of no safehouse in San
Francisco, and that his job had been to disburse the money and make sure the receipts balanced. Kennedy pointed out
that Goldman had signed a substantive review of the program in May nineteen sixty three, discussing covert and
realistic field trials and the efficiency of delivery systems. Goldman said that if he could read it, he would
certainly agree with whatever was written there. I am perfectly willing, he said, to tell you everything that I can
remember. Kennedy replied: but you cannot remember anything. And about the man whose name appeared on almost every
document, Kennedy said: Gottlieb knows.""",
    [pg(54, 'mid'), pg(55, 'top'), pg(55, 'mid'), pg(51, 'low')], chapter="“You Can't Remember Anything”",
    quote="Goldman: “I am perfectly willing to tell you everything that I can remember.” Kennedy: “But you can't remember anything.”")

# 32
seg("""What did M K Ultra actually achieve? The documents do not record a single working mind control drug. What they
record is cost. The Rockefeller Commission concluded flatly that it was clearly illegal to test potentially
dangerous drugs on unsuspecting United States citizens. The Church Committee found that these programs resulted in
substantial violations of the rights of individuals within the United States, and that there were no attempts to
secure approval for the most controversial parts from the executive branch or Congress. It even found that a
decision to start an Army L S D field program may have rested partly on the belief that the drug had no long term
effects, because the C I A never told the Army about Olson's death. And then there is the sentence the Inspector
General wrote in nineteen fifty seven, which explains the whole culture of secrecy: the knowledge that the Agency
is engaging in unethical and illicit activities would have serious repercussions in political and diplomatic circles.""",
    [pg(76, 'top'), pg(76, 'mid'), pg(70, 'top')], chapter="What Was It All For?",
    quote="“The knowledge that the Agency is engaging in unethical and illicit activities would have serious repercussions...” — CIA Inspector General, 1957")

# 33
seg("""Senator Kennedy closed his opening statement with the words that still sum up this story best. The intelligence
community of this nation, he said, which requires a shroud of secrecy in order to operate, has a very sacred trust
from the American people. The C I A's program of human experimentation in the fifties and sixties violated that
trust. It was violated again on the day the bulk of the agency's records were destroyed in nineteen seventy three.
It is violated each time a responsible official refuses to recollect the details. The best safeguard against abuses
in the future is a complete public accounting of the abuses of the past. Most of the people who were drugged in
those safehouses were never identified. Their names were never in the records. Turner promised only to try to find
out whether there were enough clues to identify them.""",
    [pg(6, 'mid'), pg(6, 'mid'), pg(11, 'mid'), im('kennedy_1976.jpg')], chapter="A Sacred Trust",
    quote="“The best safeguard against abuses in the future is a complete public accounting of the abuses of the past.” — Sen. Edward Kennedy, 1977")

# 34 OUTRO
seg("""That is the declassified story of Project M K Ultra, as told by the documents that survived. If you want the next
file, subscribe to The Declassified Desk, because next we open the C I A's plan to steal a Soviet submarine from the
bottom of the Pacific. And tell me in the comments: if those seven boxes had never been found, do you think we would
know about M K Ultra today? Thank you for watching.""",
    [im('cia_hq.jpg'), pg(1)], chapter="Final Thoughts")

EXTRA = {}
def extra(after, text, shots, chapter=None, quote=None):
    s = {'text': ' '.join(text.split()), 'shots': shots}
    if chapter: s['chapter'] = chapter
    if quote: s['quote'] = quote
    EXTRA.setdefault(after, []).append(s)

extra(11, """The C I A was not alone. The Church Committee report opens its chapter on drug testing with a footnote about a
man named Harold Blauer. On January eighth, nineteen fifty three, months before M K Ultra was even approved, Blauer
died of circulatory collapse and heart failure after an intravenous injection of a synthetic mescaline derivative.
He was a subject of tests run by the New York State Psychiatric Institute, under a contract with the U S Army
Chemical Corps. An Army Inspector General report in nineteen seventy five concluded that his death was directly
attributable to the drug. The Army ran its own L S D program in three phases. First, L S D was given to more than one
thousand American soldiers who volunteered for chemical warfare experiments. Second, ninety five volunteers received
it in clinical tests designed to evaluate intelligence uses. And third, in projects code named Third Chance and Derby
Hat, sixteen unwitting, nonvolunteer subjects were interrogated after receiving L S D in operational field tests.""",
    [pg(68, 'low'), pg(74, 'top'), pg(74, 'mid')], chapter="The Army's Own Experiments",
    quote="“His death was directly attributable to the administration of the synthetic mescaline derivative.”")

extra(13, """Why would experienced scientists do this to their own colleagues? Gottlieb later testified that, given what
they knew at the time, and based on a lot of their own self administration, they thought L S D was a fairly benign
substance in terms of potential harm. The Church Committee did not accept that. It pointed out that this conflicted not
only with Helms' warning that the drug was dynamite, but also with material already supplied to the Technical
Services Staff. In one long memorandum on L S D research, a scientist named Henry Beecher described a conversation in
Switzerland. When he asked whether there had been any accidents with L S D, he was first told: none. Later that
evening, a psychiatrist in Zurich told him there was a case, a woman who had been subject to depression took L S D in
an experiment, became severely depressed, and died three weeks later. Beecher drew a lesson: avoid subjects who are
depressed. Gottlieb testified that he had no recollection of the report.""",
    [pg(78, 'low'), pg(78, 'low'), pg(78, 'mid')],
    quote="“...we thought it was a fairly benign substance in terms of potential harm.” — Sidney Gottlieb, testimony")

extra(19, """The men in charge were not blind to what this meant. During the discussions that eventually ended the unwitting
testing, Richard Helms wrote to the Deputy Director of Central Intelligence. While I share your uneasiness and distaste
for any program which tends to intrude upon an individual's private and legal prerogatives, he wrote, I believe it is
necessary that the Agency maintain a central role in this activity, keep current on enemy capabilities in the
manipulation of human behavior, and maintain an offensive capability. There was even an option on the table to stop
the tests inside the United States and simply continue them abroad. Helms turned it down. Not for moral reasons, but
for security: past efforts overseas, he wrote, had resulted in making an inordinate number of foreign nationals
witting of our role. And the program was so tightly held that even John McCone, the Director of Central Intelligence,
was not briefed on all the details of the testing until nineteen sixty three.""",
    [pg(76, 'top'), pg(76, 'top'), pg(76, 'low')], chapter="Uneasiness and Distaste",
    quote="“While I share your uneasiness and distaste for any program which tends to intrude upon an individual's private and legal prerogatives...” — Richard Helms")

extra(23, """M K Naomi went further still. In a nineteen sixty seven memorandum, the C I A summarized its purposes: to stockpile
severely incapacitating and lethal materials for the specific use of the Technical Services Division, and to keep
special and unique items for spreading biological and chemical materials in operational readiness. The Agency even
asked Fort Detrick to study biological agents against crops and animals. Three methods for a covert attack against
crops, the memo said, had been developed and evaluated under field conditions, in anticipation of a requirement that
was later developed, but was scrubbed just prior to putting into action. The documents do not say what that target
was. And all of this happened with remarkably little coordination. Military testers withheld information from the
C I A. The C I A withheld information from the military, and when it learned of the Army's overseas L S D testing,
it tried to obtain the details secretly. It never told the Army about Frank Olson's death. That silence, the
Committee wrote, may well have led to an unnecessary and potentially lethal Army program.""",
    [pg(70, 'mid'), pg(71, 'mid'), pg(69, 'top'), pg(70, 'top')], chapter="Stockpiles and Secrets",
    quote="“To stockpile severely incapacitating and lethal materials for the specific use of TSD.” — CIA memorandum, 1967")

extra(29, """Turner's staff sorted the one hundred forty nine subprojects into categories, and the list is a map of what the
C I A thought might unlock the human mind. Research into behavioral drugs and alcohol: seventeen subprojects probably
not involving human testing, fourteen definitely involving tests on human volunteers, nineteen probably involving
volunteers, and six involving tests on unwitting subjects. Hypnosis: eight subprojects, two of them combining hypnosis
and drugs. Acquisition of chemicals or drugs: seven. Studies of human behavior, sleep research, and behavioral changes
during psychotherapy. Motivational studies, studies of defectors, assessment and training techniques: twenty four.
Polygraph research. Research on drugs, toxins and biologicals in human tissue, including exotic pathogens and ways to
deliver them. And a set of subprojects that simply moved money to the Army's Special Operations Division at Fort
Detrick, for purposes that the surviving paperwork does not explain.""",
    [pg(9, 'top'), pg(9, 'mid'), pg(9, 'low'), pg(10, 'top')], chapter="A Map of the Mind",
    quote="“6 subprojects involving tests on unwitting subjects.” — Adm. Turner's statement, 1977")

extra(31, """Chairman Daniel Inouye closed the session on an unexpected note. The record should show, he said, that this hearing
was held at the request of the Agency and the Admiral, not because the committee insisted on it. Turner had handed
over, in a classified file, the names of all the institutions and researchers involved. The committee staff, like the
Agency, was working through some eight thousand pages. And Inouye promised that one of the next witnesses would be
Doctor Gottlieb. Then he spoke about oversight. The abuse that we have learned about this morning, he said, is one I
hope will never happen again. But without constant oversight on the part of the Executive Office, on the part of the
Congress, it could happen again. Senator Kennedy, for his part, reminded the room that he had introduced legislation
to extend protections for human research subjects to all federally funded research, including the Defense
Department and the C I A, and that it had passed the Senate unanimously.""",
    [pg(52, 'mid'), pg(52, 'low'), pg(7, 'top')], chapter="It Could Happen Again",
    quote="“Without constant oversight on the part of the Executive Office, on the part of the Congress, it could happen again.” — Sen. Daniel Inouye")

extra(9, """There is a striking contrast in the records between how this was supposed to work and how it did work. According to
the Rockefeller Commission, when the testing of behavior influencing drugs on human subjects was first suggested in
nineteen fifty three, it was also suggested that Agency trainees might be used as test subjects, and that any such
testing was to be carefully supervised and conducted only in the presence of a qualified physician. But the Church
Committee found that the program's compartmentation excluded the C I A's own Medical Staff from the principal research
and testing program. Inside the Agency, the two sides disagreed openly. The Office of Medical Services took the
position that L S D was medically dangerous, and should be given only after a medical examination, by or in the presence
of a physician who had studied it. The Technical Services Division, which ran the operations, wrote the opposite: no
physical examination of the subject is required, a physician need not be present, there is no danger medically in the
use of this material as handled by trained personnel.""",
    [pg(68, 'mid'), pg(82, 'low'), pg(82, 'low')], chapter="Doctors Not Invited",
    quote="“There is no danger medically in the use of this material as handled by TSS trained personnel.” — Technical Services Division")

extra(22, """The Inspector General's survey of nineteen fifty seven described those operational drugs in a single cold
sentence. Six specific products, it said, have been developed and are available for operational use. Three of them are
discrediting and disabling materials which can be administered unwittingly, and permit the exercise of a measure of
control over the actions of the subject. A measure of control. That was, in the end, the goal written into the very
first proposal, and here it is, four years later, listed as a product. At the nineteen seventy seven hearing, Senator
Huddleston asked Admiral Turner whether the Agency had been looking for drugs not only to question people, but to
debilitate an individual, or even kill. Turner answered that he had not seen evidence of a desire to kill in this set
of documents, but that there certainly was an intention to develop drugs that could be of use.""",
    [pg(76, 'mid'), pg(76, 'mid'), pg(46, 'top')],
    quote="“Three of them are discrediting and disabling materials which can be administered unwittingly and permit the exercise of a measure of control over the actions of the subject.”")

extra(28, """Who were the people named in those boxes? Turner refused to say in public. He told the Senate he had a moral
obligation to protect researchers and institutions from unjustified embarrassment, and a legal obligation under the
Privacy Act not to disclose the names of individual researchers without their consent. Most of the people and
institutions involved, he said, were not aware of Agency sponsorship, and those who cooperated knowingly should be
assumed to have acted in good faith, believing they were helping their government. He gave all the names to the
committees on a classified basis. Senator Kennedy saw it differently. These institutions and individuals, he said,
have a right to know who they are, and how and when they were used. Many distinguished researchers, some of the most
outstanding members of the scientific community, now really do not know whether they were involved or not. Kennedy
put the number of universities and institutions involved at eighty six.""",
    [pg(10, 'low'), pg(11, 'top'), pg(6, 'top'), pg(6, 'mid')], chapter="Names on a Classified Basis",
    quote="“These institutes, these individuals, have a right to know who they are and how and when they were used.” — Sen. Edward Kennedy")

extra(33, """Let us put the whole timeline together, as the documents tell it. Nineteen forty seven: the Navy's Project
Chatter begins testing truth drugs. Nineteen fifty: the C I A approves Project Bluebird. Nineteen fifty one: Bluebird
becomes Artichoke. January nineteen fifty three: Harold Blauer dies in an Army sponsored mescaline test. April
thirteenth, nineteen fifty three: Allen Dulles approves M K Ultra. November nineteen fifty three: L S D in the
Cointreau at Deep Creek Lake, and the death of Frank Olson. Nineteen fifty five, by the Rockefeller Commission's
account: testing on unsuspecting people begins on the West Coast. Nineteen fifty seven: the Inspector General counts
six operational drugs and thirty three subjects. Nineteen sixty one: testing spreads to the East Coast. Nineteen sixty
three: John Vance of the Inspector General's staff finds the program, and the unwitting testing is suspended. Nineteen
sixty four: M K Ultra ends, by Turner's account. Nineteen sixty seven: all projects with behavior influencing drugs are
terminated. January nineteen seventy three: the files are destroyed. Nineteen seventy five: the Rockefeller Commission
and the Church Committee. And nineteen seventy seven: seven forgotten boxes, and a Senate hearing.""",
    [pg(69, 'mid'), pg(72, 'top'), pg(79, 'low'), pg(83, 'top'), pg(7, 'low')], chapter="The Timeline",
    quote="1947 CHATTER • 1950 BLUEBIRD • 1951 ARTICHOKE • 1953 MKULTRA • 1963 IG REPORT • 1973 FILES DESTROYED • 1977 SEVEN BOXES")

S2 = []
for i, s in enumerate(S):
    S2.append(s); S2.extend(EXTRA.get(i, []))
S[:] = S2

spec = {
    'out': D + '/mkultra_long.mp4', 'workdir': D + '/work', 'title': 'PROJECT MKULTRA',
    'subtitle': "THE CIA'S SECRET MIND-CONTROL PROGRAM", 'title_bg': f'{H}/p72-072.png', 'title_after': 1,
    'intro_chapter': 'The Cointreau at Deep Creek Lake',
    'voice': {'model': '/home/claude/odd/voice/en_US-libritts-high.onnx', 'length_scale': 1.08},
    'music': ['/home/claude/long/music/loc-jukebox-301205-lohengrin-prelude.mp3',
              '/home/claude/long/music/loc-jukebox-121490-tannh-user-overture.mp3',
              '/home/claude/long/music/loc-jukebox-130495-marche-slave.mp3'],
    'segments': S,
    'endcard': 'SUBSCRIBE FOR MORE\\NDECLASSIFIED FILES\\N{\\c&H3030E0&}COMMENT BELOW!',
    'shorts': [{
        'out': D + '/mkultra_short.mp4',
        'hook': 'THE CIA SPIKED\\NTHEIR OWN DRINKS\\N{\\c&H3030E0&}WITH LSD',
        'segments': [
            {'text': "November nineteen fifty three. Ten scientists at a cabin in Maryland. After dinner, a bottle of Cointreau.",
             'cap': "November 1953. Ten scientists at a cabin in Maryland. After dinner, a bottle of Cointreau.",
             'shots': [pg(77, 'mid')]},
            {'text': "Twenty minutes later, a C I A chemist tells them the liqueur was laced with L S D. It was part of Project M K Ultra.",
             'cap': "Twenty minutes later, a CIA chemist tells them the liqueur was laced with LSD. It was part of Project MKUltra.",
             'shots': [pg(78, 'top')]},
            {'text': "Nine days later, one of them, Frank Olson, fell from the tenth floor of a New York hotel. His family was not told why.",
             'cap': "Nine days later, one of them, Frank Olson, fell from the tenth floor of a New York hotel. His family was not told why.",
             'shots': [pg(79, 'low')]},
            {'text': "And the secret L S D testing on unwitting Americans went on for ten more years. Full documentary on our channel.",
             'cap': "And the secret LSD testing on unwitting Americans went on for ten more years. Full documentary on our channel.",
             'shots': [pg(82, 'mid'), pg(1)]},
        ]}],
}
json.dump(spec, open(D + '/mkultra.json', 'w'), indent=1, ensure_ascii=False)
print(len(S), 'segments', sum(len(s['text'].split()) for s in S), 'words')
