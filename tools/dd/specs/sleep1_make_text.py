import json
P = []
def seg(id, text, chapter=None):
    P.append({'id': id, 'text': ' '.join(text.split()), 'chapter': chapter})

# INTRO
seg('in00', """Settle in. Dim the lights, pull the blanket a little higher, and let the old files do the talking for a while.
Tonight we open four declassified stories from the Cold War, told slowly and quietly, from the documents themselves.
First, Project M K Ultra, the C I A's long search for a way to control the human mind.
Then Project Azorian, the secret attempt to lift a lost Soviet submarine from three miles beneath the Pacific.
After that, a quieter tale from the top of the world: two men dropped onto an abandoned Soviet ice station, and plucked back into the sky.
And finally, the night the C I A invented a Hollywood movie that was never meant to be made, to bring six Americans home from Tehran.
There is nothing you need to remember. If you drift off along the way, the files will still be here tomorrow.""", "Settle In")

seg('in01', """The first file. Project M K Ultra.""")

# BRIDGES
seg('br12', """That was the story of M K Ultra, as the surviving pages tell it. Take a slow breath.
The second file takes us far from the laboratories of Maryland, out to the open Pacific Ocean, and down, more than three miles, into the dark.
The second file. Project Azorian.""", "Project Azorian")

seg('br23', """That was Project Azorian. The ship went home, the black lines stayed on the pages, and the ocean kept the rest of its secret.
Now let us travel north, to the frozen Arctic Ocean, where the ice drifts slowly in great circles, and where, in the spring of nineteen sixty two, an empty Soviet camp was waiting.
The third file. Project Coldfeet.""", "Project Coldfeet")

# PART 3 — COLDFEET (source: W. M. Leary, "Robert Fulton's Skyhook and Operation Coldfeet", Studies in Intelligence 38/5, 1995)
seg('cf00', """This story comes from an article in Studies in Intelligence, the C I A's own journal, written by William Leary in nineteen ninety five.
It begins with an old problem of the spy trade. During the Second World War, getting an agent into enemy territory was not so difficult. There were parachutes.
Thousands of people dropped into occupied Europe through the so called Joe holes in the floors of British and American bombers.
Getting someone out again was another matter. Usually it meant a long and dangerous walk across hostile country. Sometimes a light plane, like the British Lysander, could land at night on a makeshift strip.
But there was no easy way to lift a person straight off the ground and carry them away.""")
seg('cf01', """One idea came from the mail. In the nineteen twenties, an inventor named Lytle Brown had designed a way for airplanes to pick up mail bags without landing.
All American Aviation perfected it. Two steel poles stood fifty four feet apart, with a line strung between them.
An airplane came in on a gentle glide, a mechanic let out a steel cable with a four fingered grapple on the end, the grapple caught the line, and the bag was winched aboard.
In nineteen forty three, the Army Air Forces tested it for rescuing airmen. The first instruments recorded more than seventeen g's, far too much for a human body.
After changes to the line and the harness, the force came down to about seven.""", "The Mail Hook")
seg('cf02', """On the fifth of September, nineteen forty three, a paratrooper, Lieutenant Alex Doster, volunteered for the first human pickup.
A Stinson airplane caught the line at about a hundred and twenty five miles an hour. Doster was jerked straight up off the ground, then flew out behind the aircraft. In less than three minutes he was inside.
During the Korean War, the C I A became interested. In nineteen fifty two it was trying to build a resistance network in Manchuria, and it needed a way to bring people out.
On the twenty ninth of November, nineteen fifty two, a C I A airplane flew in to pick up members of a team. The team had been betrayed by a double agent. The plane was shot down, and two C I A officers, John Downey and Richard Fecteau, were captured.
Fecteau was not released until December nineteen seventy one. Downey was freed in March nineteen seventy three. The need for a better way out was very real.""")
seg('cf03', """Enter a remarkable inventor. Robert Edison Fulton Junior was born in nineteen oh nine, in the New York area, where his father was president of the Mack Truck Company.
He studied at Harvard, then architecture in Vienna. In nineteen thirty two he set off on a motorcycle journey of seventeen months, through thirty two countries, about forty thousand miles.
He took photographs for Pan American Airways as it built its routes across the Pacific.
During the Second World War he invented a gunnery trainer that used film to simulate air combat, and the Navy ordered five hundred of them.
After the war, he spent years building a flying automobile, which he called the Airphibian. He built eight versions, and was about ninety percent finished when the money ran out.""", "A Remarkable Inventor")
seg('cf04', """While he was testing his flying car, Fulton often wondered what would happen if he were forced down somewhere no one could reach.
A helicopter had only a short range. The mail hook system, he thought, was not the answer.
In nineteen fifty he began experimenting with a weather balloon, a nylon line, and weights of ten or fifteen pounds.
When at last it worked, he had his son film it, and he took the film to an old acquaintance, Admiral Luis de Florez, who had become the first director of technical research at the C I A.
De Florez thought the military should handle it, and put him in touch with the Office of Naval Research, which gave Fulton a contract.""")
seg('cf05', """For years, Fulton flew over the desert near El Centro, California, in a Navy patrol plane, picking up heavier and heavier loads until the line began to snap.
A braided nylon line, with a strength of four thousand pounds, solved that.
By nineteen fifty eight the system had its final shape. A package dropped from an airplane held everything the person on the ground would need: a harness, five hundred feet of nylon line, and a bottle of helium to fill a balloon shaped like a small airship.
The balloon carried the line straight up. The pickup airplane wore two long steel horns on its nose, thirty feet long, spread in a V.
The pilot flew into the line, aiming at a bright marker at the four hundred and twenty five foot level. The line slid into the V, a spring loaded lock caught it, the balloon floated free, and the crew winched in whatever hung below.
It came to be called Skyhook.""", "Skyhook")
seg('cf06', """Before trying it with a person, Fulton used instrumented dummies. Then he used a pig, because a pig's nervous system is close to a human's.
The pig left the ground, began to spin as it flew through the air at a hundred and twenty five miles an hour, and arrived on board unharmed, but rather confused.
Once it recovered, the article says, it attacked the crew.
The first human pickup came on the twelfth of August, nineteen fifty eight. Staff Sergeant Levi Woods of the Marine Corps was lifted into the sky and winched aboard.
The first jolt, one man said, was like a kick in the pants. Then the passenger rose gently to about a hundred feet, and streamed out behind the plane, arms and legs spread to keep steady, until he was pulled inside. It took about six minutes.""")
seg('cf07', """In August nineteen sixty, the Navy took a Skyhook plane to Point Barrow, Alaska, at the top of the continent.
With Fulton aboard, it picked up mail from a floating ice island, collected mastodon tusks from an archaeological camp on the tundra, and lifted geological samples from a lake camp.
It even dropped a rescue package near an icebreaker. The ship's boat brought it on deck, the crew inflated the balloon, and the package was snatched away.
Everything was ready for a real mission. It came from the ice.""")
seg('cf08', """In May nineteen sixty one, a Navy aircraft surveying the Arctic Ocean spotted an abandoned Soviet drifting station.
A few days later the Soviets announced that they had left Station North Pole Nine, because the ice runway that supplied it had cracked.
The Office of Naval Research was very interested. The year before, it had placed a listening network on an American drift station to follow Soviet submarines under the ice.
It assumed the Soviets were doing the same to track American submarines, but it had no direct proof. It also simply wanted to see how the Soviets lived and worked on the ice.
The station was too deep in the pack for an icebreaker and too far for a helicopter. But not too far for Skyhook. Captain John Cadwalader, who would command the operation, called it a wonderful opportunity.""", "North Pole Station")
seg('cf09', """Two men were chosen to go. Major James Smith of the Air Force was an experienced paratrooper and a Russian linguist, who had already lived on American drift stations.
Lieutenant Leonard LeSchack of the Navy reserve was a former Antarctic geophysicist, who had set up the American listening system on the ice island T three. He had never jumped from an airplane, so he went quickly through the parachute course at Lakehurst.
Through the summer, the two men practiced with the Skyhook gear in Maryland.
But at the top of the Navy, skeptics argued that the plan would never work, and would probably cost the two men their lives. Approval came only in late September.
Then the equipment failed in the cold chamber, a support aircraft fell through, and all the while the station drifted farther and farther away. The winter dragged on without a solution, Cadwalader wrote.""")
seg('cf10', """In March nineteen sixty two came unexpected news. The Soviets had left another station, North Pole Eight, in a hurry, after a pressure ridge destroyed its ice runway.
It was newer, and easier to reach. In mid April the team flew north to Resolute Bay, in Canada, and began to search.
For days, a large transport plane flew patterns over the ice, ten miles apart, then five miles apart. It found an old abandoned American station. It did not find North Pole Eight.
With flying time running out and the weather turning, the search was called off.
Then, on the fourth of May, the monthly ice patrol flight spotted the station, far to the east of where it should have been. And the Navy's money for the project had run out.""", "The Search")
seg('cf11', """Here the C I A steps in. Since the fall of nineteen sixty one, Fulton had been working with the Agency.
A C I A owned company in Arizona, Intermountain Aviation, had fitted an old B seventeen bomber with the Skyhook gear, and its pilots, Connie Seigrist and Douglas Price, had flown practice mission after practice mission.
The head of the company, Garfield Thorsrud, liked the idea. The Defense Intelligence Agency found thirty thousand dollars, and Operation Coldfeet was alive again.
On the twenty sixth of May, the B seventeen and a support plane reached Point Barrow, Alaska. The next day, with a veteran polar navigator aboard, the bomber went looking.
They flew north for almost four hours, then searched low over the ice. Seigrist remembered a forbidding dusky grey, the most desolate and uninviting place he had ever seen. They came home after more than thirteen hours, with nothing.""", "Coldfeet")
seg('cf12', """On the twenty eighth of May, with help from a Navy patrol plane, they found it. The B seventeen circled the empty station.
Streamers were dropped to read the wind. Then Major Smith went out through the Joe hole in the floor, and LeSchack followed him.
Supplies came down after them. Smith's voice came up over a small hand held radio. All was well. The bomber turned for home.
The plan gave the two men seventy two hours to explore the Soviet base. Meanwhile, at Point Barrow, mechanics fitted the long horns to the nose of the B seventeen, and the pilots made a practice pickup in front of the Arctic Research Laboratory.""")
seg('cf13', """On the thirty first of May they went back for the men. The B seventeen carried its whole crew, a jumpmaster, a winch operator, a man in the nose and a man in the tail, and three observers: Cadwalader, Thorsrud, and Robert Fulton himself.
But the weather had changed. Warmer air over the ice had raised a thick fog, and the station could not be found. On the first of June, another search, and again nothing.
On the second of June, the Navy patrol plane took off two and a half hours ahead of the bomber. With its better navigation equipment it found the station quickly, and guided the B seventeen in by radio.""")
seg('cf14', """Conditions were marginal. The ice was grey, and there was no clear horizon. The wind blew at thirty knots, near the limit of what Skyhook could handle.
First went the cargo: about a hundred and fifty pounds of exposed film, documents, and equipment samples. The two men held on to the canvas bag so it would not blow away.
As Seigrist lined up, the horizon vanished. He said later that it felt like flying in a void. But the orange marker on the line gave him just enough to keep his wings level. He flew into the line, made good contact, and the cargo came aboard.""", "Up, Up and Away")
seg('cf15', """Then Price took the controls for LeSchack. The wind was stronger now. As the balloon rose, LeSchack was torn from Smith's grip, fell forward on his stomach, and was dragged across the ice for about three hundred feet, until a block of ice stopped him.
He was still lying there catching his breath when Price hooked the line. Smith watched him rise slowly into the air and disappear into the overcast. He was flying backwards, but he managed to turn himself around before he was hauled aboard.
Last was Smith himself. He held on to a tractor while his balloon filled, and still he was dragged, until he caught a crack in the ice with his heels.
The line struck the far end of the left horn. It just hung there, Seigrist remembered, for what felt like an eternity. Then it slid slowly down into the catch. The crew clamped it, released it, secured it, and winched Smith in.
He was welcomed by Fulton, Cadwalader and Thorsrud, and handed a drink of what the article calls medicinal Scotch.""")
seg('cf16', """What had they found? Cadwalader reported intelligence of very great value. The Soviet station had been built to run silently for long periods, which confirmed how much the Soviets cared about listening under the ice.
The papers and equipment also showed that Soviet research in polar weather and oceanography was ahead of American work.
The Chief of Naval Research wrote that the pickups had been made in stronger winds and lower visibility than ever tried before, without a hitch, and in the best time yet, six and a half minutes.
Later, helicopters that could refuel in the air took over much of Skyhook's work. But the article ends by saying that Fulton's Skyhook probably found its way into other secret operations after Coldfeet, operations that remain, in its words, shrouded in secrecy.""", "Very Great Value")

seg('br34', """That was Project Coldfeet. Somewhere in the Arctic, the empty Soviet huts drifted on, until the ice took them.
Our last file is warmer, and stranger. It begins in a Hollywood office, with a script nobody was ever meant to film.
The fourth file. The Canadian Caper.""", "The Canadian Caper")

# PART 4 — ARGO (source: Antonio J. Mendez, "CIA Goes Hollywood: A Classic Case of Deception", Studies in Intelligence, 1999/2000; C05460669, released 2020)
seg('ar00', """This last story is told by the man who led it. Antonio Mendez was a C I A officer in the Office of Technical Service, the part of the Agency that makes disguises, false documents and cover stories.
Years later he wrote it down for the C I A's journal, Studies in Intelligence. The copy we have was approved for release in twenty twenty.
He writes that the operation stayed a closely held secret until nineteen ninety seven, when the C I A decided to reveal it as part of its fiftieth anniversary.
In his trade, he says, readiness is everything. Sometimes people have to be brought out of a dangerous country at short notice, and someone has to make them believable.""")
seg('ar01', """On the fourth of November, nineteen seventy nine, militants took over the United States Embassy in Tehran. The crisis would last until January nineteen eighty one, when fifty three hostages were finally released.
But not everyone was captured. Six Americans from the embassy's consular section had slipped out a back door into the street while the militants broke in the front.
They found shelter with the Canadians. Two stayed at the home of Ambassador Kenneth Taylor. Four stayed at the home of his deputy, John Sheardown.
One of them, an agricultural attaché, Lee Schatz, first hid for a week in the Swedish Embassy. The Swedish flag, Mendez writes, was his blanket.""", "Six Houseguests")
seg('ar02', """On the eleventh of December, nineteen seventy nine, Mendez moved to a new job, chief of the branch that handled disguise and false documents worldwide. On his very first day, the six houseguests were on his desk.
He formed a small team. The problems were familiar, but these were six people with no training in intelligence. And a failure, he writes, would receive immediate worldwide attention. It would hurt the United States, the President, the C I A, and the hostages still inside the embassy.
The Canadians had a lot to lose as well, including their embassy in Tehran.
The team began with the airport. They had recently moved one agent out through Mehrabad, so they knew something of its controls, and they kept collecting information from officers traveling in and out of Iran.""")
seg('ar03', """The key detail was a form. On arrival, every traveler filled in a two sheet form. The white copy stayed with immigration. The yellow copy stayed with the traveler, to be handed in on the way out.
In theory, the two sheets were matched. In practice, few countries ever check. Earlier in nineteen seventy nine, Mendez writes, controls at Mehrabad had been so unprofessional that the forms were not even collected unless the traveler offered them.
Then there was the cover story. Which passports should the six carry? What would they claim to be? Should they leave together or one by one?
The C I A and the State Department each had strong opinions. The Canadians would have to be asked, too.""", "The Yellow Form")
seg('ar04', """Ordinary American passports would draw attention. Other foreign passports worried C I A managers, who feared that ordinary people could not hold up a foreign cover.
The technical team favored Canadian passports. But no one was sure Canada would bend its own passport laws.
Mendez and a documents specialist he calls Joe Missouri flew to Ottawa with passport photos and invented life stories for the six.
There they learned that the Canadian Parliament had already approved the use of Canadian passports for non citizens, for humanitarian reasons. The Americans asked for six spares as well. They also asked for two more for the C I A escorts. To those two, Canada said no.""", "Ottawa")
seg('ar05', """At the meeting, a Canadian official thought one of the proposed false names sounded wrong for a traveler in Iran. Mendez simply chose another name on the spot, and signed it, in a matching hand, beside a fresh set of passport photos.
It was mostly showmanship, he admits, but it helped show the Canadians they were dealing with experts.
Then came the question of a cover story. Usually, Mendez writes, a cover should be dull, so dull that no one bothers to look twice. This time he wanted the opposite: a cover so exotic that no one would ever imagine it was being used for an operation.
The idea had come to him the night before, at home in Maryland, while he was packing.""")
seg('ar06', """Mendez had worked for years with consultants from show business. One of them was an award winning makeup expert he calls Jerome Calloway.
From his hotel in Ottawa, Mendez telephoned him and asked one question: how many people would go on an advance trip to scout a location for a film?
About eight, came the answer. A production manager, a cameraman, an art director, a transportation manager, a script consultant, an associate producer, a business manager, and a director.
Film crews, after all, really do travel the world looking for the right street or the right hillside. And they are made up of people from everywhere. A Canadian film crew would not surprise anyone.""", "A Hollywood Idea")
seg('ar07', """Two other cover ideas were on the table. The Canadians suggested a group of food economists touring the developing world. The State Department suggested unemployed teachers looking for work at international schools. Mendez was not very excited about that one.
Back in Washington, the film idea was not dismissed. Mendez notes it might even help a later military rescue: a film crew building a set near Tehran could, in theory, bring in a team disguised as set builders and cameramen.
Over the next week he commuted between Ottawa and Washington, every message flagged Flash, the C I A's highest priority.""")
seg('ar08', """One weekend, he flew to California with ten thousand dollars in cash, the first of several deliveries to set up a film company.
On the old Columbia studio lot in Hollywood, in offices that had just been used by Michael Douglas for the production of The China Syndrome, a new company was born in four days, a weekend included. It was called Studio Six Productions.
Telephones that normally took weeks to install were working by the fourth day, down to the paper clips.
Full page advertisements went into Variety and The Hollywood Reporter. Reporters started asking who was behind it. Hollywood, Mendez writes, was an ideal place to create and dismantle a major cover company overnight.""", "Studio Six")
seg('ar09', """Now the company needed a film. Star Wars had been a huge success, and science fiction was everywhere.
Sitting at Jerome's kitchen table, they decided they wanted something with science fiction, Middle Eastern settings and mythology. Jerome pulled out a script that had been sent to him, based on an award winning novel, with set concepts drawn by a famous comic strip artist.
No uninitiated person, Mendez says, could follow its complicated story, which suited them perfectly.
They needed a title. Jerome remembered an old joke whose punch line used the word Argo. It had become a private rallying cry for the disguise team, a way to break the tension on long nights.
He looked it up. In mythology, the Argo was the ship that carried Jason and the Argonauts to rescue the Golden Fleece from a dragon in a sacred garden. Perfect, Mendez writes. It described the situation exactly.""", "Argo")
seg('ar10', """Mendez designed a logo. The advertisements announced: Studio Six Productions presents Argo, a cosmic conflagration, from a story by Teresa Harris.
Teresa Harris did not exist. It was the false name of the script consultant, a role that would be played by one of the six waiting in Tehran.
Back in Washington, the team built a portfolio for the production manager, and typed résumés for every member of the film crew, which doubled as briefing papers each of the six could carry in plain sight.
In the end there were twelve Canadian passports and twelve American ones, so that there would be spares of everything. There were maple leaf pins and maple leaf luggage stickers, and airline tickets for an around the world trip.""")
seg('ar11', """The Canadian diplomatic bag turned out to be the size of a pillowcase. Some of the disguise materials had to be left behind.
The Canadians were growing impatient. They had made every concession quickly, and Washington still had not given its final approval.
Mendez sat down in Ottawa and wrote a long cable describing exactly how the operation should be done. He was scolded for it when he returned to Washington, then told it was a fine piece of work. Within two days the plan was approved and the materials were on their way to Tehran.
There were worrying signs. A journalist in Washington had guessed that six Americans were still hiding, and agreed to keep quiet. And at Ambassador Taylor's home, an unknown caller asked for one of the houseguests by name.""", "The Pillowcase")
seg('ar12', """Mendez and a second officer, a specialist he calls Julio, who spoke Spanish, French and Arabic, would go in separately, a day apart, so that if one was stopped the other might still get through.
Julio got his Iranian visa in Geneva. Mendez went to the Iranian Embassy in Bonn, in a light disguise and a green turtleneck sweater he would wear for the rest of the operation.
He realized only inside that he had left the film portfolio in the car. He told the consular official that he had a business meeting at the Sheraton in Tehran, with associates arriving from Hong Kong. He had his visa in about fifteen minutes.
Then a message came: wait, the President wants to give final approval. Half an hour later came the answer. The President has just approved the Finding. You may proceed on your mission to Tehran. Good luck.""", "Green Light")
seg('ar13', """They arrived at Mehrabad at five in the morning on the twenty fifth of January, nineteen eighty. The yellow forms were still in use. Customs officers were mostly interested in Iranians leaving with gold or Persian rugs.
They checked into the Sheraton and went looking for the Canadian Embassy. Their map was wrong, and they found themselves at the Swedish Embassy instead, a short walk from the American compound where fifty three Americans were being held.
A polite young Iranian wrote down the right address in Farsi and put them in a taxi.
Ambassador Taylor was waiting upstairs, a tall, lean man in jeans, a plaid shirt and cowboy boots. Most of his staff had already quietly left. The rest planned to close the embassy and leave on Monday, right after the flight the houseguests would take.""", "Tehran")
seg('ar14', """That evening they met the six at Sheardown's house, a large home behind a high wall in a quiet suburb. Two young married couples, Joseph and Kathleen Stafford, and Mark and Cora Lijek. And two single men, Bob Anders, the head of the consular section, and Lee Schatz.
They had spent nearly three months there, cooking gourmet dinners and, Mendez writes, becoming masters of Scrabble.
He explained the three cover stories and the plan, then sent them into the dining room to decide. When he came in, they were still debating. He did a little sleight of hand with two sugar cubes, the trick he always used to show how deception overcomes obstacles.
The six decided to leave together, as the film crew of Studio Six.""", "Meeting the Six")
seg('ar15', """Saturday, the holy day, was spent at a table in the Canadian Embassy filling in passports, with Iranian visas copied from a recent Canadian example. Their story had them arriving from Hong Kong on a real flight that had landed at the same hour as Mendez and Julio, so the entry stamps in the two officers' own passports were perfect models.
The worst thing that can happen, Mendez writes, is to forge the signature of an immigration officer, and then find that same officer about to stamp you out. You have to know how these systems work.
Somewhere in the building, a Canadian security officer nicknamed Sledge was smashing the embassy's code machines with a twelve pound hammer.
On Sunday night the six appeared transformed. Bob Anders, distinguished and conservative, now wore a blow dried hairstyle, a silk shirt open at the chest, a gold medallion, and his coat over his shoulders like a cape.""", "Amateur Actors")
seg('ar16', """After a seven course dinner, a Canadian diplomat put on fatigues, boots and sunglasses and played a hostile interrogator, to test their stories under pressure.
A cable came from Ottawa approving the plan. Its last line read: See you later, exfiltrator.
Early on Monday, the twenty eighth of January, nineteen eighty, Mendez overslept. His watch alarm went off and he slept through it, until the telephone woke him at three.
At Mehrabad, the airport was quiet, and the officials were still sleepy. That was why they had chosen the seven thirty Swissair flight to Zurich.
The six arrived, with not quite enough luggage for a Hollywood crew on a world tour, but with maple leaf stickers everywhere.""", "Day of Departure")
seg('ar17', """At immigration, the officer could not have cared less. He stamped each of them out and collected the yellow forms. One of the forms floated off his counter onto the floor. When no one was looking, Mendez picked it up and slipped it among his papers. It was the form forged for Bob Anders.
Then the loudspeaker announced that the Swissair flight was delayed by a mechanical problem. For an hour they waited, making small talk, while guards questioned other travelers at random.
At last the flight was called. As they climbed the steps, Bob Anders punched Mendez in the arm and said, you arranged for everything, didn't you. He was pointing at the name painted on the nose of the airplane: Aargau, a region of Switzerland. It sounded just like Argo.
They waited until the plane had left Iranian airspace. Then they ordered Bloody Marys.""", "Argau")
seg('ar18', """In Zurich, some of the six knelt and kissed the ground. Mendez lent one of them his topcoat because it was chilly, and never got it back. It was government property, and he was scolded for it when he did his accounts. Just another trip, he writes. All part of the job.
A few days later the story broke in Montreal, as a Canadian rescue. Billboards across America said Thank You, Canada. Ambassador Taylor became a hero, and lived his cover, Mendez writes, all the way.
By the time Studio Six closed, a few weeks later, it had received twenty six scripts, including one from Steven Spielberg.
In March, Mendez showed President Carter some of the cover materials and told him the story of Argo and Aargau. Only in nineteen ninety seven did the public learn the C I A's part.""", "Thank You, Canada")

# OUTRO
seg('out0', """And that is where our files close for tonight. A mind control program buried in seven boxes. A submarine raised in secret from three miles down. Two men lifted from the Arctic ice by a balloon and a hook. And six people who walked out of Tehran pretending to make a film that never existed.
Every one of these stories stayed secret for years, and every one came out, slowly, one released page at a time.
If you are still awake, thank you for keeping me company. If you would like more quiet evenings with the files, you can subscribe to The Declassified Desk.
And if you like, tell me in the comments which of tonight's four stories you would want to hear about in full.
Rest well. The files will keep.""", "Files Closed")
json.dump(P, open('/home/claude/dd/b1/p34.json', 'w'), indent=0)
print(len(P), sum(len(x['text']) for x in P))
