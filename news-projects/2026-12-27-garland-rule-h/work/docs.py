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
G='Sen. Mitch McConnell · Senate floor, March 16, 2016'; S='Text: republicanleader.senate.gov'
text('q_new','Statement of Sen. Mitch McConnell · February 13, 2016','“The American people should have a voice in the selection of their next Supreme Court Justice. Therefore, this vacancy should not be filled until we have a new president.”','should not be filled until we have a new president','Text of the statement, via CBS News')
text('q_consent',G,'“It is a President’s constitutional right to nominate a Supreme Court justice and it is the Senate’s constitutional right to act as a check on a President and withhold its consent.”','withhold its consent',S)
text('q_voice',G,'“Give the people a voice in the filling of this vacancy.”','Give the people a voice',S,fs=140)
text('q_proud','Sen. Mitch McConnell · Kentucky, August 6, 2016','“One of my proudest moments was when I looked Barack Obama in the eye and I said, ‘Mr. President, you will not fill the Supreme Court vacancy.’”','you will not fill the Supreme Court vacancy','As quoted by CBS News')
text('q_unlikely','Sen. Mitch McConnell on a 2024 vacancy · June 14, 2021','“So I think it’s highly unlikely. In fact, no, I don’t think either party, if it were different from the president, would confirm a Supreme Court nominee in the middle of an election.”','I don’t think either party','The Hugh Hewitt Show, via National Review')
text('q_wait','Sen. Mitch McConnell on a 2023 vacancy · June 14, 2021','“Well, we’d have to wait and see what happens.”','wait and see','The Hugh Hewitt Show, via NBC News',fs=150)
text('q_trump','President Trump · Truth Social, December 8, 2026','“The Senate must get All of my Judges approved, IMMEDIATELY.”','IMMEDIATELY','As quoted by the Daily Caller',fs=140)
text('q_kaine','Sen. Tim Kaine, D-Virginia · December 2026','“My future practice will be what it has been, which is case by case. I’m not a ‘no’ on everybody.”','I’m not a ‘no’ on everybody','As quoted by Politico, Dec. 23, 2026',fs=120)
text('q_session','NLRB v. Noel Canning · Supreme Court, 2014','“…the Senate is in session when it says it is…”','in session when it says it is','573 U.S. 513 (2014)',fs=150)
