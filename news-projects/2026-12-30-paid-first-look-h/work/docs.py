import os,re
from PIL import Image,ImageDraw,ImageFont
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','media')
def n(s): return re.sub(r'[^a-z0-9]','',s.lower())
SER='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
if not os.path.exists(SER): SER='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
def text(name,head,body,hl,src,W0=2000,H0=1300,fs=104):
    im=Image.new('RGB',(W0,H0),(250,248,241)); d=ImageDraw.Draw(im); f=ImageFont.truetype(SER,fs); g=ImageFont.truetype(SER,58)
    d.text((130,100),head,font=g,fill=(110,105,95)); d.line((130,195,W0-130,195),fill=(170,160,140),width=4)
    toks=body.split(); h=[n(x) for x in hl.split()]; idx=next(i for i in range(len(toks)) if [n(x) for x in toks[i:i+len(h)]]==h)
    pos=[];x=130;y=0;sp=d.textlength(' ',font=f);lh=int(fs*1.42)
    for t in toks:
        w=d.textlength(t,font=f)
        if x+w>W0-130: x=130;y+=lh
        pos.append((x,y,w)); x+=w+sp
    top=195+max(50,(H0-195-170-(y+lh))//2); assert top+y+lh<H0-110,(name,y)
    for i,t in enumerate(toks):
        x,yy,w=pos[i]; yy+=top
        if idx<=i<idx+len(h):
            last=i==idx+len(h)-1 or pos[i+1][1]!=pos[i][1]
            d.rectangle((x-6,yy+4,x+w+(6 if last else sp),yy+fs*1.24),fill=(255,226,60))
        d.text((x,yy),t,font=f,fill=(24,24,28))
    d.text((130,H0-105),src,font=ImageFont.truetype(SER,48),fill=(120,115,105)); im.save(os.path.join(M,name+'.png'))

O='Judge J. Paul Oetken · Opinion, December 29, 2026'; OS='The Intercept Media v. Trump, S.D.N.Y.'
text('q_horse','White House press secretary Karoline Leavitt · February 18, 2026','“It’s coming straight from the horse’s mouth. When you see it on Truth Social, you know it’s directly from President Trump.”','straight from the horse’s mouth','White House press briefing transcript',fs=120)
text('q_markets','Kevin McGurn, interim CEO, Trump Media · July 16, 2026','“Markets already move on Truth Social posts.”','Markets already move','Company statement, via CBS News',fs=150)
text('q_buy','President Trump · Truth Social, April 9, 2025, 9:37 a.m.','“THIS IS A GREAT TIME TO BUY!!! DJT”','GREAT TIME TO BUY','As quoted by the Associated Press',fs=150)
text('q_first','Agreement between Donald Trump and Trump Media · February 2024','“FIRST channel any and all social media communications and posts coming from a DJT Personal Profile to Truth Social”','FIRST channel any and all','As quoted in the court’s opinion',fs=112)
text('q_neg','Judge J. Paul Oetken · Hearing, October 7, 2026','“It’s a negligible delay to a human being.”','negligible delay','As quoted by Courthouse News',fs=150)
text('q_fdrq','Judge J. Paul Oetken · Hearing, October 7, 2026','“Well, President Roosevelt didn’t charge money for his fireside chats, did he?”','didn’t charge money','As quoted by Courthouse News',fs=140)
text('q_fdr','President Franklin D. Roosevelt · March 12, 1933','“I want to talk for a few minutes with the people of the United States about banking…”','with the people of the United States','First fireside chat · The American Presidency Project',fs=130)
text('q_fork',O,'“It seems doubtful that such a sophisticated news organization would fork over $100,000 per month for Truth API if its benefits were ‘entirely negligible’…”','fork over $100,000 per month',OS)
text('q_interest',O,'“The Court discerns no possible government interest in a scheme that provides personal profit for the President and no attendant financial benefit for the government.”','no possible government interest',OS)
text('q_evils','Legi-Tech v. Keiper · Appeals court, July 5, 1985','“The evils inherent in allowing government to create a monopoly over the dissemination of public information in any form seem too obvious to require extended discussion.”','too obvious to require extended discussion','766 F.2d 728 (2d Cir. 1985)')
text('q_precise',O,'“Today, the Court is confronted with that precise scheme.”','that precise scheme',OS,fs=150)
text('q_order',O+' · Draft terms','“…enjoined from posting… announcements containing governmental information… so long as ‘Truth API’ is in operation… and no free version of the content is available for Plaintiffs…”','no free version of the content',OS)
text('q_reach',O,'“…any injunction shall not reach the President at all…”','shall not reach the President at all',OS,fs=150)
text('q_title','United States District Court · Southern District of New York','THE INTERCEPT MEDIA, INC., et al., Plaintiffs, v. DONALD J. TRUMP, et al., Defendants. OPINION AND ORDER','OPINION AND ORDER','26-CV-6867 · December 29, 2026 · 69 pages',fs=120)
text('q_law','New York · Chapter 257, signed June 25, 1984','“…those entities which offer for sale the services of an electronic information retrieval system which contains data relating to the proceedings of the legislature.”','those entities which offer for sale','The excluded buyers · quoted in Legi-Tech v. Keiper')
from PIL import Image as I
a=I.open(os.path.join(M,'..','work','art.jpg'));k=2048/2000
a.crop([int(v*k) for v in (715,325,1275,1000)]).resize((1680,2025),I.LANCZOS).save(os.path.join(M,'mic.jpg'),quality=94)
text('q_stake',O,'“Today, those shares are worth approximately $1 billion and represent approximately 41.4% ownership stake in the company—the largest minority stake in Trump Media.”'.replace('are worth approximately $1 billion and ','… '),'approximately 41.4% ownership stake',OS)
text('q_foot',O+' · Footnote 3','“To the extent that any of these Truths are deleted… viewers may access them by subscribing to Truth API for $100,000 per month.”','by subscribing to Truth API',OS)
text('q_carve',O,'“…but President Trump has not regularly exercised that carveout since returning to office.”','has not regularly exercised',OS,fs=130)
text('q_17','Article cited by the plaintiffs · quoted in the opinion','“…approximately 17 seconds, with differences longer than 30 seconds observed in sample data.”','approximately 17 seconds',OS,fs=130)
text('q_weap','Trump Media & Technology Group · December 29, 2026','“…left-wing activists continue to wrongfully weaponize the courts in an attempt to censor the president and harm our shareholders.”','weaponize the courts','Statement to Reuters',fs=112)
