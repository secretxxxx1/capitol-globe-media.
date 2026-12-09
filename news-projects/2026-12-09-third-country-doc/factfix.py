#!/usr/bin/env python3
"""Applies the independent fact-check fixes to build_story.py (exact string replacements)."""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_story.py")
s = open(P).read()
R = [
 ("a deportation flight left Texas with eight men on board", "a deportation flight left the United States with eight men on board"),
 ('dek="More than 25,000 people sent to countries not their own"', 'dek="More than 25,000 sent to countries not their own (court filings)"'),
 ("Today, that fight reached the Supreme Court. And the answer will decide how the United States treats more than twenty-five thousand people it has already sent to countries that are not their own, and everyone who comes next.",
  "Today, that fight reached the Supreme Court. The answer will shape a policy that, according to court filings, has already sent more than twenty-five thousand people to countries that are not their own, and decide what happens to everyone who comes next."),
 ("I've been dealing with these recalcitrant countries for years. These are the ones that you don't want in your community.\")",
  "I've been dealing with these recalcitrant countries for years.\")"),
 ("Days later, the United States began flying deportees to Panama.", "In mid-February, the United States also began flying deportees to Panama."),
 ("It never came close. On February twentieth,", "It never came close. On February twentieth,"),
 ("    say=\"Explaining why, the judge wrote. It is hard to imagine harm more irreparable.\")\n", "    say=\"__CUT__\")\n"),
 ('add(type="quote", text="These represent the true national security threats.", speaker="Todd Lyons", role="Acting ICE Director, May 2025", source="CBS News, PBS/AP",\n    say="Todd Lyons of ICE said. These represent the true national security threats.")',
  'add(type="quote", text="Uniquely barbaric monsters.", speaker="Tricia McLaughlin", role="DHS spokeswoman, May 2025", source="NPR",\n    say="Homeland Security called them, quote, uniquely barbaric monsters.")'),
 ('"points": ["\\"Absolutely absurd\\"", "A judge can\'t dictate foreign policy"]', '"points": ["\\"Absurd\\"", "A judge can\'t dictate foreign policy"]'),
 ("It is absolutely absurd for a district judge to try and dictate the foreign policy and national security of the United States.",
  "It is absurd for a district judge to try to dictate the foreign policy and national security of the United States of America."),
 ("The Associated Press reported they were held in a converted shipping container.", "According to an ICE court filing, they were held in a converted shipping container."),
 ("Homeland Security called the ruling a major win for the safety and security of the American people.",
  "Homeland Security later called it, quote, a win for the rule of law, safety and security of the American people."),
 ("NBC News first reported the memo, signed by Todd Lyons.", "The Washington Post first reported the memo, signed by Todd Lyons."),
 ('text="No process whatsoever."', 'text="Blatantly disregards the requirements required by statute, regulation, and the Constitution."'),
 ("Trina Realmuto, a lawyer for the immigrants, said it meant no process whatsoever. Homeland Security said the policy was simple. If countries won't take back their own citizens, other countries have agreed to take them. And with the courts out of the way, the deals began.",
  "Trina Realmuto, a lawyer for the immigrants, said the memo, quote, blatantly disregards the requirements required by statute, regulation, and the Constitution. Homeland Security answered, quote, if countries aren't receiving their own citizens, other countries have agreed that they would take them. And with the courts out of the way, the deals began."),
 ("In September, Ghana received fourteen West Africans, and later sent all of them on to their home countries.",
  "In September, Ghana received fourteen West Africans, and its government says all of them later left for their home countries."),
 ('text="West Africa has a protocol of free movement. Any West African is welcome in Ghana.", speaker="John Mahama", role="President of Ghana, Sept. 2025", source="AP"',
  'text="Any West African is free to come to Ghana.", speaker="John Mahama", role="President of Ghana, Sept. 2025", source="JoyNews / AP"'),
 ("Ghana's president, John Mahama, explained. West Africa has a protocol of free movement. Any West African is welcome in Ghana.",
  "Ghana's president, John Mahama, explained. Any West African is free to come to Ghana."),
 ("The government's own lawyer, James Percival, put it at more than twenty-five thousand.",
  "Homeland Security's top lawyer, general counsel James Percival, put it at twenty-five thousand."),
 ('{"label": "Mexico", "value": 20000, "highlight": True},\n        {"label": "All other countries", "value": 9000}],\n    source="Third Country Deportation Watch (approx.)"',
  '{"label": "Mexico", "value": 21000, "highlight": True},\n        {"label": "All other countries", "value": 8000}],\n    source="Third Country Deportation Watch via Reuters/AP (approx.)"'),
 ("By far the largest share, about twenty thousand people, went to Mexico. And the tracker counts more than ninety-five million dollars in U.S. payments to receiving countries.",
  "By far the largest share, nearly twenty-one thousand people, went to Mexico. And according to the AP, the United States has reportedly paid other countries about ninety-five million dollars."),
 ("Judge Murphy wrote that the government, quote, threw him on a bus to Mexico, where he had just been raped.",
  "A judge later ordered the government to help bring him back to the United States."),
 ("He says he was robbed at knifepoint there, and that he has no serious criminal record. He called the Supreme Court his only hope.",
  "He was flown there in handcuffs and chains. He ran a home improvement business in Pennsylvania and has no serious criminal record. He called the Supreme Court his only hope."),
 ("    say=\"Realmuto, the immigrants' lawyer, says many people learn where they're going far too late. Quote. They find out while they're on the plane or after they land.\")\n",
  "    say=\"__CUT__\")\n"),
 ("accused the administration of building a system that urges or coerces other countries to accept migrants who are not their citizens. The administration says the deals fix long-standing failures while respecting its humanitarian obligations.",
  "accused the administration of convincing other countries, through cash payments, political concessions and coercion, to take in people with no connection to them. The State Department defends the deals as part of the effort to end illegal immigration."),
 ("He found the policy unlawful under immigration law and the Constitution's guarantee of due process, and he threw it out.",
  "He found the policy violated the Constitution's guarantee of due process, and he threw it out."),
 ("Matthew Adams, legal director of the Northwest Immigrant Rights Project, argued for the immigrants.",
  "Matthew Adams of the Northwest Immigrant Rights Project argued for the immigrants."),
 ('"points": ["Liberal justices see it as unlawful", "Some justices questioned how it\'s carried out"]',
  '"points": ["Liberal justices sympathetic to the immigrants", "Some justices questioned how it\'s carried out"]'),
 ("Reuters said the conservative majority seemed sympathetic to several of the government's defenses, while the three liberal justices appeared to see the policy as unlawful.",
  "Reuters said the conservative justices signaled skepticism toward the challenge, while NBC News reported the three liberal justices appeared broadly sympathetic to the immigrants."),
 ('headline="A ruling by June 2027"', 'headline="A ruling by early summer 2027"'),
 ("A decision is expected by the end of June twenty twenty-seven.", "A decision is expected by the end of the Court's term, usually late June or early July of twenty twenty-seven."),
 ('{"text": "AP: deals with five more countries signed", "cue": "five"}', '{"text": "Tracker: deals with five more countries", "cue": "five"}'),
 ("And third, according to the AP, the administration has already signed deals with five more countries.",
  "And third, the Third Country Deportation Watch tracker counts agreements with five more countries that have not yet received deportees."),
]
for a, b in R:
    if a not in s:
        raise SystemExit("NOT FOUND: " + a[:80])
    s = s.replace(a, b)
# drop cut scenes: the build step filters scenes whose say is __CUT__
s = s.replace('json.dump({"meta": meta, "scenes": S}', 'S = [x for x in S if x["say"] != "__CUT__"]\njson.dump({"meta": meta, "scenes": S}')
open(P, "w").write(s)
print("applied", len(R))
