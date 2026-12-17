import json,os
B="/root/.claude/plugins/synced/2b8aee35-9d28-40a6-854a-7b6ba85d9b62_2da7b384-bcc5-4438-9bf3-a00f30aff9dc/news-video-studio/skills/news-video/assets/photo-bank/"
def ph(f,fp,cap,say,**k): return dict(type="photo",file=B+f,focus_point=fp,caption=cap,request="photo bank",say=say,**k)
S=[]
if os.path.exists("clip.json"): S.append(json.load(open("clip.json")))
S+=[
 ph("people/trump_serio_3.jpg",[.5,.45],"House overrules Trump, 415 to 5 (file photo)","This morning, the House voted to overrule President Trump on the Epstein files: 415 to 5.",layout="full",kicker="Veto override",headline="House overrides Trump's Epstein veto"),
 dict(type="votes",chamber="House",title="Override Trump's veto?",yes=415,no=5,total=420,threshold=280,result="OVERRIDDEN",labels=["Yes","No"],sub="Two-thirds needed. Now it goes to the Senate",say="To save his veto, he needed more than a third of the House. He got five votes."),
 dict(type="bullets",title="The five who backed the veto",items=["Tom McClintock, California","Clay Higgins, Louisiana","John Rutherford, Florida","Chuck Edwards, North Carolina","Andy Ogles, Tennessee"],say="All five are Republicans. Every other Republican who voted went against him."),
 ph("places/plenario_camara_1.jpg",[.5,.5],"US House chamber (file photo)","Trump vetoed the bill just before midnight. Less than twelve hours later, the House hit back.",kicker="Midnight to morning",headline="House hits back in under 12 hours"),
 dict(type="quote",text="Compliance is not optional, and a second veto is not either.",speaker="Rep. Thomas Massie",role="Republican, Kentucky, the bill's author",source="House floor, Dec. 17, via HuffPost",say="The bill's author, Republican Thomas Massie, told the House: compliance is not optional, and a second veto is not either."),
 ph("places/capitolio_2.jpg",[.4,.35],"US Capitol (file photo)","How rare is agreement like that in Congress? Ask Republican Ralph Norman.",layout="full"),
 dict(type="headline",kicker="Rep. Ralph Norman, R-S.C.",headline="Not even for a post office",dek="He says they can't get that kind of vote to name one",icon="account_balance",say="He says they can't get that kind of vote to name a post office."),
 dict(type="bullets",title="Who could sue for the files",items=[dict(text="Epstein's victims",cue="victims"),dict(text="State attorneys general",cue="state attorneys"),dict(text="Members of Congress",cue="members")],say="So what's in it? Epstein's victims, state attorneys general and members of Congress could sue the Justice Department over files it improperly withholds or blacks out."),
 dict(type="document",kicker="Trump's side",headline="Why he said no",doc_title="Veto message, Dec. 16, 2026",doc_source="The White House",lines=["\"Patently UNCONSTITUTIONAL\"","Says it would harm Epstein's victims","Says it would harm innocent witnesses","Says it exposes private information"],highlight=[0],say="Trump calls it unconstitutional. He says it would hurt victims and innocent witnesses by exposing their private information."),
 dict(type="collage",file=B+"places/casa_branca_2.jpg",tint="red",people=[dict(file="bank:trump_serio_1")],kicker="President Trump",headline="Denies any wrongdoing",dek="Authorities have not accused him of any in the case",credit="Illustration · file photos",say="He denies any wrongdoing, and authorities haven't accused him of any in the case."),
 dict(type="quote",text="I will VETO again and again if it is resubmitted.",speaker="President Trump",role="On Truth Social, Thursday morning",source="Truth Social, Dec. 17, 2026",say="And this morning he made a promise: I will veto again and again if it is resubmitted."),
 dict(type="headline",kicker="One problem",headline="No second veto",dek="If both chambers override, it is law",icon="block",say="One problem. If the Senate overrides him too, there's nothing left to veto. It's law."),
 dict(type="stat",value=67,label="Senate votes to override",sub="Two-thirds, if all 100 senators vote",icon="how_to_vote",source="US Senate rules",say="That takes two-thirds: 67 senators, if everybody votes."),
 dict(type="collage",file=B+"places/capitolio_3.jpg",tint="blue",people=[dict(file="bank:thune_serio_1")],kicker="Senate leader John Thune",headline="Vote \"as soon as we can\"",dek="The Senate passed the bill with no objection",credit="Illustration · file photos",say="Republican leader John Thune says they'll vote as soon as we can. And when this bill first reached the Senate, nobody objected."),
 dict(type="collage",file=B+"places/capitolio_1.jpg",tint="blue",people=[dict(file="bank:trump_bravo_2")],kicker="January 1, 2021",headline="The last veto Congress beat",dek="President Trump's, on the defense bill",credit="Illustration · file photos",say="The last president to lose a veto fight in Congress? Donald Trump, on January 1st, 2021."),
 ph("places/casa_branca_1.jpg",[.5,.45],"Our take (file photo)","Our take? Vetoing it again and again is a bold plan. An override means you don't get another turn.",layout="full"),
 dict(type="headline",kicker="Your turn",headline="Should the Senate override him too?",dek="Yes or no? Tell us below",icon="how_to_vote",say="Should the Senate override him too, yes or no? Pick a side below. Follow for updates."),
]
if os.path.exists("massie.json"):
    for s in S:
        if "Thomas Massie" in s["say"]:
            say=s["say"]; s.clear(); s.update(json.load(open("massie.json"))); s["say"]=say
meta=dict(channel="Capitol Globe News",brand="#C8102E",template="politics",category="Congress",title="House overrides Trump's Epstein veto, 415-5",lower="House overrides Trump's Epstein veto",published_at="2026-12-17T10:38-05:00",date="Dec 17, 2026",time="12:30 PM ET",short=True,target_seconds=95,hook_type="number",
 ticker=["House overrides Trump's Epstein veto, 415-5","Override now goes to the Senate, where two-thirds is needed","Trump fires deputy UN ambassador Tammy Bruce, official says","Supreme Court to hear bid to erase $83.3M Carroll verdict","Supreme Court to hear challenge to high-capacity magazine ban"],ticker_label="Top stories",
 thumb=dict(text="OVERRULED|415 TO 5",highlight="OVERRULED",tag="CONGRESS",photo=B+"people/trump_serio_3.jpg",focus_point=[.5,.45]),
 caption_keywords=["Epstein","veto","Trump","override","Massie","Thune","Senate","five"],mood="tense")
json.dump(dict(meta=meta,scenes=S),open("story.json","w"),indent=1,ensure_ascii=False)
