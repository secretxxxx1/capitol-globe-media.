#!/usr/bin/env python3
"""Builds story.json for the Dec 9, 2026 documentary on third-country deportations."""
import json, os

B = "/root/.claude/plugins/synced/2b8aee35-9d28-40a6-854a-7b6ba85d9b62_2da7b384-bcc5-4438-9bf3-a00f30aff9dc/news-video-studio/skills/news-video/assets/photo-bank/"
HERE = os.path.dirname(os.path.abspath(__file__))

def bank(f):
    return B + f

S = []
def add(**k):
    S.append(k)

# ---------------- COLD OPEN ----------------
add(type="title", kicker="Documentary", headline="Deported to a country they never knew",
    dek="From a container in Djibouti to the Supreme Court", icon="flight",
    say="On May twentieth, twenty twenty-five, a deportation flight left the United States with eight men on board. They came from Cuba, Laos, Mexico, Myanmar, Vietnam and South Sudan. The plane was headed for South Sudan. For seven of them, it was not home.")
add(type="photo", file="media/img_07.jpg", focus_point=[0.5, 0.5], layout="full",
    caption="Deportation flight boarding (file photo)", credit="University of Washington Center for Human Rights",
    say="The next day, a federal judge in Boston ruled the flight was, quote, unquestionably violative of this court's order. The men ended up at a U.S. military base in Djibouti, in the Horn of Africa, held for weeks in a converted shipping container.")
add(type="headline", kicker="Today · Dec. 9, 2026", headline="Now it's at the Supreme Court",
    dek="More than 25,000 sent to countries not their own (court filings)", icon="gavel",
    say="Today, that fight reached the Supreme Court. The answer will shape a policy that, according to court filings, has already sent more than twenty-five thousand people to countries that are not their own, and decide what happens to everyone who comes next.")
add(type="bullets", title="In this documentary",
    items=[{"text": "Why the government says it needs third countries", "cue": "why"},
           {"text": "How one flight to Africa became a Supreme Court case", "cue": "flight"},
           {"text": "What the justices signaled today", "cue": "justices"}],
    say="This is the story of third-country deportations. Why the Trump administration says it needs them. How one flight to Africa turned into a Supreme Court case. And what the justices signaled in court today.")

# ---------------- CHAPTER 1 ----------------
add(type="chapter", number=1, title="Nobody Will Take Them Back", dek="The problem behind the policy",
    say="Chapter one. Nobody will take them back.")
add(type="collage", file=bank("places/casa_branca_2.jpg"), tint="blue", layout="right",
    people=[{"file": "bank:trump_serio_1"}],
    kicker="January 2025", headline="A promise of mass deportations", dek="Trump returns to the White House",
    credit="Illustration · file photos",
    say="When Donald Trump returned to the White House in January twenty twenty-five, he promised the largest deportation operation in American history. But his officials quickly ran into an old problem.")
add(type="photo", file=bank("places/processamento_fronteira_1.jpg"), focus_point=[0.45, 0.5], layout="full",
    caption="Border Patrol processing center, Rio Grande Valley (file photo)", credit="U.S. Customs and Border Protection",
    say="Some people with final deportation orders come from countries that refuse to take them back, or that drag their feet for months. The Supreme Court has limited how long the government can keep them locked up, so many end up released inside the United States.")
add(type="quote", text="I've been dealing with these recalcitrant countries for years.",
    speaker="Todd Lyons", role="Acting ICE Director, 2025", source="NPR",
    say="Acting ICE director Todd Lyons described it to NPR in twenty twenty-five. Quote. I've been dealing with these recalcitrant countries for years.")
add(type="quote", text="And the further away the better, so they can't come back across the border.",
    speaker="Marco Rubio", role="Secretary of State, 2025", source="NPR",
    say="The administration's answer was to send them somewhere else. A third country. Secretary of State Marco Rubio put it this way. And the further away the better, so they can't come back across the border.")
add(type="map", title="Guantanamo Bay", highlight=[{"name": "Cuba", "color": "grey"}, {"name": "USA", "flag": "usa", "label": False}],
    focus=[-90, 15, -70, 32],
    markers=[{"name": "Guantanamo", "lat": 19.9, "lon": -75.15, "label": "Guantanamo Bay", "cue": "Guantanamo"}],
    arrows=[{"from": {"lat": 29.4, "lon": -98.5}, "to": {"lat": 19.9, "lon": -75.15}, "label": "Military flights", "cue": "flight"}],
    say="The first experiment came on February fourth, twenty twenty-five, when the first U.S. military flight carrying migrants landed at the naval base at Guantanamo Bay, in Cuba. Trump said the facility could hold as many as thirty thousand people.")
add(type="headline", kicker="February 20, 2025", headline="177 flown out of Guantanamo", dek="Via Honduras, on to Venezuela", icon="flight_takeoff",
    say="It never came close. On February twentieth, ICE moved one hundred seventy-seven migrants out of Guantanamo on two flights to Honduras, where they were handed over for the trip home to Venezuela. ICE called the base a temporary staging facility. The government needed partners closer to home.")
add(type="map", title="Panama and Costa Rica", highlight=[{"name": "Panama", "color": "blue", "cue": "Panama"}, {"name": "Costa Rica", "color": "teal", "cue": "Costa Rica"}],
    focus=[-87, 6, -76, 12],
    markers=[{"name": "Panama City", "lat": 8.98, "lon": -79.52, "label": "Panama City hotel", "cue": "hotel"},
             {"name": "Darien", "lat": 8.4, "lon": -77.9, "label": "Darién province", "cue": "Darién"}],
    say="In mid-February, the United States also began flying deportees to Panama. Two hundred ninety-nine people, from about ten countries, mostly in Asia, from Afghanistan to China. They were held in a Panama City hotel under police guard and could not leave. Panama denied they were detained.")
add(type="bars", title="The 299 deportees sent to Panama", suffix="", items=[
        {"label": "Agreed to go home", "value": 171, "highlight": True},
        {"label": "Did not (moved or held)", "value": 128}],
    source="Panama government via NBC News, NPR",
    say="Panama said one hundred seventy-one of them agreed to return to their home countries. Many of the rest were moved to a facility in Darién province, near the Darién Gap, the jungle that so many migrants cross on their way north.")
add(type="headline", kicker="February 20, 2025", headline="Costa Rica takes 135 deportees",
    dek="Held at a facility near the Panama border", icon="flight_land",
    say="On February twentieth, a flight from San Diego brought one hundred thirty-five deportees to Costa Rica. NBC News reported that about half of them were children. President Rodrigo Chaves said his country was helping its, quote, economically powerful brother from the north.")
add(type="headline", kicker="Open question", headline="A bigger test was coming", dek="A Saturday night in March", icon="schedule",
    say="These were small flights to friendly neighbors. But the biggest test of the whole idea was only weeks away. It came on a Saturday night in March, and it began with a law written in seventeen ninety-eight.")

# ---------------- CHAPTER 2 ----------------
add(type="chapter", number=2, title="Oopsie… Too Late", dek="The flights to El Salvador",
    say="Chapter two. Oopsie, too late.")
add(type="headline", kicker="March 15, 2025", headline="A wartime law from 1798", dek="The Alien Enemies Act, aimed at Tren de Aragua", icon="history_edu",
    say="On March fifteenth, twenty twenty-five, President Trump's proclamation invoking the Alien Enemies Act was posted around four in the afternoon. It targeted members of the Venezuelan gang Tren de Aragua.")
add(type="timeline", title="Saturday, March 15, 2025", events=[
        {"date": "~4:00 PM", "text": "Alien Enemies Act proclamation posted", "cue": "posted"},
        {"date": "~5:00 PM", "text": "Judge Boasberg's hearing begins", "cue": "hearing"},
        {"date": "Evening", "text": "Judge says planes in the air must turn back", "cue": "turn"},
        {"date": "Night", "text": "Planes over the Gulf keep flying", "cue": "Gulf"}],
    say="With the proclamation posted, at about five o'clock federal judge James Boasberg in Washington began an emergency hearing. He halted removals under the act and said from the bench that any planes in the air should turn back. But that verbal order was left out of his written order, and two planes already over the Gulf did not turn around.")
add(type="video", file="media/clip_01.mp4", clip_start=6, layout="full", caption="Deportees arrive in El Salvador, March 16, 2025",
    request="Photo of the Venezuelan deportees arriving at the CECOT prison in El Salvador (March 16, 2025), e.g. the images released by El Salvador's presidency. Horizontal.",
    credit="Secretaría de Prensa de la Presidencia de El Salvador",
    say="The planes landed in El Salvador. The men were taken to CECOT, the country's maximum-security mega-prison. According to the Associated Press, El Salvador had agreed to house about three hundred immigrants for a year in exchange for six million dollars.")
add(type="bars", title="On the March 15 flights", suffix=" people", items=[
        {"label": "Venezuelans, Alien Enemies Act", "value": 137, "highlight": True},
        {"label": "Venezuelans, other immigration law", "value": 101},
        {"label": "Salvadoran MS-13 members", "value": 23}],
    source="White House figures via AP",
    say="According to White House figures, two hundred sixty-one people were on those flights. One hundred thirty-seven Venezuelans removed under the Alien Enemies Act, one hundred one Venezuelans removed under regular immigration law, and twenty-three Salvadorans the White House identified as MS-13 members.")
add(type="quote", text="Oopsie… Too late", speaker="Nayib Bukele", role="President of El Salvador, March 2025", source="AP",
    say="El Salvador's president, Nayib Bukele, answered news of the judge's order online with three words. Oopsie. Too late.")
add(type="quote", text="We sent over 250 alien enemy members of Tren de Aragua.", speaker="Marco Rubio", role="Secretary of State, March 2025", source="AP",
    say="In Washington, Marco Rubio celebrated. Quote. We sent over two hundred fifty alien enemy members of Tren de Aragua.")
add(type="photo", file="media/img_02.jpg", layout="framed", kicker="The wrong man", headline="Kilmar Abrego Garcia",
    dek="Protected by an immigration judge, sent to El Salvador anyway",
    request="Photo of Kilmar Abrego Garcia (any year), portrait or horizontal.", credit="Chris Van Hollen / Wikimedia Commons", caption="Kilmar Abrego Garcia (file photo)",
    say="One of the men on those flights was Kilmar Abrego Garcia, a Salvadoran man living in Maryland. An immigration judge had protected him from being sent back to El Salvador. In a court filing, the government admitted his removal was an administrative error.")
add(type="versus", title="The Abrego Garcia dispute",
    left={"title": "DHS", "color": "red", "points": ["Says he is an MS-13 member", "Calls him a danger"]},
    right={"title": "His lawyers", "color": "blue", "points": ["Deny any gang tie", "Say he has no criminal record"]},
    say="The Department of Homeland Security called him an MS-13 member. His lawyers denied it and said he had no criminal record. On April tenth, the Supreme Court, with no noted dissent, said the government must facilitate his release. He was brought back in June and charged with human smuggling in Tennessee. He pleaded not guilty.")
add(type="headline", kicker="August 22, 2025", headline="Next stop: Uganda?", dek="DHS names a third country for Abrego Garcia", icon="flight",
    say="And his story became a third-country story too. On August twenty-second, the day he was released from jail in Tennessee, Homeland Security said it would deport him to Uganda, a country in East Africa where he had never lived.")
add(type="video", file="media/clip_02.mp4", clip_start=50, layout="full", caption="CECOT prison, El Salvador, March 2025", credit="Secretaría de Prensa de la Presidencia de El Salvador",
    say="As for the Venezuelans in CECOT, on July eighteenth they were sent home to Venezuela in a prisoner swap that freed ten Americans held there. Two hundred fifty-two men, by one count.")
add(type="headline", kicker="Meanwhile, in Boston", headline="A quieter lawsuit", dek="It would change everything", icon="gavel",
    say="While the country argued about El Salvador, a much quieter lawsuit had been filed in a federal court in Boston. Within weeks, it would put a deportation flight to Africa on hold, halfway around the world.")

# ---------------- CHAPTER 3 ----------------
add(type="chapter", number=3, title="The Container in Djibouti", dek="D.V.D. v. Department of Homeland Security",
    say="Chapter three. The container in Djibouti.")
add(type="photo", file="media/img_03.jpg", layout="framed", kicker="Federal court, Boston", headline="Judge Brian Murphy",
    dek="Takes the case of four immigrants in March 2025",
    request="Photo of U.S. District Judge Brian E. Murphy (District of Massachusetts), portrait.", credit="U.S. government (public domain)", caption="Judge Brian E. Murphy (file photo)",
    say="In March twenty twenty-five, four immigrants filed a class action in federal court in Massachusetts. The case, known by the initials of the lead plaintiff, D.V.D., landed with Judge Brian Murphy.")
add(type="document", doc_title="Preliminary injunction", doc_source="D.V.D. v. DHS, D. Mass., April 18, 2025",
    lines=["Before removal to a country not named in the order, DHS must:",
           "1. Give the person written notice of the country",
           "2. Give a meaningful opportunity to raise a fear of",
           "   torture, persecution or death there",
           "3. If the fear claim is rejected: at least 15 days",
           "   to ask to reopen the case"],
    highlight=[1, 2, 4], kicker="April 18, 2025", headline="The judge's rules",
    say="On April eighteenth, Judge Murphy issued a nationwide injunction. Before sending anyone to a country not named in their deportation order, the government had to give written notice, a meaningful chance to say they feared torture, persecution or death there, and if that claim was rejected, at least fifteen days to try to reopen their case.")
add(type="quote", text="It is hard to imagine harm more irreparable.", speaker="Judge Brian Murphy", role="Ruling, April 18, 2025", source="ABC News, SCOTUSblog",
    say="__CUT__")
add(type="photo", file="media/img_04.jpg", layout="full", focus_point=[0.5, 0.5], caption="A deportation flight (file photo)",
    request="Photo (or 8-12 s clip) of an ICE deportation flight: detainees boarding a plane on the tarmac, ideally official DHS/ICE material. Horizontal.",
    credit="DVIDS / U.S. Customs and Border Protection",
    say="One month later, on May twentieth, the flight you heard about at the start left Texas. Eight men. The Department of Homeland Security said they had been convicted of crimes including homicide, attempted murder, sexual assault and robbery.")
add(type="quote", text="Uniquely barbaric monsters.", speaker="Tricia McLaughlin", role="DHS spokeswoman, May 2025", source="NPR",
    say="Homeland Security called them, quote, uniquely barbaric monsters.")
add(type="map", title="The flight to South Sudan", highlight=[{"name": "South Sudan", "color": "orange", "cue": "South Sudan"}, {"name": "Djibouti", "color": "gold", "cue": "Djibouti"}],
    focus=[20, -5, 55, 25],
    markers=[{"name": "Djibouti base", "lat": 11.55, "lon": 43.15, "label": "U.S. base, Djibouti", "cue": "base"},
             {"name": "Juba", "lat": 4.85, "lon": 31.58, "label": "Juba", "cue": "Juba"}],
    say="Their lawyers said the men had been given almost no warning. The next day, May twenty-first, Judge Murphy ruled that the deportation was, quote, unquestionably violative of this court's order. The plane stopped in Djibouti, where the United States has a military base. And there it stayed.")
add(type="versus", title="May 21, 2025",
    left={"title": "Judge Murphy", "color": "blue", "points": ["\"Unquestionably violative\" of his order", "No meaningful chance to object"]},
    right={"title": "DHS", "color": "red", "points": ["\"Absurd\"", "A judge can't dictate foreign policy"]},
    say="The judge said, I don't see how anybody could say that these individuals had a meaningful opportunity to object. Homeland Security spokeswoman Tricia McLaughlin fired back. It is absurd for a district judge to try to dictate the foreign policy and national security of the United States of America.")
add(type="photo", file=bank("places/centro_detencao_1.jpg"), focus_point=[0.55, 0.5], layout="full",
    caption="An ICE detention center in Texas (file photo)", credit="U.S. Immigration and Customs Enforcement",
    say="The judge ordered fear interviews for the men. So instead of landing in South Sudan, they waited at the base in Djibouti. According to an ICE court filing, they were held in a converted shipping container.")
add(type="quote", text="The principle in law is that it needs to be a safe country for that person to be removed there.", speaker="Greg Chen", role="American Immigration Lawyers Association, 2025", source="NPR",
    say="Immigration lawyers said the case went to the heart of the law. Greg Chen of the American Immigration Lawyers Association told NPR, the principle in law is that it needs to be a safe country for that person to be removed there. Matt Adams, who would later argue this case at the Supreme Court, told NPR at the time, quote, it's just a complete renunciation of our justice system.")
add(type="collage", file=bank("places/salao_oval_1.jpg"), tint="red", layout="left", people=[{"file": "bank:trump_bravo_2"}], kicker="May 2025 · Truth Social", headline="Trump attacks the judge", dek="\"…would not allow these monsters to proceed to their final destination\"", credit="Illustration · file photos",
    say="President Trump attacked the judge, writing that he, quote, would not allow these monsters to proceed to their final destination. The administration decided to go over the judge's head, to the one court that could overrule him.")

# ---------------- CHAPTER 4 ----------------
add(type="chapter", number=4, title="The Supreme Court Steps In", dek="June–July 2025",
    say="Chapter four. The Supreme Court steps in.")
add(type="photo", file=bank("places/suprema_corte_2.jpg"), focus_point=[0.5, 0.45], layout="full", banner=True, tint="blue",
    kicker="June 23, 2025", headline="The emergency order", dek="Unsigned, with no reasons given",
    credit="File photo",
    say="On June twenty-third, twenty twenty-five, the Supreme Court paused Judge Murphy's injunction in an unsigned emergency order. It gave no reasons.")
add(type="votes", chamber="Supreme Court", title="Pause the injunction?", yes=6, no=3, total=9, threshold=5, result="GRANTED",
    labels=["For", "Against"], sub="Sotomayor, Kagan and Jackson dissented",
    say="The vote was six to three. Justice Sonia Sotomayor dissented, joined by Justices Elena Kagan and Ketanji Brown Jackson.")
add(type="quote", text="This Court now intervenes to grant the Government emergency relief from an order it has repeatedly defied.",
    speaker="Justice Sonia Sotomayor", role="Dissent, June 23, 2025", source="SCOTUSblog, ABC News",
    say="Sotomayor wrote. This Court now intervenes to grant the Government emergency relief from an order it has repeatedly defied. Homeland Security later called it, quote, a win for the rule of law, safety and security of the American people.")
add(type="map", title="July 2025: South Sudan", highlight=[{"name": "South Sudan", "color": "orange", "cue": "South Sudan"}],
    focus=[20, -5, 50, 20],
    markers=[{"name": "Juba", "lat": 4.85, "lon": 31.58, "label": "Juba", "cue": "landed"}],
    arrows=[{"from": {"lat": 11.55, "lon": 43.15}, "to": {"lat": 4.85, "lon": 31.58}, "label": "From Djibouti", "cue": "Djibouti"}],
    say="On July third, the justices made clear their order also covered the men in Djibouti. Around the Fourth of July, the eight men landed in South Sudan. Only one of them was South Sudanese.")
add(type="photo", file=bank("places/agente_ice_operacao_1.jpg"), focus_point=[0.5, 0.55], layout="full",
    caption="ICE officer during an operation (file photo)", credit="U.S. Immigration and Customs Enforcement",
    say="Six days later, on July ninth, ICE issued new guidance. The Washington Post first reported the memo, signed by Todd Lyons.")
add(type="countdown", hours=24, label="Notice before a third-country removal", sub="6 hours in \"exigent circumstances\"", kicker="ICE memo · July 9, 2025",
    say="Under the memo, ICE must wait at least twenty-four hours after giving notice before sending someone to a third country, or as little as six hours in what it called exigent circumstances.")
add(type="bullets", title="What the July 2025 memo says", items=[
        {"text": "Officers don't ask if the person fears removal", "cue": "ask"},
        {"text": "If the State Dept. trusts a country's assurances…", "cue": "assurances"},
        {"text": "…removal with no further procedures", "cue": "further"}],
    say="Officers were not to ask whether the person feared being sent there. And if the State Department found a country's promises not to mistreat deportees credible, the removal could go ahead, quote, without the need for further procedures.")
add(type="quote", text="Blatantly disregards the requirements required by statute, regulation, and the Constitution.", speaker="Trina Realmuto", role="National Immigration Litigation Alliance", source="NBC News",
    say="Trina Realmuto, a lawyer for the immigrants, said the memo, quote, blatantly disregards the requirements required by statute, regulation, and the Constitution. Homeland Security answered, quote, if countries aren't receiving their own citizens, other countries have agreed that they would take them. And with the courts out of the way, the deals began.")

# ---------------- CHAPTER 5 ----------------
add(type="chapter", number=5, title="Deals Around the World", dek="July 2025 to today",
    say="Chapter five. Deals around the world.")
add(type="map", title="Eswatini, July 2025", highlight=[{"name": "Eswatini", "color": "orange", "cue": "Eswatini"}, {"name": "South Africa", "color": "grey", "label": False}],
    focus=[20, -35, 40, -15],
    markers=[{"name": "Mbabane", "lat": -26.31, "lon": 31.14, "label": "Mbabane", "cue": "five"}],
    say="On July fifteenth, the United States deported five men to Eswatini, a small kingdom in southern Africa. They came from Vietnam, Laos, Jamaica, Cuba and Yemen.")
add(type="quote", text="…individuals so uniquely barbaric that their home countries refused to take them back.", speaker="Tricia McLaughlin", role="DHS spokeswoman, July 2025", source="NBC News, AP",
    say="Homeland Security described them as, quote, individuals so uniquely barbaric that their home countries refused to take them back.")
add(type="map", title="New deportation partners", highlight=[
        {"name": "Rwanda", "color": "teal", "cue": "Rwanda"}, {"name": "Uganda", "color": "blue", "cue": "Uganda"},
        {"name": "Ghana", "color": "gold", "cue": "Ghana"}, {"name": "Eswatini", "color": "orange", "label": False},
        {"name": "South Sudan", "color": "orange", "label": False}],
    focus=[-20, -30, 50, 20],
    say="In August, Rwanda agreed to take up to two hundred fifty deportees, with the right to approve each person. The first seven arrived that month. Uganda signed a deal too, but said it would not accept people with criminal records or unaccompanied children. In September, Ghana received fourteen West Africans, and its government says all of them later left for their home countries.")
add(type="quote", text="Any West African is free to come to Ghana.", speaker="John Mahama", role="President of Ghana, Sept. 2025", source="JoyNews / AP",
    say="Ghana's president, John Mahama, explained. Any West African is free to come to Ghana. Five of the men later sued, saying they had been held in straitjackets for sixteen hours on the flight.")
add(type="map", title="Closer to home", highlight=[{"name": "Honduras", "color": "blue", "cue": "Honduras"}, {"name": "Guatemala", "color": "teal", "cue": "Guatemala"},
        {"name": "Paraguay", "color": "gold", "cue": "Paraguay"}, {"name": "Kosovo", "color": "orange", "cue": "Kosovo"}, {"name": "Mexico", "color": "grey", "cue": "Mexico"}],
    focus="world",
    say="Deals followed with Honduras, Guatemala and Paraguay. Kosovo agreed to host deportees temporarily. And the biggest partner of all was right next door. Mexico.")
add(type="map", title="Africa: deportees received", highlight=[
        {"name": "Liberia", "color": "orange", "cue": "Liberia"}, {"name": "Equatorial Guinea", "color": "gold", "cue": "Equatorial Guinea"},
        {"name": "Cameroon", "color": "teal", "cue": "Cameroon"}, {"name": "Central African Republic", "color": "blue", "cue": "Central African"},
        {"name": "Burundi", "color": "purple", "cue": "Burundi"}],
    focus=[-20, -10, 35, 15],
    say="In twenty twenty-six, the list grew. Liberia, which the Associated Press reports agreed to take up to twelve hundred people. Equatorial Guinea, where AP found deportees held against their will in a hotel. Cameroon, the Central African Republic and Burundi.")
add(type="stat", value=29000, prefix="", suffix="+", label="People sent to countries not their own", sub="To 31 countries since January 2025 · Third Country Deportation Watch", icon="flight",
    say="How many people in all? It depends on who is counting. A tracker run by Refugees International and Human Rights First counts more than twenty-nine thousand people sent to thirty-one countries since January twenty twenty-five. Homeland Security's top lawyer, general counsel James Percival, put it at twenty-five thousand.")
add(type="bars", title="Where they were sent (tracker)", suffix=" people", items=[
        {"label": "Mexico", "value": 21000, "highlight": True},
        {"label": "All other countries", "value": 8000}],
    source="Third Country Deportation Watch via Reuters/AP (approx.)",
    say="By far the largest share, nearly twenty-one thousand people, went to Mexico. And according to the AP, the United States has reportedly paid other countries about ninety-five million dollars.")
add(type="photo", file=bank("places/agentes_ice_rua_1.jpg"), focus_point=[0.55, 0.45], layout="full",
    caption="ICE officers (file photo)", credit="U.S. Immigration and Customs Enforcement",
    say="Behind the numbers are individual cases, and the two sides tell them very differently.")
add(type="headline", kicker="Case: O.C.G.", headline="Barred from Guatemala, sent to Mexico", dek="Then Mexico sent him to Guatemala", icon="report",
    say="One plaintiff, known as O.C.G., is a gay man from Guatemala. A judge barred his deportation to Guatemala. Instead, he was sent to Mexico, where he said he had been raped. Mexico then sent him on to Guatemala. A judge later ordered the government to help bring him back to the United States.")
add(type="headline", kicker="Case: Yasmany Moreno de Armas", headline="From Cuba to Central Africa", dek="After 15 months in U.S. custody", icon="flight",
    say="The Associated Press told the story of Yasmany Moreno de Armas, a Cuban man sent to the Central African Republic after fifteen months in U.S. custody. He told AP he had been kidnapped by gangs there four times.")
add(type="headline", kicker="Case: Edin Daniel Chinchilla-Roque", headline="From Honduras to Liberia", dek="Sent to West Africa in October", icon="flight",
    say="AP also spoke with Edin Daniel Chinchilla-Roque, a thirty-year-old from Honduras sent to Liberia in October. He was flown there in handcuffs and chains. He ran a home improvement business in Pennsylvania and has no serious criminal record. He called the Supreme Court his only hope.")
add(type="quote", text="They find out while they're on the plane or after they land.", speaker="Trina Realmuto", role="Lawyer for the immigrants", source="Al Jazeera",
    say="__CUT__")
add(type="versus", title="Who is being deported?",
    left={"title": "The government", "color": "red", "points": ["\"Some of the worst criminal aliens\"", "Home countries refuse them"]},
    right={"title": "The challengers", "color": "blue", "points": ["Thousands have no criminal record", "Harms \"cannot be undone\""]},
    say="The government calls the policy an essential tool to remove some of the worst criminal aliens, people whose own countries refuse them. The challengers say thousands of the people affected have no criminal record at all, and that the harm, once done, cannot be undone. Both arguments were about to be tested again in court.")

# ---------------- CHAPTER 6 ----------------
add(type="chapter", number=6, title="Struck Down, Then Revived", dek="2026 in the courts",
    say="Chapter six. Struck down, then revived.")
add(type="photo", file=bank("places/capitolio_3.jpg"), focus_point=[0.5, 0.4], layout="full",
    caption="U.S. Capitol (file photo)",
    say="In February twenty twenty-six, a Democratic staff report for the Senate Foreign Relations Committee accused the administration of convincing other countries, through cash payments, political concessions and coercion, to take in people with no connection to them. The State Department defends the deals as part of the effort to end illegal immigration.")
add(type="timeline", title="The case in 2026", events=[
        {"date": "Feb. 25", "text": "Judge Murphy rules the policy unlawful", "cue": "February twenty-fifth"},
        {"date": "Sept. 18", "text": "1st Circuit largely upholds him", "cue": "appeals"},
        {"date": "Sept. 29", "text": "Supreme Court lets removals continue", "cue": "September twenty-ninth"},
        {"date": "Dec. 9", "text": "Oral argument", "cue": "today"}],
    say="On February twenty-fifth, Judge Murphy issued his final ruling. He found the policy violated the Constitution's guarantee of due process, and he threw it out. On September eighteenth, the federal appeals court in Boston largely upheld him. On September twenty-ninth, the Supreme Court stepped in again, letting the deportations continue and agreeing to hear the case, with arguments set for today.")
add(type="votes", chamber="Supreme Court", title="Sept. 29, 2026: let removals continue?", yes=6, no=3, total=9, threshold=5, result="GRANTED",
    labels=["For", "Against"], sub="Sotomayor, Kagan and Jackson would have denied",
    say="Once again, Justices Sotomayor, Kagan and Jackson said they would have denied the government's request.")
add(type="bullets", title="Questions before the Court", items=[
        {"text": "Can courts even hear these challenges?", "cue": "hear"},
        {"text": "Could one judge rule for the whole class?", "cue": "whole"},
        {"text": "Is the policy itself lawful?", "cue": "lawful"}],
    say="The justices agreed to decide three questions. Can the courts even hear these challenges? Could one judge rule for the whole class of immigrants at once? And is the policy itself lawful? Which brings us to this morning, inside the courtroom.")

# ---------------- CHAPTER 7 ----------------
add(type="chapter", number=7, title="Inside the Courtroom", dek="December 9, 2026",
    say="Chapter seven. Inside the courtroom.")
add(type="photo", file=bank("places/suprema_corte_1.jpg"), focus_point=[0.7, 0.4], layout="full", banner=True, tint="red",
    kicker="Today · Dec. 9, 2026", headline="Nearly two hours of argument", dek="DHS v. D.V.D., No. 26-426", credit="File photo",
    say="The argument ran for nearly two hours. Solicitor General D. John Sauer argued for the government. Matthew Adams of the Northwest Immigrant Rights Project argued for the immigrants.")
add(type="photo", file="media/img_05.jpg", layout="framed", kicker="For the government", headline="Solicitor General D. John Sauer",
    dek="\"It does include some seriously hardened criminals\"",
    request="Photo of U.S. Solicitor General D. John Sauer, portrait or horizontal.", credit="Nicholas C. Rodgers / U.S. Department of Justice", caption="D. John Sauer (file photo)",
    say="Sauer defended the policy, but he was frank about who it covers. Quote. To be clear, it does not involve only hardened criminals. It does include some seriously hardened criminals.")
add(type="countdown", hours=24, label="Is 24 hours' notice enough?", sub="The central fight in court today", kicker="Oral argument",
    say="The biggest fight was over the clock. Twenty-four hours of notice. Even some conservative justices questioned it. Justice Neil Gorsuch asked whether twenty-four hours is enough.")
add(type="quote", text="Why not 72 hours?", speaker="Justice Brett Kavanaugh", role="Oral argument, Dec. 9, 2026", source="NBC News",
    say="Justice Brett Kavanaugh asked, why not seventy-two hours? Sauer answered that longer notice is a huge problem from the executive's perspective, and that it, quote, upsets the apple cart completely.")
add(type="photo", file="media/img_06.jpg", layout="framed", kicker="Oral argument", headline="Justice Sonia Sotomayor",
    dek="\"I don't know of any proceeding where we require only 24-hour notice\"",
    request="Official portrait of Justice Sonia Sotomayor (Supreme Court).", credit="Steve Petteway, Collection of the Supreme Court of the United States", caption="Justice Sonia Sotomayor (file photo)",
    say="Justice Sotomayor was blunt. What person in incarceration in twenty-four hours can find the lawyer, find the information necessary to know. And she added, I don't know of any proceeding where we require only twenty-four-hour notice.")
add(type="quote", text="So we are perhaps put in this, in the position of navigating between two extremes.", speaker="Justice Samuel Alito", role="Oral argument, Dec. 9, 2026", source="NBC News",
    say="Justice Samuel Alito agreed twenty-four hours is a short period of time. But he warned that legal challenges could tie up removals forever, and said, so we are perhaps put in this, in the position of navigating between two extremes.")
add(type="versus", title="How much notice?",
    left={"title": "Alito asked", "color": "red", "points": ["Would a week be enough?"]},
    right={"title": "Adams answered", "color": "blue", "points": ["Two weeks"]},
    say="Alito asked the immigrants' lawyer whether a week would be enough. Adams said two weeks.")
add(type="quote", text="…not one that's assertable by an individual alien in court.", speaker="Solicitor General D. John Sauer", role="Oral argument, Dec. 9, 2026", source="Fox News",
    say="Justice Elena Kagan pressed on torture. Is there an obligation not to deport a person to a place where that person will be tortured or killed? Sauer said yes, a treaty-based and humanitarian obligation, but, quote, not one that's assertable by an individual alien in court.")
add(type="quote", text="Just answer my question. Are you doing something? Has any country been terminated?", speaker="Justice Sonia Sotomayor", role="Oral argument, Dec. 9, 2026", source="Fox News, AP",
    say="Sotomayor also pushed on the promises the government gets from receiving countries. Just answer my question. Are you doing something? Has any country been terminated? Sauer replied, that is a determination to be made by the Secretary of State.")
add(type="headline", kicker="Justice Elena Kagan", headline="\"A big shift\"", dek="Kagan once handled removals case by case as Solicitor General", icon="gavel",
    say="Kagan, who served as Solicitor General under President Obama, said she had handled these removals case by case, and called the government's blanket approach a big shift.")
add(type="headline", kicker="The Chief Justice", headline="Roberts leans toward deference", dek="On diplomatic assurances, citing a 2008 precedent", icon="gavel",
    say="Chief Justice John Roberts seemed receptive to letting the executive branch decide when a foreign government's promises can be trusted, pointing to a two thousand eight precedent, Munaf versus Geren.")
add(type="versus", title="How it sounded today",
    left={"title": "AP & Reuters", "color": "red", "points": ["Court seems unlikely to block the policy", "Conservatives open to key government arguments"]},
    right={"title": "But…", "color": "blue", "points": ["Liberal justices sympathetic to the immigrants", "Some justices questioned how it's carried out"]},
    say="The Associated Press reported the Court seems unlikely to block the policy, though some justices questioned how it is carried out. Reuters said the conservative justices signaled skepticism toward the challenge, while NBC News reported the three liberal justices appeared broadly sympathetic to the immigrants.")

# ---------------- WHAT NEXT ----------------
add(type="headline", kicker="What to watch", headline="A ruling by early summer 2027", dek="The policy stays in effect until then", icon="event",
    say="So what happens now? A decision is expected by the end of the Court's term, usually late June or early July of twenty twenty-seven. Until then, the policy stays in effect, and the flights continue.")
add(type="bullets", title="Analysis: three things to watch", items=[
        {"text": "A narrow ruling on jurisdiction or remedies", "cue": "narrow"},
        {"text": "A middle ground on notice: 72 hours? a week?", "cue": "middle"},
        {"text": "Tracker: deals with five more countries", "cue": "five"}],
    say="Our analysis. Watch for three things. First, the Court could rule narrowly, on whether lower courts had the power to act at all, without deciding whether the policy is fair. Second, the questions from Kavanaugh and Alito hint at a possible middle ground on notice. And third, the Third Country Deportation Watch tracker counts agreements with five more countries that have not yet received deportees.")
add(type="headline", kicker="Your turn", headline="24 hours — enough?", dek="Tell us in the comments", icon="how_to_vote",
    say="Now we want to hear from you. Should people get more than twenty-four hours' notice before being deported to a country that's not their own? Or does speed matter more to get dangerous criminals out? Tell us in the comments.")
add(type="outro", cta="Subscribe", note="for the next documentary",
    say="Subscribe for the next documentary.")

meta = {
    "channel": "Capitol Globe News", "brand": "#C8102E", "template": "documentary", "evergreen": True,
    "category": "Immigration", "title": "Deported to a country they never knew",
    "published_at": "2026-12-09T10:00-05:00",
    "new_development": "Supreme Court heard DHS v. D.V.D. on Dec 9, 2026",
    "date": "Dec 9, 2026", "hook_type": "reveal", "mood": "tense",
    "ticker": ["Supreme Court hears third-country deportation case",
               "Ruling expected by the end of June 2027",
               "More than 25,000 people sent to third countries, per DHS"],
    "thumb": {"text": "DEPORTED TO AFRICA", "highlight": "AFRICA", "tag": "DOCUMENTARY",
              "photo": bank("places/agentes_ice_prisao_1.jpg"), "focus_point": [0.5, 0.45]},
    "caption_keywords": ["Supreme Court", "third country", "24 hours", "South Sudan", "Djibouti", "El Salvador"],
}
S = [x for x in S if x["say"] != "__CUT__"]
json.dump({"meta": meta, "scenes": S}, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
words = sum(len(s["say"].split()) for s in S)
print("scenes", len(S), "words", words, "est min", round(words / 150, 1))
