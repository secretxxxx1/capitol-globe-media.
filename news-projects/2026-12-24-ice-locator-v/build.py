import json,os
B="/root/nv/assets/photo-bank/places/"
def bank(n,fp,**k): return dict(type="photo",file=B+n,focus_point=fp,layout="framed",request="bank",**k)
PD="U.S. ICE, public domain"
have=os.path.exists
clip=have("media/clip_01.mp4"); judge=have("media/img_02.jpg"); mull=have("media/img_03.png")
s=[]
p1="Christmas Eve, and a federal judge just ordered ICE to reveal where it's holding thousands of immigrants facing deportation."
if clip: s.append(dict(type="video",file="media/clip_01.mp4",clip_start=0,kicker="Federal court · Christmas Eve",headline="Judge to ICE: show where they are",credit="Corey Bullard / ICE, via DVIDS",request="clip",say=p1))
else: s.append(bank("agentes_ice_prisao_1.jpg",[0.5,0.45],kicker="Federal court · Christmas Eve",headline="Judge to ICE: show where they are",caption="ICE officers (file photo)",credit=PD,say=p1))
s.append(dict(type="collage",file="media/hero_bg.jpg",focus_point=[0.5,0.45],people=[{"file":"bank:mullin_oficial_1" if mull else "bank:trump_serio_2"}],kicker="Defendant: Homeland Security chief Mullin",headline="Thousands *vanished* from ICE's list",credit="Illustration · file photos (U.S. Senate; U.S. gov't)",menu_bait=["Santa's court date","Confidential","Leaked memo"],
 say="Back in September, their names quietly dropped off ICE's public tracker. There was no announcement. And in court, the government never explained why."))
s.append(bank("centro_detencao_1.jpg",[0.55,0.5],kicker="For about 16 years",headline="Type a name, find a person",dek="The public tracker showed each detention center",caption="Detention center in Texas (file photo)",credit="U.S. gov't",
 say="For about sixteen years, it worked like this. You typed in a name and a few details, and the site told you which detention center that person was in."))
s.append(dict(type="photo",file="media/search.jpg",layout="framed",focus_point=[0.5,0.5],request="drawn",kicker="Around September 15, 2026",headline="Final order? Off the list",dek="No public notice",caption="Search screen (illustration)",
 say="Then, around September fifteenth, most detainees with a final deportation order stopped showing up at all."))
s.append(dict(type="headline",kicker="ICE detention · July 2026",headline="About 1 in 3 had final orders",items=["21,700 of 66,904 detainees","Daily average, Deportation Data Project","Cited in the lawsuit"],icon="groups",
 say="How many people? Data cited in the lawsuit shows nearly twenty-two thousand detainees had those orders in July. That's about one in three."))
s.append(bank("agentes_ice_rua_1.jpg",[0.55,0.45],kicker="Lawyers' account",headline="Hours on the phone, looking for clients",caption="ICE officers (file photo)",credit=PD,
 say="Their lawyers say they spent hours on the phone, just trying to find their own clients."))
s.append(dict(type="quote",text="The appropriate process due to an illegal alien with final deportation orders is removal, plain and simple.",speaker="Homeland Security",role="Statement on the lawsuit, October 2026",source="Associated Press",avatar="media/seal.jpg",avatar_focus=[0.5,0.5],
 say="Homeland Security's answer in October? The process due to someone with a final order is, quote, removal, plain and simple."))
s.append(dict(type="headline",kicker="The government's case",headline="Other ways to find them",items=["Call the ICE hotline","Ask a field office","Judges shouldn't interfere"],icon="phone",quote_marks=False,
 say="In court, the government said there are other ways to find people, like a hotline, and that judges shouldn't interfere."))
if judge: s.append(dict(type="photo",file="media/img_02.jpg",layout="framed",focus_point=[0.5,0.3],request="judge",kicker="U.S. District Court, Boston",headline="Judge Allison Burroughs",dek="Appointed by President Obama",caption="Judge Burroughs (file photo)",credit="U.S. Senate, public domain",say="Judge Allison Burroughs, an Obama appointee, wasn't buying it."))
j2="She wrote that the government offered no explanation for why the change was made."
s.append(dict(type="document",file="media/doc.jpg",focus_point=[0.5,0.5],kicker="From the ruling",headline="The government offered",highlight="“no explanation for why the change was made”",caption="Order excerpt, typeset (illustration)",request="typeset",
 say=j2 if judge else "Judge Allison Burroughs, an Obama appointee, wasn't buying it. "+j2))
s.append(dict(type="headline",kicker="The order",headline="Put them back on the tracker",items=["In force while the lawsuit continues","No deadline written in the order"],icon="gavel",
 say="Her order: make those detainees searchable again while the lawsuit goes on."))
s.append(dict(type="headline",kicker="What it does not do",headline="Nobody is released",items=["No one goes free","No deportation is canceled","It's about showing where they are"],icon="info",
 say="But it doesn't free anyone, and it doesn't cancel a single deportation. It's about showing where they are."))
s.append(bank("agente_ice_operacao_1.jpg",[0.5,0.55],kicker="Our take",headline="Good at finding people. Bad at giving a reason.",caption="ICE officer (file photo)",credit=PD,
 say="Our take? An agency built to find people couldn't give a judge one reason for hiding them."))
s.append(dict(type="headline",file=B+"agentes_ice_fbi_rua_1.jpg",kicker="Your turn",headline="Should ICE have to show where it holds them?",choices=["YES","NO"],
 say="So, should ICE have to tell the public where it's holding them? Yes, or no? Follow for updates."))
story={"meta":{"channel":"Capitol Globe News","brand":"#C8102E","template":"politics","category":"Immigration","title":"Judge orders ICE to reveal where detainees are held","lower":"Judge orders ICE to restore detainee tracker","published_at":"2026-12-24T14:56-05:00","date":"Dec 24, 2026","time":"6:30 PM ET","short":True,"target_seconds":95,"hook_type":"stakes","ticker":["Federal judge orders ICE to restore detainee locations to public tracker","Trump says Christmas ceasefire between Russia and Ukraine is in effect","Trump signs five-year farm bill at Mar-a-Lago","Federal offices closed Christmas Eve by executive order"],"ticker_label":"Top stories","mood":"tense","thumb":{"text":"WHERE|ARE THEY?","highlight":"WHERE","tag":"IMMIGRATION","photo":B+"agentes_ice_prisao_1.jpg","focus_point":[0.5,0.45]}},"scenes":s}
json.dump(story,open("story.json","w"),indent=1,ensure_ascii=False)
