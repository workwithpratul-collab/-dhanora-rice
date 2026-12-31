"""Every word of the site, English | Hindi. Run after a change: python3 tools/words.py"""
import json
W = """
name | Dhanora Rice | धनोरा राइस
skip | Skip to the page | सीधे पेज पर जाएँ
menu | Menu | मेन्यू
close | Close | बंद करें
lang | हिन्दी | English
n.home | Start | शुरू
n.mill | The mill | मिल
n.check | How we check | जाँच
n.papers | Papers by country | देश के काग़ज़
n.office | For the exporter | निर्यातक के लिए
n.plain | The whole site as plain text | पूरी साइट सादे शब्दों में
concept | This is a concept. Dhanora Rice is not a real company. Figures are samples, and nothing you type is sent anywhere. | यह एक नमूना साइट है। धनोरा राइस असली कंपनी नहीं है। आँकड़े नमूने हैं, और आपका लिखा कहीं नहीं भेजा जाता।
t.home | Dhanora Rice: Indian rice by the container | धनोरा राइस: कंटेनर से भारतीय चावल
d.home | Count the broken grains yourself, choose your sack, and send a full order request. A concept site in English and Hindi. | टूटे दाने ख़ुद गिनें, बोरी चुनें और पूरा ऑर्डर भेजें। हिन्दी और अंग्रेज़ी में एक नमूना साइट।
h1 | Indian rice, milled in Raipur, shipped by the container | रायपुर की मिल का भारतीय चावल, कंटेनर से आपके बंदरगाह तक
h.sub | This is one grain, about 6 mm long. Scroll to pull back until you see the ship. | यह एक दाना है, क़रीब 6 मि.मी. लंबा। नीचे जाइए, नज़र पीछे हटती जाएगी, जहाज़ तक।
g.kind | Which rice? | कौन सा चावल?
k.ir64 | IR-64 long grain | आई.आर.-64 लंबा
k.swarna | Swarna medium grain | स्वर्णा मध्यम
k.sona | Sona Masuri light | सोना मसूरी हल्का
g.made | How is it made? | कैसे तैयार किया?
m.raw | Raw white | सफ़ेद अरवा
m.parboiled | Golden parboiled | सुनहरा उसना
mm | {n} mm | {n} मि.मी.
s.h | Count the broken grains yourself | टूटे दाने ख़ुद गिनिए
s.p | A buyer judges rice by spreading ten grams on a black tray. Here is yours. | ख़रीदार काली ट्रे पर दस ग्राम फैलाकर चावल परखता है। यह रही आपकी ट्रे।
s.pick | Broken grains allowed | कितने टूटे दाने चलेंगे
pc | {n}% | {n}%
s.count | Count the broken ones | टूटे दाने गिनें
s.again | Spread them again | फिर से फैलाएँ
s.out | {n} broken pieces, {g} g out of 10 g. That is {p}%. | {n} टूटे टुकड़े, 10 ग्राम में {g} ग्राम। यानी {p}%।
s.rule | A piece counts as broken when less than three quarters of the grain is left. | दाने का तीन-चौथाई से कम हिस्सा बचे, तो वह टूटा गिना जाता है।
b.h | Your name on every sack | हर बोरी पर आपका नाम
b.p | Type the name you sell under. It is printed on the cloth in front of you. | जिस नाम से आप बेचते हैं, लिखिए। वह सामने की बोरी पर छप जाएगा।
b.name | Your brand name | आपका ब्रांड नाम
b.size | Size of one sack | एक बोरी का वज़न
kg | {n} kg | {n} कि.ग्रा.
b.jute | Jute, stitched | जूट, सिली हुई
b.poly | Woven white sack | सफ़ेद बुनी बोरी
b.pack | Five packs in one outer sack | एक बड़ी बोरी में पाँच पैक
b.yours | YOUR NAME | आपका नाम
b.non | NON-BASMATI RICE | NON-BASMATI RICE
b.net | NET WEIGHT {n} KG | NET WEIGHT {n} KG
b.made | PRODUCT OF INDIA | PRODUCT OF INDIA
c.h | One container holds {n} of them | एक कंटेनर में ऐसी {n} बोरियाँ
c.p | Rice is heavy, so weight fills a 20 ft container before space does: {t} tonnes. | चावल भारी होता है, इसलिए 20 फ़ुट का कंटेनर जगह से पहले वज़न से भरता है: {t} टन।
c.count | {n} sacks, {t} tonnes | {n} बोरियाँ, {t} टन
c.many | How many containers? | कितने कंटेनर?
c.less | One less | एक कम
c.more | One more | एक ज़्यादा
c.all | {b} containers, {t} tonnes, {n} sacks | {b} कंटेनर, {t} टन, {n} बोरियाँ
c.one | 1 container, {t} tonnes, {n} sacks | 1 कंटेनर, {t} टन, {n} बोरियाँ
p.h | Yours are the yellow ones | पीले वाले आपके हैं
p.to | Where should they go? | कहाँ भेजना है?
o.cotonou | Cotonou, Benin | कोटोनू, बेनिन
o.mombasa | Mombasa, Kenya | मोम्बासा, केन्या
o.jebelali | Jebel Ali, UAE | जेबेल अली, यूएई
o.jeddah | Jeddah, Saudi Arabia | जेद्दा, सऊदी अरब
o.rotterdam | Rotterdam, Netherlands | रॉटरडैम, नीदरलैंड
o.houston | Houston, USA | ह्यूस्टन, अमेरिका
p.papers | Papers for this port | इस बंदरगाह के काग़ज़
a.iec | Import Export Code | आयात निर्यात कोड (IEC)
a.rcmc | APEDA membership certificate | एपीडा सदस्यता प्रमाणपत्र (RCMC)
a.phyto | Plant health certificate | पादप स्वच्छता प्रमाणपत्र
a.rcac | APEDA contract registration | एपीडा अनुबंध पंजीकरण (RCAC)
a.sfda | Saudi food authority listing | सऊदी खाद्य प्राधिकरण में दर्ज इकाई (SFDA)
a.eic | Inspection certificate for Europe | यूरोप के लिए निरीक्षण प्रमाणपत्र (EIC)
a.mill | Mill registered for the USA | अमेरिका के लिए दर्ज मिल
p.price | Price basis | दाम का आधार
i.fob | FOB Visakhapatnam | एफ़.ओ.बी. विशाखापट्टनम
i.cif | CIF your port | सी.आई.एफ़. आपका बंदरगाह
i.fob.t | Our price ends when the rice is on the ship. | चावल जहाज़ पर चढ़ने तक का दाम।
i.cif.t | Our price includes the sea freight and insurance. | समुद्री भाड़ा और बीमा दाम में शामिल।
q.h | Your order, on one page | आपका ऑर्डर, एक पन्ने पर
q.rice | Rice | चावल
q.limits | Limits | सीमाएँ
q.limits.t | Broken {b}%, moisture {m}%, foreign matter {f}%, damaged {d}%, discoloured {c}%, at most | टूटा {b}%, नमी {m}%, बाहरी चीज़ें {f}%, ख़राब दाने {d}%, बदरंग {c}%, ज़्यादा से ज़्यादा
q.sack | Sack | बोरी
q.nobrand | Our own plain print | हमारी सादी छपाई
q.load | Load | माल
q.port | Port | बंदरगाह
q.price | Price | दाम
q.price.t | {i}. Quoted by the day, so it comes with our answer. | {i}। दाम रोज़ बदलता है, इसलिए जवाब के साथ आएगा।
q.who | Company or your name | कंपनी या आपका नाम
q.reach | Email or WhatsApp number | ईमेल या व्हाट्सऐप नंबर
q.sample | Send me a 1 kg sample first | पहले 1 कि.ग्रा. नमूना भेजें
q.send | Send this order request | यह ऑर्डर भेजें
q.e.who | Please write a name. | कृपया नाम लिखें।
q.e.reach | Please write an email, or a number with its country code. | कृपया ईमेल, या देश कोड के साथ नंबर लिखें।
q.sent | Thank you, {w} | धन्यवाद, {w}
q.sent.t | {l} for {o}. This is a concept, so your request stays in this browser and nobody will write to you. | {o} के लिए {l}। यह नमूना साइट है, इसलिए आपका ऑर्डर इसी ब्राउज़र में रहेगा और कोई संपर्क नहीं करेगा।
q.see | See what the exporter sees | देखें निर्यातक को क्या दिखता है
q.note | We answer within one working day. In this concept nothing is sent. | हम एक कामकाजी दिन में जवाब देते हैं। इस नमूने में कुछ भेजा नहीं जाता।
z.scale | Scale of the picture | तस्वीर का पैमाना
z.cm | {n} cm | {n} से.मी.
z.mm | {n} mm | {n} मि.मी.
z.m | {n} m | {n} मी.
t.mill | The mill | मिल
w.h | From wet paddy to a sealed container in nine days | गीले धान से सील कंटेनर तक, नौ दिन में
w.p | Seven steps, and what can go wrong at each one. | सात क़दम, और हर क़दम पर क्या बिगड़ सकता है।
w.1 | Paddy comes in | धान आता है
w.1.t | Each lorry is weighed and tested for moisture before it is unloaded. Too wet, and it goes back. | हर ट्रक तौला जाता है और उतारने से पहले नमी जाँची जाती है। ज़्यादा गीला हो तो लौटता है।
w.2 | Dried slowly | धीरे सुखाना
w.2.t | Fast drying cracks the grain, and a cracked grain breaks in the mill. | तेज़ सुखाने से दाना चटकता है, और चटका दाना मिल में टूटता है।
w.3 | Cleaned and stones removed | सफ़ाई और पत्थर निकालना
w.3.t | Sieves, air and a magnet, one after another. | छलनी, हवा और चुंबक, एक के बाद एक।
w.4 | Husk off, then polished | छिलका उतारना, फिर पॉलिश
w.4.t | Two light polishes break fewer grains than one hard one. | एक सख़्त पॉलिश से बेहतर दो हल्की पॉलिश, दाने कम टूटते हैं।
w.5 | Sorted by length and colour | लंबाई और रंग से छँटाई
w.5.t | Cameras look at every grain. This is where your broken limit is set. | कैमरे हर दाना देखते हैं। टूटे दानों की आपकी सीमा यहीं तय होती है।
w.6 | Weighed and stitched | तौल और सिलाई
w.6.t | Every sack is weighed twice. One in fifty is opened and counted again. | हर बोरी दो बार तौली जाती है। पचास में से एक खोलकर फिर गिनी जाती है।
w.7 | Loaded and sealed | लदाई और सील
w.7.t | You get photos of the empty container, the full one and the seal number. | आपको ख़ाली कंटेनर, भरे कंटेनर और सील नंबर की तस्वीरें मिलती हैं।
t.check | How we check | हम कैसे जाँचते हैं
v.h | The sample you approve is the rice you get | जो नमूना आप पास करें, वही चावल मिले
v.p | Two sealed bags of your approved sample are kept, one with you and one with us, until the ship is unloaded. | आपके पास किए नमूने की दो सीलबंद थैलियाँ रखी जाती हैं, एक आपके पास, एक हमारे पास, जहाज़ ख़ाली होने तक।
v.what | What is measured | क्या नापा जाता है
v.most | At most | ज़्यादा से ज़्यादा
v.how | How | कैसे
v.1 | Broken grains | टूटे दाने
v.1.h | Counted and weighed from 10 grams | 10 ग्राम में से गिनकर और तौलकर
v.1.m | what you choose | जो आप चुनें
v.2 | Moisture | नमी
v.2.h | Meter, three places in every lot | मीटर से, हर लॉट में तीन जगह
v.3 | Foreign matter | बाहरी चीज़ें
v.3.h | Sieve and eye | छलनी और आँख से
v.4 | Damaged grains | ख़राब दाने
v.4.h | By eye on the black tray | काली ट्रे पर आँख से
v.5 | Discoloured grains | बदरंग दाने
v.5.h | Camera sorter, then by eye | कैमरे से, फिर आँख से
v.who | Your own inspector is welcome | आपका अपना निरीक्षक आ सकता है
v.who.t | Name any inspection company. They can stand at the stitching line and at the container door. | कोई भी निरीक्षण कंपनी बताइए। वह सिलाई की जगह और कंटेनर के दरवाज़े पर खड़ी रह सकती है।
t.papers | Papers by country | देश के काग़ज़
y.h | The papers your port will ask for | आपका बंदरगाह कौन से काग़ज़ माँगेगा
y.p | Read from the export authority’s own page on 31 December 2026. Rules change, so every order is checked again. | निर्यात प्राधिकरण के अपने पेज से 31 दिसंबर 2026 को पढ़ा गया। नियम बदलते हैं, इसलिए हर ऑर्डर पर फिर जाँच होती है।
y.all | For every country | हर देश के लिए
y.more | And for these ports | और इन बंदरगाहों के लिए
y.none | Nothing extra on the list | सूची में और कुछ नहीं
y.src | Source: APEDA, requirements for exporting rice | स्रोत: एपीडा, चावल निर्यात की शर्तें
t.plain | Plain text | सादे शब्द
x.h | Dhanora Rice, in plain text | धनोरा राइस, सादे शब्दों में
x.how | How to order | ऑर्डर कैसे करें
x.how.t | On the first page choose the rice, the broken limit, the sack, the number of containers and the port. Then leave a name and an email or WhatsApp number. | पहले पेज पर चावल, टूटे दानों की सीमा, बोरी, कंटेनर और बंदरगाह चुनिए। फिर नाम और ईमेल या व्हाट्सऐप नंबर लिखिए।
x.sacks | Sacks in one container | एक कंटेनर में बोरियाँ
x.sack | Sack | बोरी
x.n | How many | कितनी
t.office | Enquiry board | पूछताछ बोर्ड
f.h | Answer the biggest one first | सबसे बड़े को पहले जवाब दें
f.wait | {t} tonnes waiting for an answer | {t} टन जवाब के इंतज़ार में
f.new | Not answered | जवाब नहीं दिया
f.quoted | Price sent | दाम भेजा
f.sample | Sample sent | नमूना भेजा
f.won | Order won | ऑर्डर मिला
f.lost | Not going ahead | आगे नहीं बढ़ा
f.time | {c} there now | वहाँ अभी {c}
f.ok | Good time to call | फ़ोन का सही समय
f.no | Write, do not call | फ़ोन नहीं, संदेश भेजें
f.state | Where it stands | कहाँ तक पहुँचा
f.t | {t} tonnes | {t} टन
f.b | {b} containers | {b} कंटेनर
f.b1 | 1 container | 1 कंटेनर
f.wants | Wants a sample first | पहले नमूना चाहिए
f.note | Sample buyers, plus anything you sent from the first page. It all stays in this browser. | नमूना ख़रीदार, और जो आपने पहले पेज से भेजा। सब इसी ब्राउज़र में रहता है।
f.clear | Clear what I sent | मेरा भेजा हटाएँ
"""
out = {}
for l in W.strip().split("\n"):
    k, en, hi = [x.strip() for x in l.split(" | ")]
    assert k not in out, k
    out[k] = {"en": en, "hi": hi}
json.dump(out, open("src/data/words.json", "w", encoding="utf8"), ensure_ascii=False, indent=1); print(len(out), "phrases")
