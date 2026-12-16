import json,os
B="/root/.claude/plugins/synced/2b8aee35-9d28-40a6-854a-7b6ba85d9b62_2da7b384-bcc5-4438-9bf3-a00f30aff9dc/news-video-studio/skills/news-video/assets/photo-bank/"
have=lambda f: os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),f))
ICE="Photo: U.S. Immigration and Customs Enforcement"
sc=[]
if have("media/clip_01.mp4"):
    clip=json.load(open("clip.json")) if have("clip.json") else {}
    sc.append({"type":"video","file":"media/clip_01.mp4","sound":True,"say":"","clip_start":clip.get("start",0),"hold":clip.get("hold",5),
      "kicker":clip.get("kicker","US Attorney Aaron Reitz · Wednesday"),"headline":clip.get("headline","“We will sue you”"),"credit":clip.get("credit","U.S. Attorney's Office, SDTX"),"request":"clip"})
sc+=[
{"type":"us_map","title":"Houston sued over ICE limits","highlight":[{"name":"Texas","color":"red","label":False}],"focus":["Texas"],"markers":[{"name":"Houston"}],
 "say":"The Justice Department sued America's fourth-largest city today, and warned every other city it could be next."},
{"type":"photo","file":B+"places/agentes_ice_rua_1.jpg","focus_point":[0.55,0.45],"layout":"framed","kicker":"Immigration","headline":"When can a cop call ICE?","caption":"ICE officers (file photo)","credit":ICE,
 "say":"The city is Houston. And the fight is over one question: when can a cop call ICE?"},
{"type":"document","doc_title":"WHAT THE ORDER DOES","doc_source":"Our summary · Executive Order 1-74, Nov. 6, 2026","lines":["Signed by Mayor John Whitmire","Limits when Houston police","can contact ICE","Effective immediately"],"highlight":[1,2],"kicker":"November 6, 2026","headline":"Houston's new rule","dek":"Summary of the order",
 "say":"Last month, Democratic Mayor John Whitmire signed an order limiting when Houston police can contact immigration agents."},
{"type":"photo","file":B+"places/viatura_policial_ia_1.jpg","focus_point":[0.55,0.45],"layout":"framed","kicker":"What the lawsuit says","headline":"No arrest, no call to ICE","caption":"Police car (illustration)","credit":"Illustration",
 "say":"The lawsuit says if an officer stops someone with an ICE civil warrant, then lets them go, that officer may not tell ICE."},
{"type":"bars","title":"Houston police and ICE in 2026","items":[{"label":"Referred to ICE","value":170,"highlight":True},{"label":"Taken into ICE custody","value":50},{"label":"Charged or convicted","value":23}],"source":"US v. City of Houston, complaint (approx.)",
 "say":"Before the order, Houston police made about 170 referrals to ICE this year. ICE took 50 people into custody. Twenty-three had criminal charges, convictions, or both."},
{"type":"stat","value":0,"from":0,"label":"People turned over to ICE since the order","sub":"According to the lawsuit","icon":"block","color":"red","source":"US Justice Department",
 "say":"Since the order? The government says zero."},
{"type":"quote","text":"Bad policy and bad law.","speaker":"Aaron Reitz","role":"US attorney, Southern District of Texas, Dec. 16","source":"AP, Axios",
 "say":"US Attorney Aaron Reitz calls it bad policy and bad law. He argues cities can't forbid officers from sharing information with ICE."},
]
if have("media/img_01.jpg"):
    sc.append({"type":"photo","file":"media/img_01.jpg","focus_point":[0.52,0.4],"layout":"framed","kicker":"Mayor John Whitmire","headline":"“We're not ICE”","caption":"Mayor John Whitmire (file photo)","credit":"Ed Uthman, CC BY 2.0","request":"Whitmire",
     "say":""})
else:
    sc.append({"type":"quote","text":"I stand by my executive order because it's working.","speaker":"John Whitmire","role":"Mayor of Houston, Dec. 16","source":"Statement, via Courthouse News","say":""})
sc[-1]["say"]="The mayor isn't backing down. He says: I stand by my executive order because it's working."
if sc[-1]["type"]=="quote": sc[-1]["text"]="I stand by my executive order because it's working and improving Houston's public safety."
sc+=[
{"type":"timeline","title":"Whitmire's U-turns","events":[{"date":"Apr 8","text":"Votes for limits on ICE help","cue":"voted"},{"date":"Apr","text":"Abbott threatens $110 million","cue":"Governor"},{"date":"Apr 22","text":"Softer version passes, 13–4","cue":"softer"}],
 "say":"But here's the twist. In April, this same mayor voted to limit police work with ICE, then pushed through a softer version after Governor Greg Abbott threatened to pull 110 million dollars."},
{"type":"headline","kicker":"November 2026","headline":"Abbott loses. Three days later, the order.","dek":"“Elections matter,” the mayor said","icon":"how_to_vote","color":"red",
 "say":"Then in November, Abbott lost his election. Three days later, the mayor signed the order. Elections matter, he said."},
{"type":"photo","file":B+"places/agentes_ice_prisao_1.jpg","focus_point":[0.5,0.45],"layout":"framed","kicker":"What happens next","headline":"A federal judge decides","caption":"ICE arrest (file photo)","credit":ICE,
 "say":"Now it goes to a federal judge, and courts have already thrown out several similar lawsuits, including one against Denver. Many are on appeal."},
{"type":"collage","file":B+"places/casa_branca_2.jpg","tint":"red","people":[{"file":"bank:trump_serio_1"}],"kicker":"Our take","headline":"Courage, right on schedule","dek":"And Washington loves local control, until it doesn't","credit":"Illustration · file photos",
 "say":"So the mayor found his courage right after the votes were counted. And Washington loves local control, right up until a city uses it."},
{"type":"versus","title":"Should a city be able to stop its police from calling ICE?","left":{"title":"YES","color":"blue","points":["Police enforce local law"]},"right":{"title":"NO","color":"red","points":["Federal law comes first"]},
 "say":"Should a city be able to stop its police from calling ICE? Yes or no? Tell us below. Follow for updates."},
]
m={"channel":"Capitol Globe News","template":"politics","brand":"#C8102E","title":"Trump administration sues Houston over ICE","lower":"Trump administration sues Houston over ICE limits","category":"Immigration","published_at":"2026-12-16T13:06-05:00","date":"Dec 16, 2026","time":"6:20 PM ET","short":True,"target_seconds":95,"hook_type":"stakes",
"ticker":["Justice Department sues Houston over limits on police contact with ICE","Supreme Court to hear Justice Department appeal in E. Jean Carroll case","House fails to advance $1.15 trillion defense policy bill","Minnesota charges Border Patrol agent with murder in Alex Pretti shooting","Trump deposition in BBC lawsuit set for Jan. 19"],
"thumb":{"text":"HOUSTON SUED OVER ICE","highlight":"HOUSTON","tag":"IMMIGRATION","photo":B+"places/agentes_ice_rua_1.jpg","focus_point":[0.55,0.45]},"caption_keywords":["Houston","ICE","Whitmire"]}
json.dump({"meta":m,"scenes":sc},open("story.json","w"),indent=1,ensure_ascii=False)
