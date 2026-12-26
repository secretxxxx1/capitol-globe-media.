import json,os
Z=next((f"media/{f}" for f in ("img_01.jpg","img_01.png") if os.path.exists("media/"+f)),None)
M=next((f"media/{f}" for f in ("img_02.jpg","img_02.png") if os.path.exists("media/"+f)),None)
BAG=[44.40,33.30]; DC=[-77,38.9]; KW=[47.98,29.37]; NAS=[46.0,31.0]
NE="Map: Natural Earth"
P={"trump":{"photo":"bank:trump_serio_2","funny":"bank:trump_careta_1","name":"TRUMP","flag":"us","color":"blue"}}
if Z: P["zaidi"]={"photo":Z,"name":"AL-ZAIDI","flag":"iq","color":"green"}
S=[]
S.append({"p":1,"type":"map","l1":"“STAY AWAY” FROM","l2":"THE US EMBASSY","accent":"red","src":"Militia statement, Dec 26 (Reuters, AFP) · "+NE,
 "cam":[{"lon":44.4,"lat":33.4,"zoom":7.0,"y":1450}],"highlight":[{"n":"Iraq","at":0},{"n":"Iran","at":0,"color":"#2C6B4A"}],
 "avatars":[{"id":"trump","at":0,"xy":[720,1000],"d":380}],
 "cities":[{"name":"BAGHDAD","ll":BAG,"at":0,"size":64}],
 "stamps":[{"text":"10 AM ET TODAY","at":"ten","xy":[720,1790],"color":"yellow","size":120}]})
if M:
 S.append({"p":2,"type":"photo","l1":"KATAIB HEZBOLLAH'S","l2":"250-METER LINE","accent":"yellow","media":M,"focus":[.5,.5],"label":"US Embassy, Baghdad (file photo)","src":"Militia statement, Dec 26 (Reuters) · Photo: US State Department","highlight":["Iraq"],"bgLon":44,"bgLat":33,"bgZoom":6,
  "stamps":[{"text":"250 METERS BACK","at":"two","xy":[720,1790],"color":"yellow","size":104}]})
 fr={"from":"It#2"}
S.append({"p":2,"type":"map","l1":"KATAIB HEZBOLLAH'S","l2":"250-METER LINE","accent":"yellow","src":"Militia statement, Dec 26 (Reuters, The Hill) · Illustrative circle · "+NE,
 "cam":[{"lon":44.4,"lat":33.2,"zoom":8.5},{"at":0.3,"lon":44.4,"lat":33.3,"zoom":13,"move":5}],"highlight":[{"n":"Iraq","at":0}],
 "radar":{"color":"red","r":400},"cities":[{"name":"BAGHDAD","ll":BAG,"at":0.1,"color":"yellow","size":60}],
 "counter":{"value":250,"at":"two","l1":"METERS BACK","l2":"≈ 820 FEET","y":1840},
 "stamps":[{"text":"NO ATTACK ANNOUNCED","at":"explicitly","xy":[720,900],"color":"white","size":84}]})
if M:
 S[-1]["from"]="That's"
 S[-1]["counter"]={"value":820,"at":"eight","l1":"FEET","l2":"FROM THE EMBASSY","y":1840}
S.append({"p":3,"type":"doc","l1":"THE TWIST: THEY WERE","l2":"INSIDE THE STATE","accent":"yellow","title":"IRAQ'S STATE FORCES","sub":"BRIGADES TIED TO THE MILITIA","highlight":["Iraq"],"bgLon":44,"bgLat":33,"bgZoom":6,
 "src":"Popular Mobilization Forces brigades (AFP, The National). The group denied a \"structural link\"",
 "rows":[{"text":"BRIGADE 45","sub":"Ordered dissolved this month","badge":"OUT","color":"red","at":"three"},{"text":"BRIGADE 46","sub":"Ordered dissolved this month","badge":"OUT","color":"red","at":"militia"},{"text":"BRIGADE 47","sub":"Ordered dissolved this month","badge":"OUT","color":"red","at":"state"}]})
g={"p":4,"type":"globe","src":"Sources: Reuters, AFP, The National · Map: NASA Blue Marble, Natural Earth",
 "heads":[{"l1":"IRAQ'S LEADER","l2":"WANTS THEM DISARMED"},{"at":"overnight","l1":"MILITIA MEMBERS","l2":"ARRESTED OVERNIGHT","accent":"red"},{"at":"Washington","l1":"AND WASHINGTON","l2":"BACKS HIM","accent":"green"}],
 "cam":[{"lon":44,"lat":32,"zoom":1400,"y":1330},{"at":"Washington-0.5","lon":-12,"lat":42,"zoom":760,"y":1330,"move":1.0}],
 "highlight":[{"n":"Iraq","at":0},{"n":"United States of America","at":"Washington-0.2"}],
 "routes":[{"from":DC,"to":BAG,"at":"Washington","dur":.8}],
 "cities":[{"name":"BAGHDAD","ll":BAG,"at":0.2,"side":"left"}],
 "stamps":[{"text":"ARRESTS","at":"arrested","until":"Washington-0.4","xy":[720,1700],"color":"red","size":130}]}
if Z: g["avatars"]=[{"id":"zaidi","at":0.1,"until":"Washington-0.5","ll":BAG,"off":[0,-300],"d":330}]
S.append(g)
S.append({"p":5,"type":"quote","id":"trump","l1":"TRUMP ON","l2":"IRAQ'S PRIME MINISTER","quote":"We have a *fantastic *champion, a new champion.","where":"OVAL OFFICE · JULY 14, 2026","highlight":["Iraq"],"bgLon":44,"bgLat":33,"bgZoom":5,"src":"White House remarks, July 14, 2026 (Roll Call transcript, Al Jazeera)"})
S.append({"p":6,"type":"map","l1":"MONDAY: DRONE STRIKE","l2":"IN SOUTHERN IRAQ","accent":"red","src":"Dhi Qar province, Dec 21 (Reuters, AFP, 964media) · "+NE,
 "cam":[{"lon":45,"lat":32.6,"zoom":7.5},{"at":"On","lon":46,"lat":31.6,"zoom":10,"move":2.5}],"highlight":[{"n":"Iraq","at":0}],
 "cities":[{"name":"BAGHDAD","ll":BAG,"at":0.1,"side":"left","color":"white"},{"name":"DHI QAR","ll":NAS,"at":"southern","size":60}],
 "counter":{"value":4,"at":"killed","l1":"KILLED","l2":"3 WERE IRANIANS","color":"red","y":1850}})
S.append({"p":6,"from":"A#2","type":"photo","l1":"US OFFICIAL TO AXIOS:","l2":"AMERICA DID IT","accent":"yellow","media":"bank:pentagono_aereo_1","focus":[.5,.5],"label":"The Pentagon (file photo)","src":"Axios (Barak Ravid), Dec 21. The Pentagon declined to comment (Reuters)","highlight":["Iraq"],"bgLon":44,"bgLat":33,"bgZoom":6,
 "stamps":[{"text":"PENTAGON: NO COMMENT","at":"America","xy":[720,1790],"color":"yellow","size":84}]})
S.append({"p":7,"type":"map","heads":[{"l1":"THURSDAY: MILITIA SAYS","l2":"IT HIT BACK","accent":"red"},{"at":"Kuwait#2","l1":"KUWAIT CONFIRMS","l2":"HOSTILE DRONES"}],"src":"Militia claim; Kuwait's army, Dec 24 (AFP, The Hill) · Illustrative routes · "+NE,
 "cam":[{"lon":46.4,"lat":31.4,"zoom":8.6},{"at":0.3,"lon":47,"lat":30.6,"zoom":10,"move":4}],"highlight":[{"n":"Iraq","at":0},{"n":"Kuwait","at":"Kuwait-0.3","color":"blue"}],
 "routes":[{"from":[45.6,32.0],"to":KW,"at":"US-0.8"},{"from":[46.6,32.0],"to":KW,"at":"US-0.5"}],
 "cities":[{"name":"KUWAIT","ll":KW,"at":"Kuwait"},{"name":"BAGHDAD","ll":BAG,"at":0.1,"color":"white"}],
 "stamps":[{"text":"BASE HIT: NOT CONFIRMED","at":"base#2","xy":[720,1800],"color":"yellow","size":84}]})
S.append({"p":8,"type":"map","l1":"ALL IRAQI FORCES ON","l2":"HIGHEST ALERT","accent":"red","src":"Iraq's Security Media Cell, Dec 26 (Reuters) · "+NE,
 "cam":[{"lon":44,"lat":33.2,"zoom":7},{"at":0.2,"lon":44.2,"lat":33.3,"zoom":7.8,"move":3}],"highlight":[{"n":"Iraq","at":0}],"radar":{"color":"red"},
 "cities":[{"name":"BAGHDAD","ll":BAG,"at":0.1,"color":"yellow"}],"stamps":[{"text":"HIGHEST ALERT","at":"highest","xy":[720,1810],"color":"red","size":112}]})
S.append({"p":8,"from":"Troops","type":"doc","l1":"BAGHDAD'S ANSWER:","l2":"AN IRON FIST","accent":"yellow","title":"IRAQ'S RESPONSE","sub":"SATURDAY, DECEMBER 26","highlight":["Iraq"],"bgLon":44,"bgLat":33,"bgZoom":6,"src":"Interior Ministry; Counter-Terrorism Service (Reuters, The National)",
 "rows":[{"text":"TROOPS DEPLOYED","sub":"Across Baghdad","badge":"NOW","color":"green","at":0.1},{"text":"“IRON FIST”","sub":"Counter-Terrorism Service","badge":"WARNING","color":"red","at":"iron"}]})
S.append({"p":9,"type":"map","l1":"A SECOND DEADLINE","l2":"FOR BANK CUSTOMERS","accent":"yellow","src":"Militia statement, Dec 26 (Reuters, The National) · "+NE,
 "cam":[{"lon":44.4,"lat":33.3,"zoom":9},{"at":0.3,"lon":44.4,"lat":33.3,"zoom":11,"move":5}],"highlight":[{"n":"Iraq","at":0}],"cities":[{"name":"BAGHDAD","ll":BAG,"at":0.1}],
 "bubbles":[{"text":"“WITHDRAW YOUR MONEY”","at":"Customers","xy":[720,1010],"color":"white"}],
 "counter":{"value":3,"at":"three","l1":"DAYS TO PULL","l2":"THEIR MONEY OUT","y":1830}})
S[-1]["bubbles"][0]["text"]="PULL YOUR MONEY OUT"
S.append({"p":10,"type":"map","l1":"FROM INSIDE THE STATE","l2":"TO GIVING ORDERS","accent":"red","src":"Opinion · "+NE,
 "cam":[{"lon":44.4,"lat":33.3,"zoom":6.5},{"at":0.2,"lon":44.4,"lat":33.3,"zoom":7.4,"move":5}],"highlight":[{"n":"Iraq","at":0},{"n":"Iran","at":0.1,"color":"#2C6B4A"}],"cities":[{"name":"BAGHDAD","ll":BAG,"at":0.1,"color":"yellow"}],
 "stamps":[{"text":"SOME POWER MOVE","at":"Some","xy":[720,1780],"color":"yellow","size":120}]})
q={"p":10,"from":"Should","type":"question","l1":"WHAT SHOULD","l2":"AMERICA DO?","photo":"bank:trump_serio_1","highlight":["Iraq"],"bgLon":44,"bgLat":33,"bgZoom":6,"src":"Photos: channel bank"+(", Wikimedia Commons" if Z else ""),
 "buttons":[{"text":"HIT HARDER","at":"hit"},{"text":"PULL OUT","at":"pull"}]}
S.append(q)
json.dump({"date":"DEC 26, 2026","tag":"BREAKING","countries":{"Iraq":"#C2203A","Iran":"#2C6B4A","United States of America":"blue","Kuwait":"blue"},"flags":{"Iraq":"iq","United States of America":"us","Iran":"ir"},"people":P,"scenes":S},open("map.json","w"),ensure_ascii=False,indent=1)
print(len(S),"scenes; zaidi",Z,"embassy",M)
