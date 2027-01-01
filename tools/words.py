"""Every word of the site: English | Hindi | French | Arabic. Run after a change: python3 tools/words.py
French and Arabic still need a reading by a native speaker of each before a real company uses them."""
import json
W = """
name | Dhanora Rice | धनोरा राइस | Dhanora Rice | Dhanora Rice
skip | Skip to the page | सीधे पेज पर जाएँ | Aller à la page | انتقل إلى الصفحة
menu | Menu | मेन्यू | Menu | القائمة
close | Close | बंद करें | Fermer | إغلاق
langs | Language | भाषा | Langue | اللغة
concept | This is a concept website. Dhanora Rice is not a real company, prices are samples, and nothing you type is sent anywhere. | यह एक नमूना वेबसाइट है। धनोरा राइस असली कंपनी नहीं है, दाम नमूने हैं, और आपका लिखा कहीं नहीं भेजा जाता। | Ceci est un site de démonstration. Dhanora Rice n’est pas une vraie entreprise, les prix sont des exemples et rien de ce que vous écrivez n’est envoyé. | هذا موقع تجريبي. شركة Dhanora Rice ليست حقيقية، والأسعار أمثلة، ولا يُرسل أي شيء تكتبه.
tag | Concept site | नमूना साइट | Site de démonstration | موقع تجريبي
t.home | Dhanora Rice: Indian rice by the container | धनोरा राइस: कंटेनर से भारतीय चावल | Dhanora Rice : riz indien par conteneur | Dhanora Rice: أرز هندي بالحاوية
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
q.e.who | Please write a name. | कृपया नाम लिखें। | Écrivez un nom. | اكتب اسمًا من فضلك.
q.e.reach | Please write an email, or a number with its country code. | कृपया ईमेल, या देश कोड के साथ नंबर लिखें। | Écrivez un e-mail, ou un numéro avec son indicatif. | اكتب بريدًا، أو رقمًا مع رمز البلد.
q.sent | Thank you, {w} | धन्यवाद, {w} | Merci, {w} | شكرًا، {w}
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
v.h | The sample you approve is the rice you get | जो नमूना आप पास करें, वही चावल मिले | L’échantillon approuvé est le riz livré | العينة التي توافق عليها هي الأرز الذي تستلمه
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
f.t | {t} tonnes | {t} टन | {t} tonnes | {t} طن
n.about | The mill | मिल | Le moulin | المطحنة
n.rice | Our rice | हमारा चावल | Nos riz | أرزنا
n.steps | Field to ship | खेत से जहाज़ | Du champ au navire | من الحقل إلى السفينة
n.brand | Your brand | आपका ब्रांड | Votre marque | علامتك
n.ports | Ports and papers | बंदरगाह और काग़ज़ | Ports et documents | الموانئ والمستندات
n.order | Your order | आपका ऑर्डर | Votre commande | طلبك
n.faq | Questions | सवाल | Questions | الأسئلة
h.1 | Rice from Chhattisgarh, by the container | छत्तीसगढ़ का चावल, कंटेनर भर | Le riz du Chhattisgarh, par conteneur | أرز تشاتيسغار بالحاوية
h.p | Non-basmati rice, milled in Raipur, packed under your own brand and shipped to your port. | ग़ैर-बासमती चावल, रायपुर में तैयार, आपके ब्रांड में पैक और आपके बंदरगाह तक रवाना। | Riz non basmati, usiné à Raipur, ensaché à votre marque et expédié jusqu’à votre port. | أرز غير بسمتي، يُطحن في رايبور، ويُعبأ بعلامتك ويُشحن إلى مينائك.
h.wa | Ask on WhatsApp | व्हाट्सऐप पर पूछें | Écrire sur WhatsApp | اسأل عبر واتساب
e.1 | Smallest order | सबसे छोटा ऑर्डर | Commande minimale | أصغر طلب
e.1.t | One container, 26 tonnes | एक कंटेनर, 26 टन | Un conteneur, 26 tonnes | حاوية واحدة، 26 طنًا
e.2 | Loading port | लदाई का बंदरगाह | Port de chargement | ميناء التحميل
e.2.t | Visakhapatnam, India | विशाखापट्टनम, भारत | Visakhapatnam, Inde | فيساخاباتنام، الهند
e.3 | We write to you in | हम लिखते हैं | Nous écrivons en | نراسلك بـ
e.3.t | English, Hindi, French or Arabic | अंग्रेज़ी, हिन्दी, फ़्रेंच या अरबी | Anglais, hindi, français ou arabe | الإنجليزية أو الهندية أو الفرنسية أو العربية
e.4 | You get a price | दाम मिलता है | Vous recevez un prix | يصلك السعر
e.4.t | Within one working day | एक कामकाजी दिन में | Sous un jour ouvré | خلال يوم عمل واحد
a.h | Grown, milled and packed in one place | एक ही जगह उगा, तैयार हुआ और पैक हुआ | Cultivé, usiné et ensaché au même endroit | يُزرع ويُطحن ويُعبأ في مكان واحد
a.p | Chhattisgarh is known in India as the bowl of rice. The mill stands in the middle of it, so the paddy travels a short way, and one team answers for it from the lorry to the ship. | छत्तीसगढ़ को धान का कटोरा कहा जाता है। मिल इसके बीच में है, इसलिए धान कम दूर चलता है, और ट्रक से जहाज़ तक एक ही टीम जवाब देती है। | En Inde, le Chhattisgarh est surnommé le bol de riz. Le moulin se trouve en son centre : le paddy voyage peu, et une seule équipe en répond, du camion au navire. | تُعرف تشاتيسغار في الهند بأنها وعاء الأرز. تقع المطحنة في وسطها، فيقطع الأرز مسافة قصيرة، ويتولى فريق واحد مسؤوليته من الشاحنة إلى السفينة.
a.v1 | One mill, one team, one number to ring | एक मिल, एक टीम, एक ही फ़ोन नंबर | Un moulin, une équipe, un seul numéro | مطحنة واحدة وفريق واحد ورقم واحد
a.v2 | Photos of your container, empty and full | आपके कंटेनर की तस्वीरें, ख़ाली और भरा हुआ | Les photos de votre conteneur, vide puis plein | صور حاويتك فارغة وممتلئة
a.v3 | Your own inspector is welcome at any stage | आपका निरीक्षक किसी भी चरण पर आ सकता है | Votre inspecteur est le bienvenu à chaque étape | مفتشك مرحب به في أي مرحلة
r.h | Four kinds of rice, up close | चार तरह का चावल, बिल्कुल पास से | Quatre riz, vus de tout près | أربعة أنواع من الأرز عن قرب
r.p | Point at one to open it. Prices are samples, for a tonne on the ship with 5% broken. | किसी एक पर जाइए, वह खुल जाएगा। दाम नमूने हैं, 5% टूटे चावल के एक टन के लिए, जहाज़ पर। | Survolez-en un pour l’ouvrir. Prix indicatifs, la tonne à bord avec 5 % de brisures. | مرّر على أحدها ليُفتح. الأسعار استرشادية للطن على السفينة بنسبة كسر 5%.
r.u1 | Everyday white rice. Cooks dry, and the grains stay apart. | रोज़ का सफ़ेद चावल। खिला-खिला पकता है। | Le riz blanc de tous les jours. Grains secs et détachés. | أرز أبيض لكل يوم. حباته جافة ومنفصلة بعد الطهي.
r.u2 | For big pots and long cooking. It keeps its shape in sauce. | बड़े बर्तन और देर तक पकाने के लिए। शोरबे में भी दाना साबुत रहता है। | Pour les grandes marmites et les longues cuissons. Il se tient dans la sauce. | للقدور الكبيرة والطهي الطويل. يحافظ على شكله في الصلصة.
r.u3 | A softer, rounder grain for daily plates. | रोज़ की थाली के लिए नरम, गोल दाना। | Un grain plus tendre et plus rond, pour l’assiette du quotidien. | حبة أطرى وأكثر استدارة للأطباق اليومية.
r.u4 | Small, light and quick to cook. Good for shop packs. | छोटा, हल्का और जल्दी पकने वाला। दुकान के पैक के लिए अच्छा। | Petit, léger, vite cuit. Idéal en sachets de vente. | صغير وخفيف وسريع الطهي. مناسب لعبوات المتاجر.
r.price | ${p} a tonne | ${p} प्रति टन | {p} $ la tonne | {p}$ للطن
x.h | From the field to the ship | खेत से जहाज़ तक | Du champ jusqu’au navire | من الحقل إلى السفينة
x.1 | The fields turn gold | खेत सुनहरे हो जाते हैं | Les champs deviennent dorés | تتحول الحقول إلى اللون الذهبي
x.1.t | The main crop is cut from November. The mill buys paddy, which is rice still in its husk. | मुख्य फ़सल नवंबर से कटती है। मिल धान ख़रीदती है, यानी छिलके वाला चावल। | La grande récolte commence en novembre. Le moulin achète du paddy : du riz encore dans sa balle. | يبدأ حصاد الموسم الرئيسي في نوفمبر. تشتري المطحنة الأرز بقشره.
z.h | Broken grains decide the price | दाम टूटे दानों से तय होता है | Ce sont les brisures qui font le prix | الكسر هو ما يحدد السعر
z.p | Slide to compare. On one side 5 grains in 100 are broken, on the other 25. | खिसकाकर तुलना कीजिए। एक तरफ़ 100 में 5 दाने टूटे हैं, दूसरी तरफ़ 25। | Faites glisser pour comparer. D’un côté 5 grains brisés sur 100, de l’autre 25. | اسحب للمقارنة. في جهة 5 حبات مكسورة من كل 100، وفي الأخرى 25.
z.l | Compare 5% and 25% broken | 5% और 25% टूटे की तुलना | Comparer 5 % et 25 % de brisures | قارن بين كسر 5% و25%
b.h | Your name on our sacks | हमारी बोरियों पर आपका नाम | Votre nom sur nos sacs | اسمك على أكياسنا
b.p | Type it and watch it print. 50 kg jute, 25 kg white sacks or 5 kg shop packs. | लिखिए और छपते देखिए। 50 किलो जूट, 25 किलो सफ़ेद बोरी या 5 किलो के दुकान पैक। | Écrivez-le et regardez-le s’imprimer. Jute de 50 kg, sacs blancs de 25 kg ou sachets de 5 kg. | اكتبه وشاهده يُطبع. جوت 50 كغ أو أكياس بيضاء 25 كغ أو عبوات متجر 5 كغ.
g.h | Six ports, and what each one asks for | छह बंदरगाह, और हर एक क्या माँगता है | Six ports, et ce que chacun demande | ستة موانئ، وما يطلبه كل منها
g.p | Point at a port to follow the ship. Papers were checked on 31 December 2026, and we check again before every quote. | किसी बंदरगाह पर जाइए और जहाज़ का रास्ता देखिए। काग़ज़ 31 दिसंबर 2026 को जाँचे गए, और हर दाम से पहले फिर जाँचते हैं। | Survolez un port pour suivre le navire. Documents vérifiés le 31 décembre 2026, puis à nouveau avant chaque devis. | مرّر على ميناء لتتبع السفينة. تم التحقق من المستندات في 31 ديسمبر 2026، ونتحقق مجددًا قبل كل عرض سعر.
g.km | {k} km by sea | समुद्र से {k} कि.मी. | {k} km par mer | {k} كم بحرًا
g.all | With every order | हर ऑर्डर के साथ | Avec chaque commande | مع كل طلب
o.h | Write your order in one sentence | एक वाक्य में अपना ऑर्डर लिखिए | Votre commande en une phrase | اكتب طلبك في جملة واحدة
o.page | See it on one page | एक पन्ने पर देखें | La voir sur une page | شاهده في صفحة واحدة
f.h | What buyers ask us | ख़रीदार हमसे क्या पूछते हैं | Ce que les acheteurs demandent | ماذا يسألنا المشترون
f.1 | Can I see the rice before I buy? | क्या ख़रीदने से पहले चावल देख सकते हैं? | Puis-je voir le riz avant d’acheter ? | هل يمكنني رؤية الأرز قبل الشراء؟
f.1.t | Yes. We send a 1 kg sample. When you approve it, two sealed bags are kept until the ship is unloaded, one with you and one with us. | हाँ। हम 1 किलो का नमूना भेजते हैं। आपके पास करने पर दो सीलबंद थैलियाँ जहाज़ ख़ाली होने तक रखी जाती हैं, एक आपके पास, एक हमारे पास। | Oui. Nous envoyons un échantillon de 1 kg. Une fois approuvé, deux sachets scellés sont gardés jusqu’au déchargement : un chez vous, un chez nous. | نعم. نرسل عينة 1 كغ. وعند موافقتك نحتفظ بكيسين مختومين حتى تفريغ السفينة، واحد لديك وواحد لدينا.
f.2 | How long until it sails? | जहाज़ कब रवाना होगा? | Combien de temps avant le départ ? | كم يستغرق حتى الإبحار؟
f.2.t | You get a date together with the price. It depends on how soon your sack print is approved and when the next ship leaves, so we do not promise one before. | तारीख़ दाम के साथ मिलती है। यह इस पर टिकी है कि बोरी की छपाई कब पास होती है और अगला जहाज़ कब जाता है, इसलिए हम पहले वादा नहीं करते। | Vous recevez une date avec le prix. Elle dépend de la validation de l’impression des sacs et du prochain navire : nous ne la promettons pas avant. | تحصل على الموعد مع السعر. يعتمد ذلك على موعد موافقتك على طباعة الأكياس وموعد السفينة التالية، لذلك لا نعد بموعد قبل ذلك.
f.3 | How do I pay? | भुगतान कैसे होगा? | Comment se fait le paiement ? | كيف أدفع؟
f.3.t | Most first orders use a letter of credit, or a part in advance and the rest against the shipping papers. It is agreed in writing before anything is milled. | पहले ऑर्डर में अक्सर लेटर ऑफ़ क्रेडिट, या कुछ रक़म पहले और बाक़ी जहाज़ के काग़ज़ों पर। सब कुछ मिलिंग से पहले लिखित में तय होता है। | Le plus souvent, une première commande passe par une lettre de crédit, ou un acompte puis le solde contre les documents d’expédition. Tout est convenu par écrit avant l’usinage. | غالبًا ما تتم الطلبات الأولى باعتماد مستندي، أو بجزء مقدم والباقي مقابل مستندات الشحن. يُتفق على ذلك كتابةً قبل بدء الطحن.
f.4 | Can I send someone to check the loading? | क्या लदाई देखने किसी को भेज सकते हैं? | Puis-je envoyer quelqu’un contrôler le chargement ? | هل يمكنني إرسال من يفحص التحميل؟
f.4.t | Yes, any inspection company you name. They can stand at the stitching line and at the container door. | हाँ, जिस निरीक्षण कंपनी का नाम आप दें। वह सिलाई की जगह और कंटेनर के दरवाज़े पर खड़ी रह सकती है। | Oui, la société d’inspection de votre choix. Elle peut se tenir à la couture et à la porte du conteneur. | نعم، أي شركة تفتيش تختارها. يمكنها الوقوف عند خط الخياطة وعند باب الحاوية.
f.5 | Do you sell basmati? | क्या आप बासमती बेचते हैं? | Vendez-vous du basmati ? | هل تبيعون البسمتي؟
f.5.t | No. Basmati grows further north. We mill what grows around us, and that is where we can help you. | नहीं। बासमती उत्तर में उगता है। हम वही तैयार करते हैं जो हमारे आस-पास उगता है, और उसी में आपके काम आ सकते हैं। | Non. Le basmati pousse plus au nord. Nous usinons ce qui pousse autour de nous, et c’est là que nous pouvons vous aider. | لا. ينمو البسمتي شمالًا. نحن نطحن ما ينمو حولنا، وفي ذلك يمكننا مساعدتك.
j.h | Tell us where to send your price | बताइए, दाम कहाँ भेजें | Où devons-nous envoyer votre prix ? | أخبرنا أين نرسل السعر
j.now | Your order now | अभी आपका ऑर्डर | Votre commande | طلبك الآن
j.edit | Change it | बदलें | La modifier | عدّله
j.again | Write another | दूसरा लिखें | En écrire une autre | اكتب طلبًا آخر
j.sent | This is a concept, so nothing was sent and nobody will write to you. A real mill would check the freight and the papers, and answer within one working day. | यह नमूना साइट है, इसलिए कुछ भेजा नहीं गया और कोई आपको नहीं लिखेगा। असली मिल भाड़ा और काग़ज़ देखकर एक कामकाजी दिन में जवाब देती। | Ceci est une démonstration : rien n’a été envoyé et personne ne vous écrira. Un vrai moulin vérifierait le fret et les documents, puis répondrait sous un jour ouvré. | هذا نموذج تجريبي، فلم يُرسل شيء ولن يراسلك أحد. المطحنة الحقيقية تتحقق من الشحن والمستندات وترد خلال يوم عمل واحد.
u.addr | Sample address, Raipur, Chhattisgarh | नमूना पता, रायपुर, छत्तीसगढ़ | Adresse fictive, Raipur, Chhattisgarh | عنوان تجريبي، رايبور، تشاتيسغار
u.tel | Sample number, 00000 00000 | नमूना नंबर, 00000 00000 | Numéro fictif, 00000 00000 | رقم تجريبي، 00000 00000
u.people | The people in the photographs are generated. | तस्वीरों के लोग बनाए हुए हैं। | Les personnes sur les photos sont générées. | الأشخاص في الصور مولّدون بالحاسوب.
hint | Tap any gold words to change your order. | ऑर्डर बदलने के लिए सुनहरे शब्दों पर टैप करें। | Touchez les mots dorés pour modifier votre commande. | المس الكلمات الذهبية لتغيير طلبك.
"""
out = {}
for l in W.strip().split("\n"):
    P = [x.strip() for x in l.split(" | ")]; assert len(P) == 5, l; assert P[0] not in out, P[0]
    out[P[0]] = dict(zip(("en", "hi", "fr", "ar"), P[1:]))
json.dump(out, open("src/data/words.json", "w", encoding="utf8"), ensure_ascii=False, indent=1); print(len(out), "phrases")
