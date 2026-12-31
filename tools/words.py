"""Every word of the site: English | Hindi | French | Arabic. Run after a change: python3 tools/words.py
French and Arabic still need a reading by a native speaker of each before a real company uses them."""
import json
W = """
name | Dhanora Rice | धनोरा राइस | Dhanora Rice | Dhanora Rice
skip | Skip to the page | सीधे पेज पर जाएँ | Aller à la page | انتقل إلى الصفحة
menu | Menu | मेन्यू | Menu | القائمة
close | Close | बंद करें | Fermer | إغلاق
langs | Language | भाषा | Langue | اللغة
n.home | Your order | आपका ऑर्डर | Votre commande | طلبك
n.mill | The mill | मिल | Le moulin | المطحنة
n.check | How we check | जाँच | Nos contrôles | كيف نفحص
n.papers | Papers by port | बंदरगाह के काग़ज़ | Documents par port | مستندات كل ميناء
n.office | For the exporter | निर्यातक के लिए | Côté exportateur | لوحة المُصدّر
n.plain | The whole site as plain text | पूरी साइट सादे शब्दों में | Tout le site en texte simple | الموقع كله كنص بسيط
concept | This is a concept website. Dhanora Rice is not a real company, prices are samples, and nothing you type is sent anywhere. | यह एक नमूना वेबसाइट है। धनोरा राइस असली कंपनी नहीं है, दाम नमूने हैं, और आपका लिखा कहीं नहीं भेजा जाता। | Ceci est un site de démonstration. Dhanora Rice n’est pas une vraie entreprise, les prix sont des exemples et rien de ce que vous écrivez n’est envoyé. | هذا موقع تجريبي. شركة Dhanora Rice ليست حقيقية، والأسعار أمثلة، ولا يُرسل أي شيء تكتبه.
tag | Concept site | नमूना साइट | Site de démonstration | موقع تجريبي
t.home | Dhanora Rice: Indian rice by the container | धनोरा राइस: कंटेनर से भारतीय चावल | Dhanora Rice : riz indien par conteneur | Dhanora Rice: أرز هندي بالحاوية
d.home | Write your rice order in one sentence: grain, broken share, sack, your brand and your port. A concept site in four languages. | एक वाक्य में चावल का ऑर्डर: दाना, टूटे दाने, बोरी, आपका ब्रांड और बंदरगाह। चार भाषाओं में नमूना साइट। | Votre commande de riz en une phrase : grain, brisures, sac, marque et port. Un site de démonstration en quatre langues. | اكتب طلب الأرز في جملة واحدة: الحبة ونسبة الكسر والكيس وعلامتك والميناء. موقع تجريبي بأربع لغات.
h1 | Indian non-basmati rice, milled in Raipur and sold by the container | रायपुर में तैयार भारतीय ग़ैर-बासमती चावल, कंटेनर से बिक्री | Riz indien non basmati, usiné à Raipur et vendu par conteneur | أرز هندي غير بسمتي، يُطحن في رايبور ويُباع بالحاوية
hint | Tap any gold words to change your order. | ऑर्डर बदलने के लिए सुनहरे शब्दों पर टैप करें। | Touchez les mots dorés pour modifier votre commande. | المس الكلمات الذهبية لتغيير طلبك.
say | Send me {boxes} of {rice}, {broken}, in {bag} printed {brand}, to {port}. | मुझे {boxes} {rice} चावल भेजिए, {broken}, {bag} में, जिन पर {brand} छपा हो, {port} तक। | Envoyez-moi {boxes} de riz {rice}, {broken}, en {bag} au nom de {brand}, à {port}. | أرسلوا لي {boxes} من أرز {rice}، {broken}، في {bag} مطبوع عليها {brand}، إلى {port}.
box.one | {n} container | {n} कंटेनर | {n} conteneur | حاوية واحدة
box.two | {n} containers | {n} कंटेनर | {n} conteneurs | حاويتين
box.few | {n} containers | {n} कंटेनर | {n} conteneurs | {n} حاويات
box.many | {n} containers | {n} कंटेनर | {n} conteneurs | {n} حاوية
box.other | {n} containers | {n} कंटेनर | {n} conteneurs | {n} حاوية
s.parboiled.ir64 | parboiled IR-64 | उसना आई.आर.-64 | étuvé IR-64 | IR-64 المسلوق جزئيًا
s.raw.ir64 | white IR-64 | अरवा आई.आर.-64 | blanc IR-64 | IR-64 الأبيض
s.parboiled.swarna | parboiled Swarna | उसना स्वर्णा | étuvé Swarna | سوارنا المسلوق جزئيًا
s.raw.swarna | white Swarna | अरवा स्वर्णा | blanc Swarna | سوارنا الأبيض
s.parboiled.sona | parboiled Sona Masuri | उसना सोना मसूरी | étuvé Sona Masuri | سونا ماسوري المسلوق جزئيًا
s.raw.sona | white Sona Masuri | अरवा सोना मसूरी | blanc Sona Masuri | سونا ماسوري الأبيض
s.broken | {n}% broken | {n}% टूटा | {n} % de brisures | كسر {n}%
s.bag.50 | 50 kg jute sacks | 50 किलो की जूट बोरियों | sacs de jute de 50 kg | أكياس جوت 50 كغ
s.bag.25 | 25 kg white sacks | 25 किलो की सफ़ेद बोरियों | sacs blancs de 25 kg | أكياس بيضاء 25 كغ
s.bag.5 | 5 kg shop packs | 5 किलो के दुकान पैक | sachets de 5 kg | عبوات متجر 5 كغ
s.brand | YOUR BRAND | आपका ब्रांड | VOTRE MARQUE | علامتك
s.other | your port | आपके बंदरगाह | votre port | مينائك
go | Get a price | दाम पूछें | Demander un prix | اطلب سعرًا
sum | {t} tonnes, {n} sacks. Sample guide: ${p} a tonne on the ship. | {t} टन, {n} बोरियाँ। नमूना दाम: जहाज़ पर ${p} प्रति टन। | {t} tonnes, {n} sacs. Prix indicatif : {p} $ la tonne à bord. | {t} طن، {n} كيس. سعر استرشادي: {p}$ للطن على السفينة.
pan.boxes | How many containers? | कितने कंटेनर? | Combien de conteneurs ? | كم حاوية؟
pan.rice | Which rice? | कौन सा चावल? | Quel riz ? | أي أرز؟
pan.broken | How many broken grains can you accept? | कितने टूटे दाने चलेंगे? | Quelle part de brisures acceptez-vous ? | ما نسبة الكسر المقبولة؟
pan.bag | Which sack? | कौन सी बोरी? | Quel sac ? | أي كيس؟
pan.brand | What name should we print? | कौन सा नाम छापें? | Quel nom imprimer ? | ما الاسم الذي نطبعه؟
pan.port | Which port? | कौन सा बंदरगाह? | Quel port ? | أي ميناء؟
next | Next: {w} | आगे: {w} | Suite : {w} | التالي: {w}
nx.rice | the rice | चावल | le riz | الأرز
nx.broken | broken grains | टूटे दाने | les brisures | نسبة الكسر
nx.bag | the sack | बोरी | le sac | الكيس
nx.brand | your name | आपका नाम | votre nom | اسمك
nx.port | the port | बंदरगाह | le port | الميناء
less | One container less | एक कंटेनर कम | Un conteneur de moins | حاوية أقل
more | One container more | एक कंटेनर ज़्यादा | Un conteneur de plus | حاوية إضافية
box.note | One 20 ft container carries {t} tonnes. Rice is heavy, so weight fills it before space does. | 20 फ़ुट का एक कंटेनर {t} टन ले जाता है। चावल भारी है, इसलिए जगह से पहले वज़न भरता है। | Un conteneur de 20 pieds porte {t} tonnes. Le riz est lourd : le poids limite avant le volume. | حاوية 20 قدمًا تحمل {t} طنًا. الأرز ثقيل، فالوزن يكتمل قبل المساحة.
g.kind | Grain | दाना | Grain | الحبة
g.made | Made | तैयारी | Préparation | المعالجة
k.ir64 | IR-64 | आई.आर.-64 | IR-64 | IR-64
k.swarna | Swarna | स्वर्णा | Swarna | سوارنا
k.sona | Sona Masuri | सोना मसूरी | Sona Masuri | سونا ماسوري
k.ir64.t | long, {n} mm | लंबा, {n} मि.मी. | long, {n} mm | طويل، {n} مم
k.swarna.t | medium, {n} mm | मध्यम, {n} मि.मी. | moyen, {n} mm | متوسط، {n} مم
k.sona.t | small and light, {n} mm | छोटा और हल्का, {n} मि.मी. | petit et léger, {n} mm | صغير وخفيف، {n} مم
m.parboiled | Parboiled | उसना | Étuvé | مسلوق جزئيًا
m.parboiled.t | steamed in the husk, golden | छिलके में भाप, सुनहरा | étuvé dans sa balle, doré | مُبخّر بقشره، ذهبي
m.raw | White | अरवा | Blanc | أبيض
m.raw.t | milled without steaming | बिना भाप के तैयार | usiné sans étuvage | مطحون دون تبخير
r.5 | Mostly whole grains | ज़्यादातर साबुत दाने | Presque tout entier | معظمه حبات كاملة
r.15 | A few broken | थोड़े टूटे | Quelques brisures | القليل من الكسر
r.25 | One in four, lower price | चार में एक, दाम कम | Un quart, prix plus bas | الربع، بسعر أقل
r.100 | Only broken rice, lowest price | सिर्फ़ टूटा चावल, सबसे कम दाम | Brisures seules, prix le plus bas | كسر فقط، أقل سعر
kg | {n} kg | {n} किलो | {n} kg | {n} كغ
b.50 | Jute, stitched | जूट, सिली हुई | Jute, cousu | جوت، مخيط
b.25 | Woven white sack | सफ़ेद बुनी बोरी | Sac blanc tissé | كيس أبيض منسوج
b.5 | Shop pack, five in one outer sack | दुकान पैक, बड़ी बोरी में पाँच | Sachet de vente, cinq par sac | عبوة متجر، خمس في كيس
brand.l | Your brand name | आपका ब्रांड नाम | Votre marque | علامتك التجارية
brand.t | It prints on the sacks as you type. | लिखते ही बोरियों पर छपता है। | Il s’imprime sur les sacs à mesure que vous écrivez. | يُطبع على الأكياس أثناء الكتابة.
p.cotonou | Cotonou | कोटोनू | Cotonou | كوتونو
p.mombasa | Mombasa | मोम्बासा | Mombasa | مومباسا
p.jebelali | Jebel Ali | जेबेल अली | Jebel Ali | جبل علي
p.jeddah | Jeddah | जेद्दा | Djeddah | جدة
p.rotterdam | Rotterdam | रॉटरडैम | Rotterdam | روتردام
p.houston | Houston | ह्यूस्टन | Houston | هيوستن
p.other | Another port | कोई और बंदरगाह | Un autre port | ميناء آخر
c.cotonou | Benin | बेनिन | Bénin | بنين
c.mombasa | Kenya | केन्या | Kenya | كينيا
c.jebelali | UAE | यूएई | Émirats | الإمارات
c.jeddah | Saudi Arabia | सऊदी अरब | Arabie saoudite | السعودية
c.rotterdam | Netherlands | नीदरलैंड | Pays-Bas | هولندا
c.houston | USA | अमेरिका | États-Unis | أمريكا
c.other | write its name | नाम लिखिए | écrivez son nom | اكتب اسمه
place | Name of your port | आपके बंदरगाह का नाम | Nom de votre port | اسم مينائك
route | About {k} km by sea from Visakhapatnam. This port asks for: {d}. | विशाखापट्टनम से समुद्र से क़रीब {k} कि.मी.। यह बंदरगाह माँगता है: {d}। | Environ {k} km par mer depuis Visakhapatnam. Ce port demande : {d}. | نحو {k} كم بحرًا من فيساخاباتنام. يطلب هذا الميناء: {d}.
route.o | We check what your port asks for before we quote. | दाम देने से पहले हम आपके बंदरगाह की शर्तें देखते हैं। | Nous vérifions les exigences de votre port avant le devis. | نتحقق من متطلبات مينائك قبل إرسال السعر.
map | Map of the sea route from Visakhapatnam to {p} | विशाखापट्टनम से {p} तक समुद्री रास्ते का नक्शा | Carte de la route maritime de Visakhapatnam à {p} | خريطة الطريق البحري من فيساخاباتنام إلى {p}
vizag | Visakhapatnam | विशाखापट्टनम | Visakhapatnam | فيساخاباتنام
b.non | NON-BASMATI RICE | NON-BASMATI RICE | NON-BASMATI RICE | NON-BASMATI RICE
b.net | NET WEIGHT {n} KG | NET WEIGHT {n} KG | NET WEIGHT {n} KG | NET WEIGHT {n} KG
b.made | PRODUCT OF INDIA | PRODUCT OF INDIA | PRODUCT OF INDIA | PRODUCT OF INDIA
q.h | Your order on one page | आपका ऑर्डर एक पन्ने पर | Votre commande sur une page | طلبك في صفحة واحدة
q.rice | Rice | चावल | Riz | الأرز
q.broken | Broken grains | टूटे दाने | Brisures | الكسر
q.most | {n}% at most | ज़्यादा से ज़्यादा {n}% | {n} % au plus | {n}% كحد أقصى
q.only | Broken rice only | सिर्फ़ टूटा चावल | Brisures seules | أرز مكسور فقط
q.limits | Other limits | बाक़ी सीमाएँ | Autres limites | حدود أخرى
q.limits.t | Moisture {m}%, foreign matter {f}%, damaged {d}%, discoloured {c}% | नमी {m}%, बाहरी चीज़ें {f}%, ख़राब दाने {d}%, बदरंग {c}% | Humidité {m} %, matières étrangères {f} %, endommagés {d} %, décolorés {c} % | رطوبة {m}%، شوائب {f}%، تالف {d}%، متغير اللون {c}%
q.sack | Sacks | बोरियाँ | Sacs | الأكياس
q.print | Print | छपाई | Impression | الطباعة
q.nobrand | Not decided yet | अभी तय नहीं | À décider | لم يُحدد بعد
q.load | Load | माल | Chargement | الحمولة
q.load.t | {b}, {t} tonnes | {b}, {t} टन | {b}, {t} tonnes | {b}، {t} طن
q.port | Port | बंदरगाह | Port | الميناء
q.price | Sample guide | नमूना दाम | Prix indicatif | سعر استرشادي
q.price.t | ${p} a tonne, about ${a} for this order, on the ship at Visakhapatnam. Not an offer. | ${p} प्रति टन, इस ऑर्डर का क़रीब ${a}, विशाखापट्टनम में जहाज़ पर। यह प्रस्ताव नहीं है। | {p} $ la tonne, environ {a} $ pour cette commande, à bord à Visakhapatnam. Ceci n’est pas une offre. | {p}$ للطن، نحو {a}$ لهذا الطلب، على السفينة في فيساخاباتنام. ليس عرضًا رسميًا.
q.docs | Papers for this port | इस बंदरगाह के काग़ज़ | Documents pour ce port | مستندات هذا الميناء
q.basis | What should the price cover? | दाम में क्या शामिल हो? | Que doit couvrir le prix ? | ماذا يشمل السعر؟
i.fob | FOB: until the rice is on the ship | एफ़.ओ.बी.: चावल जहाज़ पर चढ़ने तक | FOB : jusqu’au riz à bord du navire | FOB: حتى تحميل الأرز على السفينة
i.fob.t | You arrange the sea freight and insurance. | समुद्री भाड़ा और बीमा आप करते हैं। | Vous organisez le fret et l’assurance. | أنت ترتب الشحن البحري والتأمين.
i.cif | CIF: until your port | सी.आई.एफ़.: आपके बंदरगाह तक | CIF (CAF) : jusqu’à votre port | CIF: حتى مينائك
i.cif.t | We arrange both. Freight is priced on the day. | दोनों हम करते हैं। भाड़ा उसी दिन तय होता है। | Nous organisons les deux. Le fret se chiffre au jour le jour. | نحن نرتب الاثنين. الشحن يُسعّر في يومه.
q.who | Company or your name | कंपनी या आपका नाम | Société ou votre nom | الشركة أو اسمك
q.reach | Email or WhatsApp number | ईमेल या व्हाट्सऐप नंबर | E-mail ou numéro WhatsApp | البريد أو رقم واتساب
q.sample | Send me a 1 kg sample first | पहले 1 किलो नमूना भेजें | Envoyez-moi d’abord un échantillon de 1 kg | أرسلوا لي عينة 1 كغ أولًا
q.send | Ask for this price | यह दाम पूछें | Demander ce prix | اطلب هذا السعر
q.pdf | Save or print the page | पन्ना सहेजें या छापें | Enregistrer ou imprimer | احفظ الصفحة أو اطبعها
q.link | Copy a link to this order | इस ऑर्डर का लिंक कॉपी करें | Copier le lien de la commande | انسخ رابط الطلب
q.linked | Link copied | लिंक कॉपी हो गया | Lien copié | تم نسخ الرابط
q.back | Change the order | ऑर्डर बदलें | Modifier la commande | عدّل الطلب
q.e.who | Please write a name. | कृपया नाम लिखें। | Écrivez un nom. | اكتب اسمًا من فضلك.
q.e.reach | Please write an email, or a number with its country code. | कृपया ईमेल, या देश कोड के साथ नंबर लिखें। | Écrivez un e-mail, ou un numéro avec son indicatif. | اكتب بريدًا، أو رقمًا مع رمز البلد.
q.sent | Thank you, {w} | धन्यवाद, {w} | Merci, {w} | شكرًا، {w}
q.sent.t | A real mill would now check the freight and the papers, and answer within one working day. This is a concept, so your request stays in this browser and nobody will write to you. | असली मिल अब भाड़ा और काग़ज़ देखकर एक कामकाजी दिन में जवाब देती। यह नमूना साइट है, इसलिए आपका अनुरोध इसी ब्राउज़र में रहेगा और कोई संपर्क नहीं करेगा। | Un vrai moulin vérifierait maintenant le fret et les documents, puis répondrait sous un jour ouvré. Ceci est une démonstration : votre demande reste dans ce navigateur et personne ne vous écrira. | المطحنة الحقيقية ستراجع الآن الشحن والمستندات وترد خلال يوم عمل. هذا موقع تجريبي، فطلبك يبقى في هذا المتصفح ولن يراسلك أحد.
q.see | See what the exporter sees | देखें निर्यातक को क्या दिखता है | Voir le côté exportateur | شاهد ما يراه المُصدّر
q.note | In this concept nothing is sent. | इस नमूने में कुछ भेजा नहीं जाता। | Dans cette démonstration, rien n’est envoyé. | في هذا النموذج لا يُرسل شيء.
a.invoice | Commercial invoice | व्यापारिक बीजक | Facture commerciale | الفاتورة التجارية
a.packing | Packing list | पैकिंग सूची | Liste de colisage | قائمة التعبئة
a.lading | Bill of lading | बिल ऑफ़ लेडिंग | Connaissement | بوليصة الشحن
a.origin | Certificate of origin | मूल देश प्रमाणपत्र | Certificat d’origine | شهادة المنشأ
a.phyto | Plant health certificate | पादप स्वच्छता प्रमाणपत्र | Certificat phytosanitaire | شهادة صحة النبات
a.weight | Weight and quality certificate | वज़न और गुणवत्ता प्रमाणपत्र | Certificat de poids et de qualité | شهادة الوزن والجودة
a.iec | Import Export Code | आयात निर्यात कोड (IEC) | Code import-export indien (IEC) | رمز الاستيراد والتصدير (IEC)
a.rcmc | APEDA membership certificate | एपीडा सदस्यता प्रमाणपत्र | Certificat d’adhésion à l’APEDA | شهادة عضوية APEDA
a.rcac | APEDA contract registration | एपीडा अनुबंध पंजीकरण | Enregistrement du contrat à l’APEDA | تسجيل العقد لدى APEDA
a.besc | Cargo tracking note (BESC) | माल ट्रैकिंग नोट (BESC) | Bordereau de suivi de cargaison (BESC) | مذكرة تتبع الشحنة (BESC)
a.permit | Benin’s import authorisation | बेनिन की आयात अनुमति | Autorisation d’importation du Bénin | تصريح الاستيراد من بنين
a.coc | Kenya’s certificate of conformity (PVoC) | केन्या का अनुरूपता प्रमाणपत्र (PVoC) | Certificat de conformité du Kenya (PVoC) | شهادة المطابقة الكينية (PVoC)
a.health | Health certificate | स्वास्थ्य प्रमाणपत्र | Certificat sanitaire | شهادة صحية
a.sfda | Saudi food authority approval (SFDA) | सऊदी खाद्य प्राधिकरण की मंज़ूरी (SFDA) | Agrément de l’autorité saoudienne (SFDA) | موافقة هيئة الغذاء والدواء السعودية
a.eic | Inspection certificate for Europe (EIC) | यूरोप के लिए निरीक्षण प्रमाणपत्र (EIC) | Certificat d’inspection pour l’Europe (EIC) | شهادة تفتيش لأوروبا (EIC)
a.mill | A mill registered for the USA | अमेरिका के लिए दर्ज मिल | Un moulin enregistré pour les États-Unis | مطحنة مسجلة للولايات المتحدة
by.we | we arrange it | हम कराते हैं | nous nous en chargeons | نحن نرتبها
by.you | you arrange it | आप कराते हैं | à votre charge | أنت ترتبها
t.mill | The mill | मिल | Le moulin | المطحنة
w.h | What the mill does to your rice | मिल आपके चावल के साथ क्या करती है | Ce que le moulin fait à votre riz | ماذا تفعل المطحنة بأرزك
w.p | Five stages, and the thing that can go wrong at each one. | पाँच चरण, और हर चरण पर क्या बिगड़ सकता है। | Cinq étapes, et ce qui peut mal tourner à chacune. | خمس مراحل، وما قد يسوء في كل منها.
w.1 | Paddy arrives in its husk | धान छिलके समेत आता है | Le paddy arrive dans sa balle | يصل الأرز بقشره
w.1.t | Every lorry is weighed and tested for moisture before it is unloaded. Paddy that is too wet goes back, because wet grain cracks and spoils. | हर ट्रक तौला जाता है और उतारने से पहले नमी जाँची जाती है। ज़्यादा गीला धान लौटता है, क्योंकि गीला दाना चटकता और ख़राब होता है। | Chaque camion est pesé et son humidité mesurée avant déchargement. Un paddy trop humide repart, car le grain se fend et s’abîme. | تُوزن كل شاحنة وتُقاس رطوبتها قبل التفريغ. الأرز الرطب جدًا يعود، لأن الحبة الرطبة تتشقق وتفسد.
w.2 | Parboiled rice is steamed first | उसना चावल पहले भाप में पकता है | Le riz étuvé passe d’abord à la vapeur | الأرز المسلوق جزئيًا يُبخّر أولًا
w.2.t | It is soaked, steamed and dried slowly while still in the husk. That turns it golden and makes it harder, so fewer grains break later. White rice skips this stage. | इसे छिलके में ही भिगोया, भाप दी और धीरे सुखाया जाता है। इससे दाना सुनहरा और सख़्त होता है और कम टूटता है। अरवा चावल में यह चरण नहीं होता। | Il est trempé, passé à la vapeur et séché lentement dans sa balle. Il devient doré et plus dur, donc casse moins. Le riz blanc saute cette étape. | يُنقع ويُبخّر ويُجفف ببطء داخل قشره. فيصبح ذهبيًا وأصلب فيقل كسره. الأرز الأبيض يتخطى هذه المرحلة.
w.3 | Husk off, polished, then sorted | छिलका उतरा, पॉलिश, फिर छँटाई | Décortiqué, blanchi, puis trié | يُقشر ويُلمّع ثم يُفرز
w.3.t | Some grains always break in the machines. Sieves separate them by length and mix back only the share you ordered. Cameras throw out stones and dark grains. | मशीनों में कुछ दाने हमेशा टूटते हैं। छलनियाँ उन्हें लंबाई से अलग करती हैं और उतना ही मिलाती हैं जितना आपने कहा। कैमरे पत्थर और काले दाने निकालते हैं। | Des grains cassent toujours. Les tamis les séparent par longueur et ne remettent que la part commandée. Des caméras écartent pierres et grains sombres. | تنكسر بعض الحبات دائمًا. تفصلها المناخل حسب الطول وتعيد فقط النسبة التي طلبتها. وتُبعد الكاميرات الحصى والحبات الداكنة.
w.4 | Weighed, filled and stitched | तौल, भराई और सिलाई | Pesé, ensaché et cousu | يُوزن ويُعبأ ويُخاط
w.4.t | Each sack is weighed before and after stitching. One in fifty is opened and weighed again. | हर बोरी सिलाई से पहले और बाद में तौली जाती है। पचास में एक खोलकर फिर तौली जाती है। | Chaque sac est pesé avant et après la couture. Un sur cinquante est rouvert et repesé. | يُوزن كل كيس قبل الخياطة وبعدها. ويُفتح واحد من كل خمسين ويُوزن ثانية.
w.5 | Loaded and sealed | लदाई और सील | Chargé et scellé | يُحمّل ويُختم
w.5.t | You get photos of the empty container, the full one and the seal number before the lorry leaves for Visakhapatnam. | ट्रक के विशाखापट्टनम निकलने से पहले आपको ख़ाली कंटेनर, भरे कंटेनर और सील नंबर की तस्वीरें मिलती हैं। | Vous recevez les photos du conteneur vide, du conteneur plein et du numéro de scellé avant le départ pour Visakhapatnam. | تصلك صور الحاوية فارغة ثم ممتلئة ورقم الختم قبل انطلاق الشاحنة إلى فيساخاباتنام.
t.check | How we check | जाँच | Nos contrôles | كيف نفحص
v.h | The sample you approve is the rice you get | जो नमूना आप पास करें, वही चावल मिले | L’échantillon approuvé est le riz livré | العينة التي توافق عليها هي الأرز الذي تستلمه
v.p | Two sealed bags of your approved sample are kept until the ship is unloaded, one with you and one with us. | आपके पास किए नमूने की दो सीलबंद थैलियाँ जहाज़ ख़ाली होने तक रखी जाती हैं, एक आपके पास, एक हमारे पास। | Deux sachets scellés de l’échantillon approuvé sont conservés jusqu’au déchargement, un chez vous, un chez nous. | يُحفظ كيسان مختومان من العينة المعتمدة حتى تفريغ السفينة، واحد لديك وواحد لدينا.
v.see | See what each grade looks like | हर ग्रेड कैसा दिखता है | À quoi ressemble chaque qualité | شاهد شكل كل درجة
v.see.t | Computer-made pictures with the right share of broken grains in each heap. | कंप्यूटर से बनी तस्वीरें, हर ढेर में टूटे दानों का सही हिस्सा। | Images de synthèse avec la bonne part de brisures dans chaque tas. | صور مصنوعة بالحاسوب بنسبة الكسر الصحيحة في كل كومة.
v.what | What is measured | क्या नापा जाता है | Ce qui est mesuré | ما الذي يُقاس
v.most | At most | ज़्यादा से ज़्यादा | Au plus | الحد الأقصى
v.how | How | कैसे | Comment | كيف
v.1 | Broken grains | टूटे दाने | Brisures | الكسر
v.1.h | Counted and weighed from a sample | नमूने में गिनकर और तौलकर | Comptées et pesées sur échantillon | تُعد وتُوزن من عينة
v.1.m | what you choose | जो आप चुनें | votre choix | ما تختاره
v.2 | Moisture | नमी | Humidité | الرطوبة
v.2.h | Meter, three places in every lot | मीटर से, हर लॉट में तीन जगह | Au testeur, à trois endroits par lot | بالمقياس، في ثلاثة مواضع من كل دفعة
v.3 | Foreign matter | बाहरी चीज़ें | Matières étrangères | الشوائب
v.3.h | Sieve and eye | छलनी और आँख से | Au tamis et à l’œil | بالمنخل والعين
v.4 | Damaged grains | ख़राब दाने | Grains endommagés | حبات تالفة
v.4.h | By eye, on a dark tray | काली ट्रे पर आँख से | À l’œil, sur plateau sombre | بالعين على صينية داكنة
v.5 | Discoloured grains | बदरंग दाने | Grains décolorés | حبات متغيرة اللون
v.5.h | Camera sorter, then by eye | कैमरे से, फिर आँख से | Trieuse optique, puis à l’œil | فارز بالكاميرا ثم بالعين
v.rule | A grain counts as broken when less than three quarters of it is left. | दाने का तीन-चौथाई से कम हिस्सा बचे, तो वह टूटा गिना जाता है। | Un grain compte comme brisé s’il en reste moins des trois quarts. | تُعد الحبة مكسورة إذا بقي منها أقل من ثلاثة أرباعها.
v.who | Your own inspector is welcome | आपका अपना निरीक्षक आ सकता है | Votre propre inspecteur est le bienvenu | مرحبًا بمفتشك الخاص
v.who.t | Name any inspection company. They can stand at the stitching line and at the container door. | कोई भी निरीक्षण कंपनी बताइए। वह सिलाई की जगह और कंटेनर के दरवाज़े पर खड़ी रह सकती है। | Désignez la société d’inspection de votre choix. Elle peut se tenir à la couture et à la porte du conteneur. | سمِّ أي شركة تفتيش. يمكنها الوقوف عند خط الخياطة وباب الحاوية.
t.papers | Papers by port | बंदरगाह के काग़ज़ | Documents par port | مستندات كل ميناء
y.h | The papers your port asks for, and who gets them | आपका बंदरगाह कौन से काग़ज़ माँगता है, और कौन लाता है | Les documents demandés par votre port, et qui s’en charge | المستندات التي يطلبها ميناؤك، ومن يرتبها
y.p | Checked on 31 December 2026. Rules change, so every order is checked again before we quote. | 31 दिसंबर 2026 को जाँचा गया। नियम बदलते हैं, इसलिए दाम देने से पहले हर ऑर्डर फिर जाँचा जाता है। | Vérifié le 31 décembre 2026. Les règles changent : chaque commande est revérifiée avant le devis. | رُوجعت في 31 ديسمبر 2026. القواعد تتغير، لذا يُراجع كل طلب قبل إرسال السعر.
y.all | You get these with every order | ये हर ऑर्डर के साथ मिलते हैं | Avec chaque commande | تحصل عليها مع كل طلب
y.more | Added for each port | हर बंदरगाह के लिए अलग से | En plus, selon le port | إضافات كل ميناء
y.ours | What an Indian rice exporter must hold | भारतीय चावल निर्यातक के पास क्या होना चाहिए | Ce qu’un exportateur indien doit détenir | ما يجب أن يملكه مُصدّر الأرز الهندي
y.src | Sources | स्रोत | Sources | المصادر
y.prices | Where the sample prices come from | नमूना दाम कहाँ से आए | D’où viennent les prix indicatifs | من أين جاءت الأسعار الاسترشادية
y.prices.t | In the week of 11 December 2026, Indian 5% broken parboiled rice was reported at $398 to $404 a tonne and white at $400 to $407, on the ship. Other grades here are samples built around those figures. | 11 दिसंबर 2026 के सप्ताह में 5% टूटा भारतीय उसना चावल जहाज़ पर $398 से $404 प्रति टन और अरवा $400 से $407 बताया गया। बाक़ी ग्रेड के दाम इन्हीं के आसपास बने नमूने हैं। | Dans la semaine du 11 décembre 2026, le riz indien étuvé 5 % était coté de 398 à 404 $ la tonne et le blanc de 400 à 407 $, à bord. Les autres qualités sont des exemples construits autour de ces chiffres. | في أسبوع 11 ديسمبر 2026 بلغ سعر الأرز الهندي المسلوق جزئيًا بكسر 5% ما بين 398 و404 دولارات للطن، والأبيض ما بين 400 و407، على السفينة. الدرجات الأخرى هنا أمثلة مبنية على هذه الأرقام.
t.plain | Plain text | सादे शब्द | Texte simple | نص بسيط
x.h | Dhanora Rice in plain text | धनोरा राइस, सादे शब्दों में | Dhanora Rice en texte simple | Dhanora Rice كنص بسيط
x.how | How to order | ऑर्डर कैसे करें | Comment commander | كيف تطلب
x.how.t | The first page is one sentence. Change the gold words to the containers, rice, broken share, sack, brand and port you want, then press Get a price. | पहला पेज एक वाक्य है। सुनहरे शब्दों में अपने कंटेनर, चावल, टूटे दाने, बोरी, ब्रांड और बंदरगाह चुनिए, फिर “दाम पूछें” दबाइए। | La première page est une phrase. Changez les mots dorés : conteneurs, riz, brisures, sac, marque et port, puis demandez un prix. | الصفحة الأولى جملة واحدة. غيّر الكلمات الذهبية: الحاويات والأرز والكسر والكيس والعلامة والميناء، ثم اطلب سعرًا.
x.sacks | Sacks in one container | एक कंटेनर में बोरियाँ | Sacs par conteneur | الأكياس في حاوية واحدة
t.office | Enquiry board | पूछताछ बोर्ड | Tableau des demandes | لوحة الطلبات
f.h | Answer the biggest one first | सबसे बड़े को पहले जवाब दें | Répondez d’abord à la plus grosse | أجب عن الأكبر أولًا
f.wait | {t} tonnes waiting for an answer | {t} टन जवाब के इंतज़ार में | {t} tonnes en attente de réponse | {t} طن بانتظار الرد
f.new | Not answered | जवाब नहीं दिया | Sans réponse | دون رد
f.quoted | Price sent | दाम भेजा | Prix envoyé | أُرسل السعر
f.sample | Sample sent | नमूना भेजा | Échantillon envoyé | أُرسلت العينة
f.won | Order won | ऑर्डर मिला | Commande gagnée | تم الفوز بالطلب
f.lost | Not going ahead | आगे नहीं बढ़ा | Sans suite | لن يستمر
f.time | {c} there now | वहाँ अभी {c} | {c} là-bas | الساعة هناك {c}
f.ok | Good time to call | फ़ोन का सही समय | Bon moment pour appeler | وقت مناسب للاتصال
f.no | Write, do not call | फ़ोन नहीं, संदेश भेजें | Écrivez plutôt | راسل ولا تتصل
f.state | Where it stands | कहाँ तक पहुँचा | Où en est-on | الحالة
f.t | {t} tonnes | {t} टन | {t} tonnes | {t} طن
f.wants | Wants a sample first | पहले नमूना चाहिए | Veut d’abord un échantillon | يريد عينة أولًا
f.note | Sample buyers, plus anything you sent from the first page. It all stays in this browser. | नमूना ख़रीदार, और जो आपने पहले पेज से भेजा। सब इसी ब्राउज़र में रहता है। | Acheteurs fictifs, plus vos envois depuis la première page. Tout reste dans ce navigateur. | مشترون للمثال، وما أرسلته من الصفحة الأولى. كله يبقى في هذا المتصفح.
f.clear | Clear what I sent | मेरा भेजा हटाएँ | Effacer mes envois | احذف ما أرسلته
"""
out = {}
for l in W.strip().split("\n"):
    P = [x.strip() for x in l.split(" | ")]; assert len(P) == 5, l; assert P[0] not in out, P[0]
    out[P[0]] = dict(zip(("en", "hi", "fr", "ar"), P[1:]))
json.dump(out, open("src/data/words.json", "w", encoding="utf8"), ensure_ascii=False, indent=1); print(len(out), "phrases")
