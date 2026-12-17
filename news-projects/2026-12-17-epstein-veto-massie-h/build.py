import json,os
H=os.path.dirname(os.path.abspath(__file__))
S="/root/.claude/plugins/synced/2b8aee35-9d28-40a6-854a-7b6ba85d9b62_2da7b384-bcc5-4438-9bf3-a00f30aff9dc/news-video-studio/skills/news-video"
PL=S+"/assets/photo-bank/places/"; PE=S+"/assets/photo-bank/people/"
DEMO=os.environ.get("REQ")  # REQ=1 -> keep requests even when the file is missing
meta={"channel":"Capitol Globe News","brand":"#C8102E","template":"chronicle","category":"Congress","file_no":6,"file_title":"The Epstein Veto",
"title":"Congress overrides Trump's Epstein veto","published_at":"2026-12-17T10:38-05:00","evergreen":True,"date":"Dec 17, 2026","hook_type":"contrast",
"ticker":["House overrides Trump's Epstein files veto, 415-5"],
"thumb":{"text":"VETO|BACKFIRED","highlight":"BACKFIRED","tag":"CONGRESS","photo":PE+"trump_serio_1.jpg","focus_point":[0.5,0.3]}}
sc=[]
def a(t,say,**k): sc.append({"type":t,"say":say,**k})
def h(say,head,kicker=None,dek=None,**k):
    d={"headline":head}
    if kicker: d["kicker"]=kicker
    if dek: d["dek"]=dek
    a("headline",say,**d,**k)
def ph(say,f,caption,fp=(0.5,0.4),**k): a("photo",say,file=f,caption=caption,focus_point=list(fp),request="photo bank",fit=k.pop("fit","cover"),**k)
def q(say,text,speaker,role,source): a("quote",say,text=text,speaker=speaker,role=role,source=source)
def m(say,f,req,fb,**k):
    """owner media if it arrived, else fallback scene"""
    p=os.path.join(H,"media",f)
    if os.path.exists(p) or DEMO: a("video" if f.endswith("mp4") else "photo",say,file="media/"+f,request=req,**k)
    else: sc.append({"say":say,**fb})
def HL(head,kicker=None,dek=None,**k):
    d={"type":"headline","headline":head,**k}
    if kicker: d["kicker"]=kicker
    if dek: d["dek"]=dek
    return d
def PH(f,caption,fp=(0.5,0.4),**k): return {"type":"photo","file":f,"caption":caption,"focus_point":list(fp),"request":"photo bank","fit":"cover",**k}

def fr(say,f,kicker,head,dek,fp=(0.5,0.3),**k): a("photo",say,file=f,layout="framed",focus_point=list(fp),kicker=kicker,headline=head,dek=dek,caption=k.pop("caption","(file photo)"),request="photo bank",**k)
# ---------------- COLD OPEN
ph("Minutes before midnight on Wednesday, the president of the United States vetoed the Epstein files bill.",PL+"casa_branca_2.jpg","Minutes *before midnight* (file photo)")
q("He called it, quote, patently unconstitutional.","Patently UNCONSTITUTIONAL.","President Donald Trump","Veto message","Dec. 16, 2026")
h("Less than twelve hours later, the House of Representatives voted on that veto.","Less than *12 hours* later.","Thursday · Dec. 17, 2026")
h("Four hundred fifteen to five.","*415* to 5.",None,"House vote to override the veto · Dec. 17, 2026")
h("To protect that veto, he needed about a hundred and forty votes. He got five.","He needed about 140.",upper=False,line2="He got five.")
m("And the man who wrote the bill is a Republican. His name is Thomas Massie.","clip_01.mp4","Massie speaking on the House floor during the override debate, Thu Dec 17, ~9-10 AM ET",
  HL("A Republican *wrote* the bill.","Rep. Thomas Massie · Kentucky"),caption="The bill's author *is a Republican*",name="Rep. Thomas Massie",role="Republican · Kentucky",clip_start=0.5,source="U.S. House of Representatives")
ph("In May, Trump helped end his career in Congress, in the most expensive House primary in history.",PE+"trump_discursando_1.jpg","Trump went after *his own party's* congressman (file photo)",(0.5,0.0))
h("But this week, that fight started coming back.","But this week,",upper=False,line2="that fight started coming back.")
ph("A rebuke from almost every Republican in the House.",PL+"plenario_camara_1.jpg","A rebuke from *his own side* (illustration)",(0.5,0.5))
h("Then, the Senate. Ninety-eight to one.","*98* to 1.","The Senate · Thursday afternoon","Veto overridden")
h("And a new law that could put the Justice Department in front of a judge.","The Justice Department,",upper=False,line2="in front of a judge.")
ph("Tonight: the promise, the veto, and why the president may have beaten the one Republican he can no longer threaten.",PE+"trump_bravo_2.jpg","The one Republican he *can no longer threaten* (file photo)",(0.5,0.3))

# ---------------- 1 THE PROMISE
a("chapter","It starts with a post.",number=1,title="The Promise",dek="November 16, 2025")
ph("It's a Sunday night in November, 2025. The House is two days from voting on the first Epstein files bill.",PL+"capitolio_3.jpg","Two days *before the first vote* (file photo)")
h("For months, Trump had called the whole thing a Democrat hoax. That night, he still called it a hoax. But he changed his advice on the vote.","“A Democrat *hoax*.”","Trump, for months","via Al Jazeera / PolitiFact · 2025")
q("House Republicans should vote to release the Epstein files, because we have nothing to hide.","House Republicans should vote to release the Epstein files, because we have nothing to hide.","Donald Trump","Truth Social","Nov. 16, 2025")
h("Remember that sentence.","“We have nothing to *hide*.”")
h("Two days later, the House passed the bill, four hundred twenty-seven to one.","*427* to 1.","November 18, 2025","House vote on the first Epstein files bill")
ph("On November nineteenth, Trump signed it.",PL+"salao_oval_1.jpg","November 19, 2025: *signed* (file photo)",(0.5,0.5))
a("document","The law gave the Justice Department thirty days. And it said no record could be held back because of embarrassment, reputational harm, or political sensitivity.",
  kicker="The law",headline="30 days",dek="No exception for embarrassment",doc_title="Epstein Files Transparency Act",doc_source="Public Law 119-38 · signed Nov. 19, 2025",
  lines=["“Not later than 30 days after the date","of enactment of this Act, the Attorney General shall …”","“No record shall be withheld, delayed, or redacted","on the basis of embarrassment, reputational harm,","or political sensitivity …”"],highlight=[0,3,4])
h("The deadline was December nineteenth. Only part of the files came out.","Deadline: *missed*.","December 19, 2025","Only part of the files was released")
m("By the end of January, the Justice Department said it had published about three and a half million pages, and that its job was done.","img_02.jpg","Department of Justice building (Robert F. Kennedy building), Washington, landscape",
  HL("3.5 million pages. “*Done*.”","January 30, 2026","Justice Department's position"),caption="3.5 million pages. *Job done?* (file photo)",focus_point=[0.5,0.5],fit="cover",source="Photo: APK · CC BY 4.0 · Wikimedia Commons")
h("House Democrats say about two and a half million pages are still being withheld. The department denies breaking the law.","2.5 million pages,",upper=False,line2="still withheld, Democrats say.",dek="The Justice Department says it complied · House Oversight Democrats, Dec. 15, 2026")
h("And that law had one big hole. It set no penalty for breaking it.","No *penalty*.","The hole in the law")

# ---------------- 2 THE REBEL
a("chapter","Enter Thomas Massie.",number=2,title="The Rebel",dek="Rep. Thomas Massie, Republican, Kentucky")
m("Republican. Farmer. In Congress since twenty twelve.","img_01.jpg","Official portrait of Rep. Thomas Massie (vertical is fine)",
  HL("Thomas *Massie*.","Republican · Kentucky","Farmer. In Congress since 2012."),layout="framed",kicker="Republican · Kentucky",headline="Thomas Massie",dek="Farmer. In Congress since 2012.",focus_point=[0.5,0.0],credit="U.S. Congress",caption="(file photo)")
a("us_map","He represents the north of Kentucky, along the Ohio River. And he wrote the first Epstein files law with a Democrat, Ro Khanna of California.",title="One Republican, one Democrat",highlight=[{"name":"KY","color":"gop","label":"MASSIE","cue":"Kentucky"},{"name":"CA","color":"dem","label":"KHANNA","cue":"Khanna"}],source="massie.house.gov")
h("Trump had wanted him gone since March of twenty twenty-five, when Massie opposed a short-term spending bill.","Trump wanted him *gone*.","March 2025")
fr("He should be primaried, and I will lead the charge against him.",PE+"trump_discursando_2.jpg","Truth Social · March 2025","“He should be primaried”","“… and I will lead the charge against him.”")
h("He kept that promise. He backed a former Navy SEAL named Ed Gallrein.","Ed *Gallrein*.","Trump's pick","Former Navy SEAL · endorsed October 17, 2025")
fr("And he called Massie the worst congressman in the history of our country.",PE+"trump_bravo_1.jpg","Truth Social video · May 18, 2026","“The worst congressman in the history of our country”","Donald Trump, via the Cincinnati Enquirer")
a("stat","More than thirty-two million dollars went into ads. No House primary had ever cost more.",value=32,prefix="$",suffix=" million+",label="Ad spending in one House primary",sub="The most expensive in history",source="AdImpact, via Axios")
h("On May nineteenth, Massie lost, by ten points.","Lost by *10 points*.","May 19, 2026","Kentucky's 4th District Republican primary")
ph("Most politicians go quiet after a night like that. Massie had seven months left in Congress, and no primary left to lose.",PL+"capitolio_1.jpg","Seven months left. *Nothing to lose* (file photo)",(0.5,0.45))

# ---------------- 3 THE BILL
a("chapter","So he went back to work.",number=3,title="The Bill",dek="Six dates, five months")
h("July fifteenth. Massie and Khanna introduce a second Epstein files bill. This one has teeth.","A second *bill*.","July 15, 2026","Epstein Files Transparency Act II")
a("bullets","Victims could sue the Justice Department for their own records. State attorneys general could sue, too. And members of Congress could demand unredacted files, and get them within seven days.",title="Who gets a key",items=[{"text":"Victims can sue for their own records","cue":"Victims"},{"text":"State attorneys general can sue","cue":"State"},{"text":"Congress gets unredacted files in 7 days","cue":"members"}])
h("And officials who hide or destroy records could face federal criminal penalties.","Hide a file,",upper=False,line2="face a criminal charge.",dek="Existing federal penalties · bill text")
ph("November eleventh. A petition to force a vote reaches two hundred eighteen signatures. Speaker Mike Johnson, who calls the bill dangerous, can't bury it.",PE+"johnson_discursando_1.jpg","Speaker Johnson calls it *“dangerous”* (file photo)",(0.55,0.3))
h("December first. The House passes it, four hundred nineteen to four.","*419* to 4.","December 1, 2026")
h("December second. The Senate passes it without a single objection.","*No* objections.","December 2, 2026","Passed by unanimous consent in the Senate")
m("December fifteenth. Attorney General Todd Blanche and the White House counsel write to Congress.","img_03.jpg","Official portrait of Todd Blanche (Justice Department)",
  HL("A letter to *Congress*.","December 15, 2026","Attorney General Todd Blanche and the White House counsel"),layout="framed",kicker="December 15, 2026",headline="The warning letter",dek="Todd Blanche, attorney general",focus_point=[0.5,0.25],credit="Ryan M. Biller, U.S. Department of Justice",caption="(file photo)")
q("The bill, they say, is, simply put, bad policy.","[It] is, simply put, bad policy.","Todd Blanche and William Scharf","Letter to Congress","Dec. 15, 2026, via Florida's Voice")
ph("December sixteenth. Less than twenty minutes before the deadline, the veto.",PE+"trump_serio_1.jpg","Less than 20 minutes *before the deadline* (file photo)",(0.5,0.3))
fr("And December seventeenth, the House answers.",PL+"plenario_camara_2.jpg","December 17, 2026","The House answers","415 to 5",(0.4,0.4),caption="(illustration)")
a("us_map","All five votes to save the veto came from Republicans: in California, Florida, Louisiana, North Carolina, and Tennessee.",title="The five who stood by the veto",highlight=[{"name":"CA","color":"gop","label":"McCLINTOCK","cue":"California"},{"name":"FL","color":"gop","label":"RUTHERFORD","cue":"Florida"},{"name":"LA","color":"gop","label":"HIGGINS","cue":"Louisiana"},{"name":"NC","color":"gop","label":"EDWARDS","cue":"North Carolina"},{"name":"TN","color":"gop","label":"OGLES","cue":"Tennessee"}],source="Roll Call")
h("Quick thing before we go on. If you want the legal fallout of every big Washington story with the documents on screen, subscribe. It helps more than you think.","Subscribe.","Capitol Globe News","The documents, on screen.")

# ---------------- 4 THE RETREAT
a("chapter","Now, put two statements side by side.",number=4,title="The Retreat",dek="What he said. What he did.")
a("versus","November, twenty twenty-five. Release the files, because we have nothing to hide. December, twenty twenty-six. The files are, quote, yesterday's news.",title="Thirteen months apart",left={"title":"Nov. 2025","color":"blue","points":["“Vote to release the Epstein files”","“We have nothing to hide”"]},right={"title":"Dec. 2026","color":"orange","points":["“Old, yesterday's news”","Vetoed"]})
q("I cannot let the entire United States government spend another one or two years on Epstein.","I cannot let the entire United States Government spend another one or two years on Epstein.","Donald Trump","Veto message","Dec. 16, 2026")
fr("In the same message, he says the Justice Department has already released every permissible document.",PL+"casa_branca_1.jpg","Veto message · Dec. 16, 2026","“Every permissible Epstein document”","The president says it is all out",(0.5,0.5))
h("But in June, a federal judge found the administration had likely violated the first law. The department denied it, and appealed. That appeal is still pending.","Judge: *likely violated* the law.","U.S. District Court · June 25, 2026","Phang v. Blanche · appeal pending")
h("And in November, Republicans on the House Oversight Committee wrote that survivors still hadn't been allowed to see their own files.","Survivors: still *locked out*.","House Oversight Republicans · Nov. 10, 2026","of their own files, the committee's report says")
h("Either everything that can come out is already out, and a lawsuit would find nothing. Or it isn't. Neither answer makes the veto look good.","Either it's all out. Or it isn't.",upper=False,line2="Neither answer looks good.")
fr("And this morning, he made a vow. I will veto again and again, if it is resubmitted.",PE+"trump_serio_3.jpg","Truth Social · Dec. 17, 2026","“I will VETO again and again if it is resubmitted.”","Donald Trump")
h("There's one problem with that plan.","One *problem*.")

# ---------------- 5 THE SHIELD
a("chapter","It's in Article One of the Constitution.",number=5,title="The Shield",dek="Article I, Section 7")
a("document","If two thirds of both chambers approve a vetoed bill, it becomes law. No signature. No second veto.",kicker="The Constitution",headline="Two thirds, twice",dek="Article I, Section 7",doc_title="Constitution of the United States",doc_source="Article I, Section 7, Clause 2",
  lines=["“If after such Reconsideration two thirds of that","House shall agree to pass the Bill, it shall be sent …","to the other House … and if approved by two thirds","of that House, it shall become a Law.”"],highlight=[2,3])
ph("To be fair, Trump raises real arguments. He says the bill would expose private information about victims, even when they object.",PE+"trump_sorrindo_2.jpg" if False else PL+"sala_imprensa_casa_branca_ia_1.jpg","To be fair: *his case* (illustration)",(0.5,0.5))
h("That it doesn't protect witnesses. And that it lets state officials police federal ones.","States policing",upper=False,line2="the federal government.",dek="One of Trump's objections · veto message, Dec. 16, 2026")
fr("He also says he was never a subject of the investigation, and authorities have not accused him of any crime in the case.",PE+"trump_serio_2.jpg","Trump's answer","“Never even a subject”","Authorities have not accused him of a crime in the case")
ph("And there is precedent on his side. In nineteen ninety-seven, the Supreme Court threw out a lawsuit by members of Congress. They had no standing to sue. And this bill lets members sue.",PL+"suprema_corte_2.jpg","Raines v. Byrd, 1997: *no standing* (file photo)",(0.5,0.5))
h("But there is one case that fits this story almost too well.","One case",upper=False,line2="fits almost too well.")
m("Nineteen seventy-four. Richard Nixon has resigned, and Congress passes a law to take control of his tapes and papers.","img_04.jpg","Richard Nixon, official White House photo, 1970s (National Archives)",
  HL("Nixon's *tapes*.","1974","Congress passes a law to take control of them"),layout="framed",kicker="1974",headline="Nixon's tapes",dek="Congress passes a law to take control of them",focus_point=[0.5,0.25],credit="White House Photo Office, National Archives",caption="(file photo)")
h("Nixon sues the very next day. He says it violates the separation of powers.","“Separation of *powers*.”","Nixon's argument","Nixon v. Administrator of General Services")
fr("Nineteen seventy-seven. The Supreme Court rules, seven to two. Congress wins.",PL+"suprema_corte_1.jpg","June 28, 1977","7 to 2. Congress wins.","Nixon v. Administrator of General Services",(0.5,0.5))
h("That case was about a former president's papers, not the files of a working Justice Department. But it shows that argument can lose.","Not the same case.",upper=False,line2="But the argument can lose.")

# ---------------- 6 THE BACKFIRE
a("chapter","Now look at who is lining up against him.",number=6,title="The Backfire",dek="His own party")
q("Tom Cotton, Republican of Arkansas, chairs the Senate Intelligence Committee. He told the House to override the president's veto immediately.","Override the president's veto immediately.","Sen. Tom Cotton","Republican, Arkansas","via ABC News, Dec. 17, 2026")
q("Lisa Murkowski, Republican of Alaska. The survivors have waited far too long for justice. This cannot be dragged out any further.","The survivors have waited far too long for justice—this cannot be dragged out any further.","Sen. Lisa Murkowski","Republican, Alaska","Dec. 17, 2026")
q("Nancy Mace, Republican of South Carolina, said the veto was going to go down in a ball of flames.","It's going to go down in a ball of flames.","Rep. Nancy Mace","Republican, South Carolina","Dec. 16, 2026")
a("photo","Speaker Johnson let his members make their own decision. Nearly all of them decided against the president.",file=PE+"johnson_serio_1.jpg",layout="framed",focus_point=[0.5,0.3],kicker="Speaker Mike Johnson",headline="“Make their own decision”",dek="Nearly every Republican who voted broke with Trump",request="photo bank",caption="(file photo)")
m("The Democratic leader, Hakeem Jeffries, had one word for it. Checkmate.","clip_02.mp4","Jeffries on the House floor, Thu Dec 17: 'We get the last word. Checkmate.'",
  HL("“*Checkmate*.”","Rep. Hakeem Jeffries · House floor","House Democratic leader · Dec. 17, 2026"),caption="“We get the last word. *Checkmate.*”",name="Rep. Hakeem Jeffries",role="Democratic leader · Dec. 17, 2026",clip_start=10.3,source="Office of Rep. Hakeem Jeffries")
q("And Massie? He said the veto was the worst possible thing he could do for the Republican Party.","It's the worst possible thing he could do for the Republican Party.","Rep. Thomas Massie","To reporters at the Capitol","Dec. 16, 2026")
ph("And this afternoon, the Senate voted. Ninety-eight to one.",PL+"plenario_senado_1.jpg","The Senate: *98 to 1* (illustration)",(0.5,0.5))
h("The only no came from Tommy Tuberville, Republican of Alabama.","One *no*.","Sen. Tommy Tuberville","Republican, Alabama")
h("The Epstein files bill is now law. Without the president's signature.","It's the *law*.","December 17, 2026","Without the president's signature")
h("It's the first time Congress has overridden Donald Trump since January first, twenty twenty-one.","First time since *2021*.","Trump, overridden","The last one: a defense bill, January 1, 2021")
ph("One more thing about the man who says Epstein is yesterday's news. In June of twenty twenty-four, on Fox and Friends, he was asked: would you declassify the Epstein files?",PE+"trump_sorrindo_2.jpg","The campaign trail, 2024: *one question* (file photo)",(0.5,0.3))
q("Yeah. Yeah, I would. Then he hedged. He said he didn't want to affect people's lives, quote, if it's phony stuff in there.","Yeah, yeah, I would. … I guess I would. I think that less so because … you don't want to affect people's lives if it's phony stuff in there.","Donald Trump","Candidate for president","Fox & Friends, June 2024")

# ---------------- 7 WHAT COMES NEXT
a("chapter","So, what comes next?",number=7,title="What Comes Next",dek="Three dates to watch")
a("timeline","Three dates to watch. Today. Christmas Eve. And January third.",title="Three dates to watch",events=[{"date":"Thu., Dec. 17","text":"The new law is on the books","cue":"Today"},{"date":"Thu., Dec. 24","text":"First 7-day clock could run out","cue":"Christmas"},{"date":"Sun., Jan. 3","text":"A new Congress","cue":"January"}])
a("photo","Today. The law is on the books. Victims and state attorneys general can now go to court.",file=PE+"thune_serio_1.jpg",focus_point=[0.6,0.35],fit="cover",caption="The Senate leader who *brought it to a vote* (file photo)",name="Sen. John Thune",role="Republican · majority leader",request="photo bank")
q("But Attorney General Todd Blanche has already warned about it. There's parts of the statute, he said, that we're going to have to fight in court.","There's parts of the statute that we're going to have to fight in court.","Todd Blanche","Attorney General","via Reuters, Dec. 17, 2026")
h("Christmas Eve. If a member of Congress sent a written request for the unredacted files today, the seven-day clock runs out on December twenty-fourth.","*Christmas* Eve.","If a request went in today","First possible 7-day deadline: December 24")
ph("And January third. A new Congress. Democrats take over the House Oversight Committee, and they have already promised to push for the full set of files.",PL+"capitolio_2.jpg","January 3: *a new Congress* (file photo)",(0.5,0.4))
h("Here's the twist.","Here's the *twist*.")
m("January third is also the day Thomas Massie leaves Congress. Trump wanted that seat, and he got it.","clip_03.mp4","Massie (second clip): walking or speaking to reporters at the Capitol, or another moment of the House floor debate, Dec 16-17",
  HL("Trump got the *seat*.","January 3, 2027","Massie's last day in Congress"),caption="Massie's last day: *January 3*",clip_start=4.0,source="C-SPAN")
h("But a president can run a primary against a congressman. He can't run one against a law.","You can't primary",upper=False,line2="a law.")
q("Thirteen months ago, he told Republicans to release the files, because we have nothing to hide.","… because we have nothing to hide.","Donald Trump","Truth Social","Nov. 16, 2025")
h("Now, a judge may get to check.","A judge may get",upper=False,line2="to check.")
ph("Christmas Eve is next. We'll be watching.",PL+"salao_oval_2.jpg" if False else PL+"capitolio_3.jpg","Christmas Eve *is next*. (file photo)",(0.5,0.4))
a("outro","",cta="Subscribe",note="Capitol Globe News") if False else None
json.dump({"meta":meta,"scenes":sc},open(os.path.join(H,"story.json"),"w"),ensure_ascii=False,indent=1)
w=sum(len(s["say"].split()) for s in sc); print(len(sc),"scenes",w,"words")
