import json,os
A="/root/nv/assets/photo-bank/"
h=os.path.exists
sub="media/img_01.jpg" if h("media/img_01.jpg") else None
clip=h("media/clip_01.mp4")
CRED=open("media/img_01.credit").read().strip() if h("media/img_01.credit") else ""
s=[]
s.append(dict(type="collage",file=A+"places/casa_branca_2.jpg",focus_point=[0.5,0.45],people=[{"file":"bank:trump_gritando_1"}],kicker="Christmas Day · 10:25 AM ET",headline="Merry Christmas to everyone, *EXCEPT*",credit="Illustration · file photos",menu_bait=["Santa's naughty list","Leaked memo","Taylor Swift"],
 say="This Christmas morning, President Trump wished everyone a merry Christmas. Everyone except the criminals. Then he made a crime claim the police numbers don't back up."))
s.append(dict(type="quote",text="MERRY CHRISTMAS TO EVERYONE, except for those who rob, murder, and kill innocent people...",speaker="Donald Trump",role="Truth Social, December 25, 2026",source="Truth Social",avatar="bank:trump_debochado_2",
 say="Quote: Merry Christmas to everyone, except for those who rob, murder, and kill innocent people."))
s.append(dict(type="us_map",title="Trump's Christmas targets",highlight=[{"name":"NY","color":"blue","label":"NEW YORK","sub":"The subways"},{"name":"IL","color":"blue","label":"CHICAGO","sub":"The streets"}],
 say="Then he went after blue states. New York City's subways. The, quote, crime infested streets of Chicago. He says he could fix it in weeks or months."))
s.append(dict(type="photo",file=A+"places/agentes_ice_prisao_1.jpg",focus_point=[0.5,0.45],layout="framed",request="bank",kicker="From the same post",headline="\"Sickos\" and barbarians",dek="Trump says people want them removed",caption="ICE officers (file photo)",credit="U.S. ICE, public domain",
 say="And he says Americans are demanding that, his words, sickos and barbarians be removed, and, where appropriate, sent back where they came from."))
T="On the subway, he does have something to point to. New York police count eleven transit homicides this year, up from four."
if clip: s.append(dict(type="video",file="media/clip_01.mp4",clip_start=0,kicker="New York City subway",headline="11 homicides, up from 4",caption="Gov. Kathy Hochul in the subway (file video)",request="clip",credit="Office of Gov. Kathy Hochul",say=T))
else: s.append(dict(type="photo",file=sub or A+"places/viatura_policial_ia_1.jpg",focus_point=[0.5,0.45],layout="framed",request="subway",kicker="New York City subway",headline="11 homicides, up from 4",dek="NYPD, year to date",caption="New York subway (file photo)" if sub else "Police car (illustration)",credit=CRED,say=T))
s.append(dict(type="bars",title="NYC transit homicides by date of attack",items=[{"label":"2026","value":9,"highlight":True},{"label":"2025","value":6}],source="NYPD",
 say="But two of those attacks actually happened last year. Count them by date, and it's nine, up from six."))
s.append(dict(type="headline",kicker="Murders this year vs. last",headline="But citywide, murders are DOWN",items=["New York: 260 through December 6","Chicago: 399 through December 13","Both below last year, police data"],icon="trending_down",
 say="But citywide, murders are down this year. In New York, and in Chicago too."))
s.append(dict(type="quote",text="In D.C., Crime is down 90%, and only getting better.",speaker="Donald Trump",role="Same post, December 25, 2026",source="Truth Social",avatar="bank:trump_engracado_1",
 say="Now, the big one. Trump says crime in Washington, D.C. is down ninety percent. His post gives no source, and no time frame."))
s.append(dict(type="document",file="media/doc.jpg",focus_point=[0.5,0.5],kicker="D.C. police, as of December 23",headline="The police number: 9%",highlight="All crime: down 9%",caption="D.C. police data, typeset (illustration)",request="typeset",
 say="So we checked with the D.C. police data. All crime this year? Down nine percent. Not ninety. Nine."))
s.append(dict(type="headline",kicker="Washington, D.C. · 2026 vs. 2025",headline="Violent crime is UP 12%",items=["Armed assaults: up 36%","Homicides: down 27%"],icon="query_stats",
 say="Violent crime there is actually up twelve percent, driven by assaults with weapons. Homicides, though, are down twenty-seven percent."))
s.append(dict(type="photo",file=A+"people/trump_serio_1.jpg",focus_point=[0.5,0.3],layout="framed",request="bank",kicker="Where he's on firmer ground",headline="US murder rate at a historic low",dek="4.1 per 100,000 in 2025. FBI data: tied with the 1950s",caption="President Trump (file photo)",
 say="And nationally, he's on firmer ground. Researchers say last year's murder rate was the lowest, or tied for the lowest, since at least nineteen hundred."))
s.append(dict(type="photo",file=A+"people/trump_sorrindo_4.jpg",focus_point=[0.5,0.3],layout="framed",request="bank",kicker="Our take",headline="9% was already good news",caption="President Trump (file photo)",
 say="Our take? Nine percent was already a nice Christmas present. He didn't have to add a zero."))
s.append(dict(type="headline",file=sub or A+"places/viatura_policial_ia_1.jpg",focus_point=[0.25,0.45],credit=CRED,caption="NYPD officers in the subway, 2021 (file photo)",kicker="Your turn",headline="Should Trump step in on crime in New York and Chicago?",choices=["STEP IN","STAY OUT"],
 say="So, should Trump step in on crime in New York and Chicago, or stay out? Pick a side below. Follow for updates."))
json.dump({"meta":{"channel":"Capitol Globe News","brand":"#C8102E","template":"politics","category":"White House","title":"Trump's Christmas message excludes criminals","lower":"Trump's Christmas crime claims, checked","published_at":"2026-12-25T10:25-05:00","date":"Dec 25, 2026","time":"6:30 PM ET","short":True,"target_seconds":95,"hook_type":"contrast","partisan":False,"mood":"tense","ticker":["Trump posts Christmas message attacking crime in blue states","D.C. police data show overall crime down 9% this year","NYPD counts 11 transit homicides in 2026","Trump says he will sign China chip export bill"],"ticker_label":"Top stories","thumb":{"text":"NO MERRY|CHRISTMAS","highlight":"NO MERRY","tag":"WHITE HOUSE","photo":A+"people/trump_bravo_1.jpg","focus_point":[0.55,0.35]}},"scenes":s},open("story.json","w"),indent=1,ensure_ascii=False)
