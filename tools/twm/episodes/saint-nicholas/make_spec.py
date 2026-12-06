"""Builds saint-nicholas.json (spec for build.py) from the script below."""
import json
I = '/home/claude/twm_work/saint-nicholas/img/'; C = '/home/claude/backyard/tools/twm/clips/'; O = '/home/claude/backyard/tools/twm/out/'
def im(n, box=None): return {'img': I + n + '.jpg', **({'box': box} if box else {})}
def cl(n, ss=0): return {'clip': C + n + '.mp4', 'ss': ss}

SEG = [
 (None, "On the sixth of December, children in much of Europe wake up to find their shoes filled with sweets. In America, they wait until Christmas Eve, for a man in a red suit who comes down the chimney. Both are waiting for the same person. Not a cartoon, but a real man: a Greek-speaking bishop who lived seventeen hundred years ago, on the coast of what is now Turkey. His bones were stolen by sailors, his name crossed an ocean, and a New York poem gave him eight reindeer. This is the true story of Saint Nicholas. And while his story unfolded, the rest of the world was busy with stories just as strange.",
  [im('cma_bari1472', [0, 0, 1136, 1300]), im('nast_merry1881'), im('icon_1910'), im('cma_presents1858'), cl('sn_journey', 0)]),
 ('A boy from Patara', "Nicholas was born, tradition says, around two hundred seventy AD, in Patara, a busy port in the Roman province of Lycia. We have to be honest from the start: no letter or sermon by Nicholas survives, and no writer of his own lifetime mentions him. Almost everything we know comes from lives of the saint written centuries later. What they agree on is simple. His parents were wealthy Christians, they died when he was young, and he gave his inheritance away.",
  [cl('sn_lycia', 0), im('cma_hours1510'), im('cma_bari1472')]),
 ('The bishop of Myra', "He became bishop of Myra, a Lycian town a few miles from the sea, whose ruins still stand near the modern Turkish town of Demre. These were dangerous years to be a Christian leader. Under the emperor Diocletian, churches were destroyed and clergy were thrown into prison, and later tradition says Nicholas was one of them. Then, in three hundred thirteen, Christianity was made legal across the empire, and the prisoners walked free.",
  [im('aic_bishop'), im('cma_charles'), im('aic_callot')]),
 ('Three bags of gold', "The most famous story about him is about a dowry. A man in Myra had lost his fortune, and he had three daughters. Without a dowry, the girls could not marry, and their future looked grim. One night, Nicholas crept up to the house and threw a bag of gold through the window. He did it again for the second daughter. The third time, the father stayed awake, ran out, and caught him. Nicholas begged him to tell no one. A secret gift, given at night, to people in need. Remember that, because it is the seed of everything that came later.",
  [cl('sn_daughters', 0), im('cma_isabella'), cl('sn_daughters', 12)]),
 ('Storms and sailors', "Other stories made him the protector of sailors. In one, a ship caught in a storm was saved when the crew prayed to Nicholas, and the sea went calm. In another, one of the oldest of all, he saved three innocent army officers from execution. There is even a much later legend that he slapped a heretic at the great Council of Nicaea, in three hundred twenty-five. It makes a great story, but it appears only centuries later. Sailors carried his fame from port to port, and thousands of churches across Europe would bear his name.",
  [im('aic_port'), cl('sn_legends', 0), cl('sn_legends', 10), im('cma_sixsaints')]),
 ('The sixth of December', "Nicholas died in Myra on the sixth of December, around three hundred forty-three. That is why his feast day falls on December sixth. He was buried in his church, and his tomb became a place of pilgrimage. Pilgrims said a sweet-smelling liquid seeped from his bones. For more than seven centuries, the bishop rested by the sea. Then the world around him changed.",
  [cl('sn_death', 0), im('icon_1910'), cl('sn_lycia', 7)]),
 ('The great relic heist', "After the Byzantine defeat at Manzikert in ten seventy-one, Turkish forces overran much of Anatolia. In the spring of ten eighty-seven, three ships sailed from Bari, in southern Italy. On board were sailors, merchants and priests, sixty men or more. They landed near Myra, marched to the church, and found only a few monks guarding the tomb. The men from Bari demanded the saint. The monks refused. So the sailors broke open the tomb, gathered up the bones, and ran for their ships. The Venetians, it was said, had been planning the very same raid. Bari got there first.",
  [cl('sn_heist', 0), cl('sn_heistcards', 0), cl('sn_heistcards', 8), im('aic_port')]),
 ('Bari', "On the ninth of May, ten eighty-seven, the ships sailed into Bari to a hero's welcome. The city began building a great basilica for its new patron, and in ten eighty-nine, Pope Urban the Second placed the relics in its crypt. To this day, Catholic and Orthodox pilgrims pray side by side at his tomb in Bari. A few years later, Venetian sailors went to Myra anyway, and took the fragments the men of Bari had left behind.",
  [cl('sn_heistcards', 12), im('bari'), im('cma_bari1472', [0, 0, 1136, 1500])]),
 ('Meanwhile…', "So that was the spring of ten eighty-seven, in Bari. Now let's spin the globe and see what else the world was doing in that very same year.",
  [cl('sn_globe_intro', 0)]),
 ('Meanwhile in Normandy', "In northern France, the most powerful man in Western Europe was at war. William the Conqueror, King of England since ten sixty-six, was fighting the King of France. In the summer of ten eighty-seven, his army burned the town of Mantes. Riding through the ruins, William was badly injured, perhaps when his horse stumbled and threw him against his saddle. He died near Rouen on the ninth of September. His funeral, at Caen, was a disaster. According to the monk Orderic Vitalis, the body was too big for the stone coffin, and when the attendants forced it in, it burst. The smell drove the mourners out of the church. The conqueror of England died, and a saint's bones were stolen, in the very same year.",
  [cl('sn_globe_normandy', 0), im('bayeux_dux'), im('bayeux_william'), cl('sn_william', 0), cl('sn_william', 12), im('cma_caen')]),
 ('Meanwhile in North Africa', "And that same summer, other Italian sailors were making history. A great fleet from Pisa and Genoa, hundreds of ships according to the chroniclers, crossed to Mahdia, on the coast of modern Tunisia, the capital of the Zirid ruler Tamim. In August, they stormed the city and burned its fleet, and Tamim paid them a huge sum to leave. The Pisans spent part of it on their cathedral, and on a new church for Saint Sixtus, because the attack fell on his feast day, the sixth of August. The Italian port cities were becoming the masters of the Mediterranean, and they would take what they wanted, even the bones of a saint.",
  [cl('sn_globe_mahdia', 0), cl('sn_mahdia', 0), cl('sn_mahdia', 8), cl('sn_mahdia', 12), im('aic_port')]),
 ('Gifts in the night', "Back in Europe, the fame of Nicholas only grew. The secret gift to the three daughters became a custom. By the late Middle Ages, in many places, children received small gifts on the eve of his feast, and in some churches a schoolboy was made a boy bishop for the day. Then came the Reformation. Martin Luther had no use for the cult of saints, and in much of Protestant Germany the bringer of gifts became the Christ Child instead, arriving at Christmas.",
  [im('cma_hours1510'), im('aic_callot'), im('cma_tree1858')]),
 ('Sinterklaas', "But in the Netherlands, Nicholas refused to leave. As Sinterklaas, he still arrives every November, by steamboat, from Spain, as the story goes, in his red bishop's robes, with his tall mitre and his staff. On the evening of December fifth, Dutch children find their presents. Dutch settlers founded New Amsterdam, the town that became New York, and historians still argue about how much of Sinterklaas made the trip with them. But two centuries later, New Yorkers were about to give the old saint a brand new life.",
  [cl('sn_names', 0), cl('sn_names', 5), cl('sn_journey', 5)]),
 ('New York invents Santa', "In eighteen oh nine, the writer Washington Irving published a comic history of New York, in which Saint Nicholas rides over the treetops in a wagon, bringing presents to children. In eighteen twenty-one, a little New York booklet showed Old Santeclaus in a sleigh pulled by a single reindeer, on Christmas Eve. Then, on the twenty-third of December, eighteen twenty-three, a newspaper in Troy, New York, printed an anonymous poem, called A Visit from St. Nicholas. You know it as The Night Before Christmas. In it, the saint becomes a jolly, plump old elf, who lands on the roof in a miniature sleigh, pulled by eight tiny reindeer, and comes down the chimney. The poem was later claimed by the scholar Clement Clarke Moore, though some argue it was written by a man named Henry Livingston.",
  [cl('sn_poem', 0), cl('sn_poem', 4), im('sleigh'), cl('sn_poem', 10), im('xmas_eve'), im('sugarplums')]),
 ('Thomas Nast draws him', "The face came next. In January eighteen sixty-three, in the middle of the Civil War, the cartoonist Thomas Nast drew Santa Claus visiting Union soldiers in camp, for Harper's Weekly. For more than twenty years, Nast kept drawing him: a round, bearded man with a pipe, busy in his workshop, reading letters from children, and living at the North Pole. By the time advertisers painted him in red and white in the twentieth century, Santa was already the man we know.",
  [im('nast_camp'), im('nast_works'), im('merry_1889'), im('nast_merry1881')]),
 ('Is it really him?', "And the bishop himself? In twenty seventeen, scientists at the University of Oxford radiocarbon dated a small fragment of pelvis bone, kept in a church in Illinois and said to belong to Saint Nicholas. It came from the fourth century, the very time he lived. That does not prove it is his. But it means the relic could be genuine. Meanwhile, his bones still lie under the altar in Bari, and every May the city celebrates the day the sailors brought him home.",
  [cl('sn_bone', 0), cl('sn_bone', 8), im('bari')]),
 ('History happens all at once', "So the next time you hang a stocking, remember: Santa Claus was a bishop from Roman Turkey, carried to Italy by sailors in the same year William the Conqueror died, and turned into a sleigh driver by New York poets. History happens all at once. If you enjoyed this, subscribe to The World Meanwhile. We have a new Christmas story every day this December. And tell me in the comments: in your family, does the gift-bringer come on December sixth, on Christmas Eve, or on another day?",
  [im('cma_presents1858'), im('nast_merry1881'), im('icon_1910')]),
]

SHORTS = [
 ('short_heist', 'THEY STOLE SANTA', [
   ("In the spring of ten eighty-seven, three ships from Bari, in southern Italy, landed near Myra, in what is now Turkey. Their target: the bones of Saint Nicholas, the real Santa Claus.", [cl('sn_heist', 3), im('cma_bari1472', [0, 0, 1136, 1300])]),
   ("A few monks guarded his tomb. They refused to hand him over. So the sailors broke open the tomb, gathered up the bones, and ran for their ships. Venetian sailors had planned the very same raid. The men of Bari simply got there first.", [cl('sn_heistcards', 4), cl('sn_heistcards', 8)]),
   ("On the ninth of May they sailed into Bari as heroes. The bones are still there today. Yes, Santa Claus was stolen. Follow for more.", [cl('sn_heistcards', 12), im('bari')])]),
 ('short_william', 'MEANWHILE IN 1087…', [
   ("In ten eighty-seven, Italian sailors stole the bones of Saint Nicholas, the real Santa Claus. But that same year, in France, the most powerful king in Europe met a very strange end.", [im('cma_bari1472', [0, 0, 1136, 1300]), cl('sn_globe_normandy', 6)]),
   ("William the Conqueror, King of England, was badly hurt while his army burned the town of Mantes. His horse, it was said, stumbled in the burning ruins and threw him against his saddle. He died on the ninth of September.", [im('bayeux_dux'), im('bayeux_william')]),
   ("At his funeral, the body would not fit in the stone coffin. When they forced it in, it burst. History happens all at once. Follow for more.", [cl('sn_william', 8), cl('sn_william', 12)])]),
 ('short_reindeer', 'HOW SANTA GOT REINDEER', [
   ("Saint Nicholas was a bishop in Roman Turkey. So how did he end up with a sleigh and eight reindeer?", [im('icon_1910'), im('sleigh')]),
   ("In eighteen twenty-one, a New York booklet showed Old Santeclaus with one reindeer. Then, on the twenty-third of December, eighteen twenty-three, a newspaper in Troy, New York, printed A Visit from St. Nicholas.", [im('sugarplums'), cl('sn_poem', 8)]),
   ("In the poem, the saint becomes a jolly, plump old elf. Eight tiny reindeer, a sleigh on the roof, and a trip down the chimney. One poem gave Christmas its Santa. Follow for more.", [im('xmas_eve'), im('nast_merry1881')])]),
]

M = '/home/claude/long/music/'
spec = {
 'out': O + 'saint-nicholas_long.mp4', 'workdir': '/home/claude/backyard/tools/twm/work_sn',
 'title': 'THE REAL SAINT NICHOLAS', 'subtitle': 'How a bishop became Santa · AD 270–1823', 'title_bg': I + 'cma_presents1858.jpg',
 'title_after': 1, 'intro_chapter': 'The man behind Santa',
 'voice': {'gtts': 'en-US-Chirp3-HD-Charon', 'rate': 1.0},
 'music': [M + 'loc-jukebox-647545-christmas-fantasy.mp3', M + 'loc-jukebox-132080-yule-tide-a-christmas-fantasia.mp3',
           M + 'loc-jukebox-654944-christmas-melodies.mp3', M + 'loc-jukebox-422532-silver-sleigh-bells-march.mp3'],
 'endcard': 'SUBSCRIBE · THE WORLD MEANWHILE',
 'segments': [dict(text=t, shots=s, **({'chapter': c} if c else {})) for c, t, s in SEG],
 'shorts': [{'out': O + n + '.mp4', 'hook': h, 'segments': [{'text': t, 'shots': s} for t, s in segs]} for n, h, segs in SHORTS],
}
json.dump(spec, open('/home/claude/backyard/tools/twm/episodes/saint-nicholas/saint-nicholas.json', 'w'), indent=1)
print('words long:', sum(len(t.split()) for _, t, _ in SEG), '| shorts:', [sum(len(t.split()) for t, _ in s) for _, _, s in SHORTS])
