import json,os,sys
PR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
have=lambda f: os.path.exists(os.path.join(PR,f)); B='bank:'; S=[]; FINAL='--final' in sys.argv
def add(**k): S.append(k)
def doc(f,say,k,h,cap='Original wording, set for the screen',**x): add(type='document',layout_h=x.pop('layout_h','side'),file=f'media/{f}.png',focus_point=[.5,.5],kicker=k,headline=h,caption=cap,say=say,**x)
def bank(st,say,k,h,cap,fp=None,**x): add(type='photo',file=B+st,kicker=k,headline=h,caption=cap+' (file photo)',focus_point=fp or [.5,.4],say=say,**x)
def img(n,req,say,k,h,cap,fb,fp=None,credit='',**x):
    f=f'media/img_{n:02d}.jpg'
    if have(f) or not FINAL: add(type='photo',file=f,request=req,kicker=k,headline=h,caption=cap+' (file photo)',credit=credit,focus_point=fp or [.5,.3],say=say,**x)
    else: bank(fb[0],say,k,h,fb[1],**x)
def clip(n,req,say,k,h,fb,cs=0,**x):
    f=f'media/clip_{n:02d}.mp4'
    if have(f) or not FINAL: add(type='video',file=f,request=req,kicker=k,headline=h,clip_start=cs,say=say,**x)
    else: bank(fb[0],say,k,h,fb[1],**x)
def txt(k,h,say,items=None,**x): add(type='headline',kicker=k,headline=h,say=say,**({'items':items} if items else {}),**x)
CR='Illustration · file photos'
H='“It’s coming straight from the horse’s mouth.”'
if have('media/clip_00.mp4') or not FINAL:
    add(type='video',file='media/clip_00.mp4',sound=True,say='',clip_start=float(os.environ.get('CS0',0.85)),hold=float(os.environ.get('H0',4.85)),kicker='KAROLINE LEAVITT · WHITE HOUSE · FEB. 18, 2026',headline=H,request='COLD OPEN, WITH SOUND, 7-10 s: Karoline Leavitt at the White House podium, Feb 18 2026: "It\'s coming straight from the horse\'s mouth. When you see it on Truth Social, you know it\'s directly from President Trump."')
else: doc('q_horse','“It’s coming straight from the horse’s mouth. When you see it on Truth Social, you know it’s directly from President Trump.”','KAROLINE LEAVITT · FEB. 18, 2026','“Straight from the horse’s mouth”')
add(type='collage',file=B+'bolsa_nova_york_1',people=[{'file':B+'trump_debochado_2'},{'file':B+'oetken_local'}],kicker='THE PRESIDENT AND THE JUDGE',headline='The price of hearing Trump *first*',credit=CR,menu_bait=['Deleted posts','Secret handshake'],
 say="That was the White House in February, explaining how to read the president's posts. Five months later, his company put a price on seeing them first.")
add(type='stat',value=100,prefix='$',suffix='K',label='Per month',sub='Top price for the paid feed',menu='$100,000 a month',say="One hundred thousand dollars a month. That is what a trading firm can pay to get the president's posts before you do.")
bank('notas_dolar_1',"At least a dozen companies are apparently paying sixty to a hundred thousand each, a federal judge says.",'The customers','“At least a dozen companies”','US dollars')
clip(3,'8-12 s, muted: President Trump speaking about the Cuba strikes, Dec 28 or 29 2026 (White House video)',"And this week it got serious. On Monday, he used that site to announce strikes on Cuba.",'December 28, 2026','He posted it first. Then he spoke',('trump_discursando_1','President Trump'),0,)
doc('q_title',"On Tuesday, that judge ruled the paid feed likely violates the Constitution. But he has not ordered it to stop.",'TUESDAY, DECEMBER 29','“Likely” unconstitutional. Still running','Opinion, title page',menu='Tuesday’s ruling')
txt('THE QUESTION','Can anybody make it stop?',"So here is the question. If selling the first look is probably unconstitutional, can anybody actually make it stop?",file=B+'salao_oval_1',menu='Can anyone stop it?')
doc('q_horse',"Keep one phrase from that clip in your head. The horse's mouth. We will need it at the end.",'February 18, 2026','Remember the horse’s mouth',layout_h='below')
# how it started
add(type='us_map',title='July 16, 2026: a new product in Florida',highlight=[{'name':'Florida','color':'red','label':'FLORIDA','sub':'Sarasota'}],focus=['Florida','Georgia','Alabama','South Carolina'],menu='A new product',say="It starts on a Thursday, July sixteenth, in Florida. Trump Media, the company behind Truth Social, announces a new product. It is called Truth API.")
txt('TRUTH API','A private wire',"Think of it as a private wire. It takes posts from ten of the biggest accounts on the site, and feeds them straight into a customer's computers.",['Ten top accounts','Straight into the customer’s computers'],menu='The private wire')
txt('WHOSE POSTS?','The president. The vice president. The White House',"The president is on that list. So is the vice president, JD Vance. And so is the White House itself.",file=B+'vance_trump_discursando_1',menu='Whose posts?')
doc('q_markets',"And the company was not shy about why. Markets already move on Truth Social posts, said its interim chief, Kevin McGurn.",'The sales pitch','“Markets already move”','Statement, July 16, 2026',menu='The sales pitch')
add(type='bars',title='One year, in dollars',sub='One subscription at full price vs. the president’s salary',prefix='$',suffix='M',decimals=1,items=[{'label':'President’s salary','value':0.4},{'label':'One subscription','value':1.2,'highlight':True}],menu='$1.2 million',say="Now do the math. One customer at full price pays one point two million dollars a year. The president's salary is four hundred thousand.")
doc('q_stake',"But this money does not go to the government. It goes to the company. And its biggest shareholder, with about forty-one percent, is Donald Trump.",'Where the money goes','To his company, not the government','From the 69-page opinion',menu='41.4 percent')
bank('trump_discutindo_1',"His shares sit in a trust. He is the only beneficiary. And the only trustee is his son, Donald Trump Junior.",'The trust','One beneficiary. One trustee','Donald Trump',menu='The trust')
txt('WHY PAY FOR SECONDS?','April 9, 2025',"So why would anybody pay that much for a head start? Go back to April ninth, twenty twenty-five.",file=B+'trump_discursando_1',menu='Why pay for seconds?')
add(type='quote',speaker='Donald Trump',role='Truth Social · April 9, 2025 · 9:37 a.m.',avatar=B+'trump_gritando_2',avatar_focus=[.5,.35],text='THIS IS A GREAT TIME TO BUY!!! DJT',menu='“Great time to buy”',say="At nine thirty-seven in the morning, Trump posts this. This is a great time to buy.")
add(type='stat',value=9.5,decimals=1,prefix='+',suffix='%',label='S&P 500',sub='April 9, 2025, after he paused most tariffs',menu='Up 9.5 percent',say="Less than four hours later, he announces a pause on most of his new tariffs. And the S and P five hundred closes up nine and a half percent. The White House said he was reassuring the public.")
bank('bolsa_nova_york_1',"There was no paid feed that day. But the lesson was hard to miss. When that account posts, seconds can be worth a lot of money.",'The lesson','Seconds are worth money','New York Stock Exchange')
txt('COMING UP','One name on the customer list',"This is Capitol Globe News. Subscribe, because the judge in this case started out skeptical that anyone was really harmed. And then came news of who was paying.",menu='Who was paying?')
# lawsuit
clip(4,'8-12 s, muted: Sen. Elizabeth Warren at the Senate Banking Committee, Aug 6 2026 (Senate Banking Committee webcast)',"On July twenty-eighth, two Democratic senators, Elizabeth Warren and Adam Schiff, ask the government's market police, the SEC, to investigate.",'SEN. ELIZABETH WARREN · SENATE HEARING, AUGUST','Two senators write to the SEC',('capitolio_3','US Capitol'),0,menu='The senators’ letter')
txt('AUGUST 2026','Live on the 1st. Sued on the 12th',"On August first, the feed goes live anyway. Eleven days later, somebody sues.",['August 1: the feed goes live','August 12: the lawsuit'],menu='Somebody sues')
txt('WHO SUED','Not a bank. Not a trader',"Not a bank. Not a trading firm. Two nonprofits from the news business: The Intercept, and the Freedom of the Press Foundation.",['The Intercept','Freedom of the Press Foundation'],file=B+'sala_imprensa_casa_branca_ia_1',menu='The two who sued')
txt('THEIR PROBLEM','They can’t pay. They won’t pay',"Their problem was simple. Covering this president means covering his posts. And they told the court they can't afford the feed, and wouldn't buy it if they could.")
txt('ALSO IN THE PACKAGE','The posts he deleted',"And there was something else in the package. An archive of posts that were deleted or changed, going back to twenty twenty-two. If a post disappears for you, a customer can still pull it up.",['Deleted posts','Edited posts','Back to 2022'],file=B+'trump_careta_1',menu='The deleted posts')
doc('q_first',"Then a contract came into the case. In February of twenty twenty-four, Trump made a deal with his own company. New posts go to Truth Social first. Then he waits six hours before putting them anywhere else.",'The contract','First. Then wait six hours','Agreement quoted in the court’s opinion',menu='The six-hour contract')
add(type='bars',title='Where the president posts',sub='Jan. 1 to Aug. 8, 2026 · more than 4,000 on Truth Social',items=[{'label':'Truth Social','value':4000,'highlight':True},{'label':'Meta','value':160},{'label':'X','value':18}],menu='4,000 to 18',say="The deal has an exception for government and politics. But he has not regularly used it. By early August, he had more than four thousand posts this year on Truth Social. On X, he had eighteen.")
# hearing
add(type='us_map',title='October 7, 2026: a courtroom in Manhattan',highlight=[{'name':'New York','color':'blue','label':'NEW YORK','sub':'Manhattan'}],focus=['New York','Pennsylvania','New Jersey','Connecticut'],menu='The courtroom',say="So on October seventh, everybody meets in a federal courtroom in Manhattan. And one man has to decide what a head start is worth.")
img(1,'Photo of U.S. District Judge J. Paul Oetken (official or public event photo)',"Judge Paul Oetken. He went to high school in Iowa. He clerked at the Supreme Court. President Obama picked him, and the Senate confirmed him eighty to thirteen.",'Judge J. Paul Oetken','He once clerked at the Supreme Court','Judge J. Paul Oetken',('capitolio_2','US Capitol'),credit='US Courts',menu='The judge')
doc('q_neg',"And at first, he sounds skeptical that a few seconds hurt anybody. It's a negligible delay to a human being, he says.",'October 7, 2026','“A negligible delay”','Hearing, via Courthouse News',menu='“Negligible”')
txt('THE GOVERNMENT’S ARGUMENT','Every president has his way',"Trump's lawyer from the Justice Department, Brantley Mayers, reaches for history. Presidents are often known by the way they communicate, he says. Roosevelt had his radio talks. President Trump uses Truth Social.",['Roosevelt: radio','Kennedy: television','Trump: Truth Social'],file=B+'salao_oval_2',menu='Roosevelt’s radio')
doc('q_fdrq',"So the judge takes him up on Roosevelt. Well, he says, President Roosevelt didn't charge money for his fireside chats, did he?",'The judge’s question','“Did he?”','Hearing, via Courthouse News',menu='The question')
add(type='photo',file='media/mic.jpg',kicker='March 12, 1933 · 10 p.m.',headline='The banks are closed',caption='Microphone (illustration)',focus_point=[.5,.4],say="March twelfth, nineteen thirty-three. The country's banks are closed. Roosevelt has been president for eight days. And at ten at night, he goes on the radio.",menu='March 12, 1933')
doc('q_fdr',"I want to talk for a few minutes, he says, with the people of the United States. All of them. At the same time.",'The first fireside chat','“With the people”','The American Presidency Project')
txt('THE COMEBACK','You had to buy a radio',"Mayers did have a comeback. A radio cost money too. But Roosevelt himself, he agreed, did not charge for the speech. And the judge went home without deciding.")
# turn
txt('REUTERS · OCTOBER 29, 2026','A name comes out: Bloomberg',"Then, three weeks later, Reuters names one of the companies signed up for the feed, citing people with direct knowledge. It is Bloomberg.",['Bloomberg','Susquehanna International Group','Jump Trading'],menu='The name')
txt('WHY IT MATTERS','Bloomberg is in the news business',"Bloomberg sells news. The Intercept publishes news. So now it was not only traders buying a head start. It was another newsroom. And remember that word, negligible?",['Bloomberg: signed up, Reuters reports','The Intercept: says it can’t'])
add(type='bars',title='How big is the head start?',sub='In milliseconds · the court has not settled it',suffix=' ms',items=[{'label':'Government says','value':50},{'label':'Cited article','value':17000,'highlight':True}],menu='50 ms or 17 seconds?',say="Because the two sides could not even agree on the size of the head start. The government says fifty milliseconds at most. An article cited by the other side says about seventeen seconds. Sometimes more than thirty.")
doc('q_fork',"The judge did not settle on an exact number. But he refused to credit the company's fifty milliseconds. And then he looked at the bill. It seems doubtful, he wrote, that such a sophisticated news organization would fork over one hundred thousand dollars a month if the benefits were entirely negligible.",'December 29, 2026','He looked at the bill','From the 69-page opinion',menu='He looked at the bill')
# ruling
bank('trump_serio_3',"And look at when that ruling landed. On Monday, December twenty-eighth, Trump announces the attack on Cuba in a post. One of the groups suing him says paying customers learned about it first. We have not found independent confirmation of that.",'Monday, December 28','Who knew first?','President Trump',[.5,.3],menu='The Cuba post')
doc('q_interest',"The very next day, the ruling comes out. Sixty-nine pages. The court, he writes, discerns no possible government interest in a scheme that provides personal profit for the president, and no financial benefit for the government.",'The next day','“No possible government interest”','From the 69-page opinion',menu='Sixty-nine pages')
txt('PAGE ONE','A fight about a computer',"But the strangest thing is on page one. He builds this ruling on a forgotten fight from Albany, New York. A fight about a computer.",photo=False,menu='A forgotten fight')
add(type='us_map',title='1984: Albany puts its bills in a computer',highlight=[{'name':'New York','color':'blue','label':'ALBANY','sub':'State Legislature'}],focus=['New York','Vermont','Massachusetts','Pennsylvania'],menu='Albany, 1984',say="Nineteen eighty-four. New York's legislature has put the text of its pending bills into a computer. And it is selling subscriptions.")
txt('LEGI-TECH','“No”',"A California company called Legi-Tech wants to sign up. It is ready to pay. And New York says no. The trial program is not taking anybody new.",['Ready to pay','“Not accepting any new applicants”'],menu='New York says no')
doc('q_law',"So Legi-Tech sues. And the state passes a new law. It can sell to anybody it likes, except companies offering the same kind of service. That December, Legi-Tech loses.",'June 1984','They change the law','Chapter 257, Laws of 1984',menu='They change the law')
doc('q_evils',"But it appeals. And in July of nineteen eighty-five, three judges send the case back with a warning. The evils of a government monopoly on public information, they write, seem too obvious to require extended discussion.",'July 5, 1985','“Too obvious”','Legi-Tech v. Keiper',menu='The warning')
doc('q_precise',"The judge who wrote that was Ralph Winter, a Reagan appointee. Forty-one years later, Oetken opens with his line. And then he adds: today, the court is confronted with that precise scheme.",'Forty-one years later','“That precise scheme”','Opinion, page one',menu='41 years later')
# to be fair
txt('TO BE FAIR','“A private commercial decision”',"To be fair, the other side has a real argument. The government says this was a private commercial decision by a company, not by the president. The company says selling fast data to traders is common. And the posts are still free to read.",['A business decision, the government says'],file=B+'trump_sorrindo_4',menu='To be fair…')
bank('casa_branca_1',"The White House calls the ruling an outrageous intrusion by an activist judge. It says it will appeal, and is confident it will prevail. Trump Media says left-wing activists are weaponizing the courts to censor him.",'The White House','“An outrageous intrusion”','The White House',menu='The White House answers')
txt('WHAT WE DON’T KNOW','Three blanks',"And there is a lot nobody outside knows yet. The full list of customers. The real size of the head start. And whether anyone made money from it.",['Who all the customers are','How big the head start is','Whether anyone cashed in'],menu='Three blanks')
# answer
doc('q_reach',"So, can anybody make it stop? Maybe. But not the way you might think. The judge says his order will not reach the president at all.",'So, can anyone stop it?','Not him. The people around him','From the 69-page opinion',menu='The honest answer')
doc('q_order',"It would go after the aides and offices that post for him. If the paid feed stays on, they could not put government news on Truth Social unless the two groups that sued can see it free, at the same moment.",'The draft order','Free, at the same moment','Draft terms in the opinion',menu='The draft order')
txt('THE SMALLER VERSION','Two free subscriptions',"And there is a much smaller version. He could just order the company to give those two groups the feed for free. They would be even with Wall Street. You would still be waiting.",['The two who sued: free access','Everybody else: no change'],menu='Two free passes')
txt('A WARNING FROM 2017','They won. Then it vanished',"History has a warning, too. In twenty seventeen, seven people sued Trump for blocking them on Twitter. They won. They won again on appeal. Then he left office, and the Supreme Court wiped that ruling off the books.",['2018: they win','2019: they win again','2021: ruling erased'],file=B+'suprema_corte_2',menu='The Twitter case')
txt('WATCH THIS DATE','January 3',"So watch three dates. January third. Democrats take over the House. One of them, Jamie Raskin, opened his own investigation in July. Now his side gets the power to subpoena.",['Democrats take the House','Subpoena power'],file=B+'plenario_camara_1',menu='January 3')
txt('WATCH THIS DATE','January 15',"January fifteenth. Both sides have to tell the judge how far his order can go.",['Final briefs on the order'],file=B+'suprema_corte_1',menu='January 15')
txt('WATCH THIS DATE','January 29',"And January twenty-ninth. That is the deadline for Trump Media to turn over evidence to the people who sued. How fast is the feed? Which other news companies pay? Some of that could end up in public.",['How fast is the feed?','Which news companies pay?'],menu='January 29')
txt('OPINION','Nobody sent the front row a bill',"My take? Roosevelt had a frightened country leaning in to its radios. And nobody thought of sending the front row a bill.",file='media/mic.jpg')
add(type='headline',kicker='PICK A SIDE',headline='Should his company sell the first look?',choices=['Fair business','Not his to sell'],file=B+'casa_branca_2',say="So pick a side in the comments. Should a president's company be allowed to sell the first look at his posts? Fair business, or not his to sell?")
doc('q_horse',"The White House was right about one thing. It comes straight from the horse's mouth. For a hundred thousand a month, you just get to stand closer.",'February 18, 2026','“Straight from the horse’s mouth”',layout_h='below')

def find(k):
    n=[i for i,x in enumerate(S) if k in x['say']]; assert len(n)==1,(k,n); return n[0]
def split(at,first,second):
    i=find(at); a,b=S[i]['say'].split(at); b=at+b; old=S[i]
    x=dict(first or old); y=dict(second or old)
    if first is None: x=dict(old)
    if second is None:
        y=dict(old); x.setdefault('menu',old.get('menu','')); y.pop('menu',None)
    x['say']=a.strip(); y['say']=b.strip(); S[i:i+1]=[x,y]
def D(f,k,h,cap,**x): return dict(type='document',layout_h=x.pop('layout_h','side'),file=f'media/{f}.png',focus_point=[.5,.5],kicker=k,headline=h,caption=cap,**x)
def T(k,h,items=None,**x): return dict(type='headline',kicker=k,headline=h,**({'items':items} if items else {}),**x)
def PH(f,k,h,cap,fp=None,**x): return dict(type='photo',file=f,kicker=k,headline=h,caption=cap+' (file photo)',focus_point=fp or [.5,.35],**x)
split("The White House said he was reassuring",None,PH(B+'trump_serio_2','The White House answer','“Reassure the markets”','Donald Trump',[.5,.3]))
split("If a post disappears",None,D('q_foot','Footnote 3','Deleted for you. Not for them','From the 69-page opinion'))
split("New posts go to Truth Social first",PH(B+'trump_sorrindo_2','February 2024','A deal with his own company','Donald Trump',menu='The six-hour contract'),None)
split("By early August",D('q_carve','The exception','He could post anywhere','From the 69-page opinion',menu='The exception'),None)
split("President Obama picked him",None,dict(type='votes',chamber='US Senate · July 18, 2011',title='J. Paul Oetken, U.S. District Judge',yes=80,no=13,labels=['Yes','No'],result='Confirmed'))
split("Presidents are often known",PH(B+'salao_oval_2','The government’s lawyer','He reaches for history','Oval Office',[.6,.55],menu='Roosevelt’s radio'),T('THE GOVERNMENT’S ARGUMENT','Every president has his way',['Roosevelt: radio','Kennedy: television','Trump: Truth Social']))
split("And remember that word",None,D('q_neg','Remember?','“Negligible”','Hearing, via Courthouse News',layout_h='below'))
split("An article cited by the other side",T('THE GOVERNMENT’S NUMBER','50 milliseconds, at most',['That is one-twentieth of a second'],menu='50 ms or 17 seconds?'),D('q_17','The other number','About 17 seconds','Quoted in the opinion'))
split("And then he looked at the bill",dict(type='photo',file='media/judge_close.jpg',kicker='Judge J. Paul Oetken',headline='He didn’t credit the 50 milliseconds',caption='Judge J. Paul Oetken (file photo)',credit='US Courts',focus_point=[.5,.3],layout_h='side'),None)
split("One of the groups suing him says",dict(type='photo',file='media/fr_cuba.jpg',kicker='Monday, December 28',headline='The post came first',caption='President Trump, Dec. 28, 2026',credit='The White House',focus_point=[.5,.4],menu='The Cuba post'),None)
split("The court, he writes",D('q_title','Tuesday, December 29','Sixty-nine pages','Opinion, title page',menu='Sixty-nine pages'),None)
split("It can sell to anybody",T('JUNE 1984','Legi-Tech sues. The state answers',menu='They change the law'),None)
split("The evils of a government monopoly",T('JULY 5, 1985','Three judges send it back',['Legi-Tech loses in December 1984','It appeals','The case goes back, with a warning'],menu='The warning'),None)
split("And then he adds",T('THE MAN WHO WROTE THAT','Ralph Winter, a Reagan appointee',['1985: Winter’s line','2026: Oetken opens with it'],menu='41 years later'),None)
split("The company says selling fast data",None,T('TO BE FAIR','The company’s side',['Common in the business, it says','The posts are still free to read'],file=B+'notas_dolar_1'))
split("Trump Media says left-wing",None,D('q_weap','Trump Media','“Weaponize the courts”','Statement to Reuters'))
split("If the paid feed stays on",T('WHO IT WOULD REACH','The people who post for him',['Aides Dan Scavino and Natalie Harp','Two White House offices'],menu='The draft order'),None)
split("They would be even with Wall Street",None,T('AND EVERYBODY ELSE?','You would still be waiting',['The two who sued: free access','Everybody else: no change']))
S[find("could just order the company")]['items']=['Free access for the two who sued']
split("Then he left office",T('A WARNING FROM 2017','Blocked on Twitter',['Seven people sue','2018: they win','2019: they win again'],menu='The Twitter case'),T('APRIL 2021','They won. Then it vanished',['He had left office','The ruling: erased'],file=B+'suprema_corte_2'))
split("One of them, Jamie Raskin",None,T('OPENED IN JULY','Raskin’s investigation',['Now with subpoena power'],file=B+'plenario_camara_2'))
S[find("Democrats take over the House")]['items']=['Democrats take over the House']
S[find("means covering his posts")]['file']='media/fr_leavitt.jpg'
for x in S:
    for k in [k for k,v in x.items() if v=='' and k!='say']: x.pop(k)
meta=dict(channel='Capitol Globe News',template='politics',brand='#C8102E',title='The price of hearing Trump first',category='Courts',published_at='2026-12-29T17:00-05:00',new_development='Dec 29 ruling: Judge Oetken finds paid early access to Trump posts likely unconstitutional',evergreen=True,date='Dec 30, 2026',music=False,captions=False,partisan=False,hook_type='contrast',target_seconds=600,ticker=['Judge: paid first look likely unconstitutional','Next deadline January 15'],thumb=dict(text='FREE IN 1933|$100,000 A MONTH NOW',tag='COURTS'))
json.dump(dict(meta=meta,scenes=S),open(os.path.join(PR,'story.json'),'w'),indent=1,ensure_ascii=False)
print(len(S),'scenes',sum(len(s['say'].split()) for s in S),'words')
