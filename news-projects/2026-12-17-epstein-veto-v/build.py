import json,sys,os
B="/root/.claude/plugins/synced/2b8aee35-9d28-40a6-854a-7b6ba85d9b62_2da7b384-bcc5-4438-9bf3-a00f30aff9dc/news-video-studio/skills/news-video/assets/photo-bank/"
def ph(f,fp,cap,say,**k): return dict(type="photo",file=B+f,focus_point=fp,layout="full",caption=cap,request="photo bank",say=say,**k)
S=[]
if os.path.exists("clip.json"):
    S.append(json.load(open("clip.json")))
S+=[
 ph("people/trump_bravo_1.jpg",[.55,.35],"Trump vetoes it before midnight (file photo)","Minutes before midnight, President Trump vetoed the bill to pry loose more Epstein files.",kicker="Veto",headline="Trump blocks the Epstein files bill"),
 ph("places/plenario_camara_2.jpg",[.4,.4],"House override debate: 9 AM ET (file photo)","And at nine Eastern this morning, the House tries to overrule him."),
 dict(type="votes",chamber="House",title="Epstein files bill, Dec. 1",yes=419,no=4,total=423,threshold=282,result="PASSED",labels=["Yes","No"],sub="Two-thirds needed to beat a veto",say="He could lose. That bill passed the House 419 to 4. In the Senate, nobody objected."),
 dict(type="bullets",title="Who could sue for the files",items=[dict(text="Epstein's victims",cue="victims"),dict(text="State attorneys general",cue="state attorneys"),dict(text="Members of Congress",cue="members")],say="It lets victims, state attorneys general and members of Congress sue the Justice Department for records it's holding back."),
 dict(type="headline",kicker="The teeth",headline="Fines, even prison",dek="For officials who unlawfully withhold files",icon="gavel",say="And officials who unlawfully hide files could face fines, even prison."),
 dict(type="document",kicker="Trump's message",headline="Why he said no",doc_title="Veto message, Dec. 16, 2026",doc_source="The White House",lines=["\"Patently UNCONSTITUTIONAL\"","Says it would harm Epstein's victims","Says it would harm innocent witnesses","Says it punishes people who helped police","He'd sign one that protects innocent prosecutors"],highlight=[0],say="Trump calls it patently unconstitutional. He says it would harm victims and innocent witnesses."),
 dict(type="stat",value=3.5,decimals=1,suffix="M",label="Pages already released",sub="Trump: every permissible document is out",icon="description",source="White House veto message",say="He says every permissible document is already out: more than three and a half million pages."),
 dict(type="stat",value=2.5,decimals=1,suffix="M",label="More pages it won't release",sub="Justice Department, per USA Today",icon="block",source="USA Today",say="But the Justice Department has said it won't release about two and a half million more."),
 dict(type="quote",text="They have the 'Epstein Yips.' I have never had the yips, am not scared…",speaker="President Trump",role="On members of Congress",source="White House veto message, Dec. 16, 2026",say="Then, the strangest line. Lawmakers, he wrote, have the Epstein yips. He's never had the yips."),
 ph("people/trump_serio_2.jpg",[.55,.3],"Donald Trump (file photo)","Trump denies any wrongdoing, and authorities have not accused him of any in the Epstein case."),
 ph("places/capitolio_1.jpg",[.7,.4],"US Capitol (file photo)","Now, some in his own party are breaking with him."),
 dict(type="quote",text="It's the worst possible thing he could do for the Republican Party.",speaker="Rep. Thomas Massie",role="Republican, Kentucky, led the push for the bill",source="ABC News (Australia)",say="Republican Thomas Massie, who led the push for the bill, calls it the worst possible thing he could do for the party."),
 dict(type="quote",text="It's going to go down in a ball of flames tomorrow.",speaker="Rep. Nancy Mace",role="Republican, South Carolina, on the veto",source="USA Today",say="Republican Nancy Mace says the veto will go down in a ball of flames."),
 dict(type="collage",file=B+"places/plenario_camara_2.jpg",tint="red",people=[dict(file="bank:johnson_serio_1")],kicker="Speaker Mike Johnson",headline="\"Everybody will vote their conscience\"",dek="He scheduled the override vote",credit="Illustration · file photos",say="And Speaker Mike Johnson? He doesn't love the bill. But he scheduled the vote, and says everybody will vote their conscience."),
 dict(type="collage",file=B+"places/capitolio_2.jpg",tint="blue",people=[dict(file="bank:trump_serio_1")],kicker="January 1, 2021",headline="The last president overridden",dek="Donald Trump, on the defense bill",credit="Illustration · file photos",say="The last time Congress overrode a president was January 1st, 2021. That president? Donald Trump."),
 ph("places/plenario_senado_1.jpg",[.5,.45],"US Senate chamber (file photo)","If two-thirds of the House says yes, the fight moves to the Senate."),
 ph("places/casa_branca_1.jpg",[.5,.45],"Our take (file photo)","Our take? If there's nothing left to see, that's a very late night to spend holding the door shut."),
 dict(type="headline",kicker="Your turn",headline="Should Congress override him?",dek="Yes or no? Tell us below",icon="how_to_vote",say="Should Congress override him, yes or no? Pick a side below. Follow for updates."),
]
if os.path.exists("media/img_01.jpg"):
    for s in S:
        if "Massie" in s.get("say",""):
            s.clear(); s.update(json.load(open("massie.json")))
meta=dict(channel="Capitol Globe News",brand="#C8102E",template="breaking",urgent_label="BREAKING NEWS",category="White House",
 title="Trump vetoes Epstein files bill",lower="Trump vetoes Epstein files bill",published_at="2026-12-16T23:49-05:00",date="Dec 17, 2026",time="7:00 AM ET",short=True,target_seconds=95,hook_type="countdown",
 ticker=["Trump vetoes Epstein files bill minutes before midnight","House to debate veto override at 9 AM ET","House rejects $1.15 trillion defense bill for a third time, 205-216","Supreme Court to hear bid to erase $83.3M Carroll verdict","Trump administration sues Houston over limits on ICE"],ticker_label="Top stories",
 thumb=dict(text="VETOED|AT MIDNIGHT",highlight="VETOED",tag="BREAKING",photo=B+"people/trump_bravo_1.jpg",focus_point=[.55,.35]),
 caption_keywords=["Epstein","vetoed","Trump","unconstitutional","yips","Massie","override"],mood="urgent")
json.dump(dict(meta=meta,scenes=S),open("story.json","w"),indent=1,ensure_ascii=False)
