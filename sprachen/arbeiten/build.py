#!/usr/bin/env python3
# Build der Sprachfassungen für „So arbeiten wir“ (EN 23653 / DE 23649)
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).parent
EN = (HERE / 'en.html').read_text()
EN_URL = 'https://medizin-aktuell.eu/en/how-we-work/'
DE_URL = 'https://medizin-aktuell.eu/so-arbeiten-wir/'
CONTACT = '/en/contact/'
IMPRESSUM = '/impressum/'

T = {}

T['tr'] = dict(
    title='Nasıl çalışıyoruz', slug='nasil-calisiyoruz',
    seo_title='Nasıl çalışıyoruz: kaynaklar ve yapay zekâ',
    seo_desc='Medizin Aktuell nasıl çalışır: kılavuzlar ve çalışmalar temel, kaynaklarla karşılaştırılan yapay zekâ desteği, kanıt değerlendirmesi, bağımsızlık.',
    kw='nasıl çalışıyoruz',
    intro='Medizin Aktuell tıbbı anlaşılır bir dille anlatır: Almanca ve İngilizce, adım adım başka dillerde de. Modern çalışıyoruz: Yapay zekâ araştırma, özetleme ve çeviri konusunda bize yardımcı oluyor. Ancak her yazının temeli doğrulanabilir kaynaklardır ve bunları her zaman belirtiriz.',
    h2_steps='Beş adımda çalışma şeklimiz',
    steps=[
        ('Konu ve soru:', 'İnsanların gerçekten aradığı konuları seçiyor ve net bir okuyucu sorusu belirliyoruz, örneğin “Ateş ne zaman tehlikelidir?”.'),
        ('Önce kaynaklar:', 'Klinik kılavuzlara (örneğin AWMF), uzmanlık derneklerine, RKI, BfArM, EMA veya NHS gibi resmî kurumlara ve hakemli dergilerde yayımlanmış çalışmalara dayanıyoruz. Üretici basın bültenleri hiçbir zaman tek başına dayanak değildir.'),
        ('Yapay zekâ destekli hazırlık:', 'Yapay zekâ araçları çalışmaları ve kılavuzları taramamıza, anlaşılır biçimde özetlememize ve çevirmemize yardımcı olur. Rakamlar, öneriler ve alıntılar orijinal kaynakla karşılaştırılarak kontrol edilir.'),
        ('Manşet değil, bağlam:', 'Çalışmalarda ne kadar güvenilir olduklarını (“Kanıt ne kadar güçlü?” değerlendirmemiz), kaç kişinin incelendiğini ve nelerin açık kaldığını açıklıyoruz. Şifa vaadinde bulunmayız.'),
        ('Kontrol ve güncelleme:', 'Yazılar örnekleme yoluyla hatalar, güncelliğini yitirmiş bilgiler ve belirsiz ifadeler açısından kontrol edilir ve yeni bulgular ortaya çıktığında gözden geçirilir. Son güncellemenin tarihi her yazıda belirtilir.'),
    ],
    h2_find='Her yazıda bulacaklarınız',
    find=[
        'orijinallerine bağlantı veren bir kaynak listesi,',
        'çalışmalarda kanıtın ne kadar güçlü olduğuna dair bir değerlendirme,',
        'ne zaman tıbbi yardım almanız gerektiğine dair bir uyarı ve Almanya’daki acil numaralar 112 ve 116 117,',
        'videolarda sesin yetkilendirilmiş bir yapay zekâ kopyası olduğuna dair bir not.',
    ],
    h2_indep='Bağımsızlık',
    p_indep='Yazılarımız için ödeme alınmaz. Reklamlar her zaman reklam olarak işaretlenir ve editoryal içerikten ayrı tutulur. Ürünleri yalnızca anlamaya yardımcı olduğunda, nesnel biçimde ve tavsiye etmeden anarız.',
    h2_limits='Sınırlar',
    p_limits='Medizin Aktuell genel bilgi sunar. Tıbbi muayene, tanı veya danışmanlığın yerini tutmaz. Şikâyetleriniz varsa lütfen hekiminize başvurun; acil durumda 112’yi arayın (Almanya’da ve AB’de; Türkiye’de de 112).',
    h2_error='Bir hata mı buldunuz?',
    p_error='Hataları hızlı ve şeffaf biçimde düzeltiriz. Lütfen [CONTACT] (İngilizce) üzerinden bize yazın; yazıyı ve ilgili bölümü belirtin. Medizin Aktuell’in arkasında kimin olduğu [IMPRESSUM] yer alır. Bu sayfa [EN] ve [DE] olarak da mevcuttur.',
    contact='iletişim formu', impressum='künyede (Impressum, Almanca)', en='İngilizce', de='Almanca',
)

T['es'] = dict(
    title='Cómo trabajamos', slug='como-trabajamos',
    seo_title='Cómo trabajamos: fuentes, IA y rigor',
    seo_desc='Cómo trabaja Medizin Aktuell: guías y estudios como base, apoyo de IA cotejado con las fuentes, valoración de la evidencia e independencia.',
    kw='cómo trabajamos',
    intro='Medizin Aktuell explica la medicina en un lenguaje claro: en alemán e inglés y, paso a paso, también en otros idiomas. Trabajamos de forma moderna: la inteligencia artificial nos ayuda a investigar, resumir y traducir. Pero cada artículo se basa en fuentes verificables, y siempre las citamos.',
    h2_steps='Cómo trabajamos, en cinco pasos',
    steps=[
        ('Tema y pregunta:', 'Elegimos temas que la gente realmente busca y formulamos una pregunta clara del lector, por ejemplo «¿Cuándo es peligrosa la fiebre?».'),
        ('Primero las fuentes:', 'Nos basamos en guías clínicas (por ejemplo, de la AWMF), sociedades científicas, organismos públicos como el RKI, el BfArM, la EMA o el NHS, y estudios publicados en revistas con revisión por pares. Las notas de prensa de los fabricantes nunca son la única base.'),
        ('Elaboración asistida por IA:', 'Las herramientas de IA nos ayudan a revisar estudios y guías, a resumirlos con claridad y a traducirlos. Las cifras, recomendaciones y citas se cotejan con la fuente original.'),
        ('Contexto en lugar de titulares:', 'En los estudios explicamos cuán sólidos son (nuestra valoración «¿Qué solidez tiene la evidencia?»), cuántas personas se estudiaron y qué queda abierto. No hacemos promesas de curación.'),
        ('Comprobar y actualizar:', 'Los artículos se revisan por muestreo en busca de errores, datos desactualizados y formulaciones poco claras, y se actualizan cuando aparecen nuevas evidencias. La fecha de la última actualización figura en cada artículo.'),
    ],
    h2_find='Lo que encontrará en cada artículo',
    find=[
        'una lista de fuentes con enlaces a los originales,',
        'en los estudios, una valoración de la solidez de la evidencia,',
        'una indicación de cuándo buscar ayuda médica y los números de emergencia alemanes 112 y 116 117,',
        'en los vídeos, una nota de que la voz es una recreación autorizada mediante IA.',
    ],
    h2_indep='Independencia',
    p_indep='Nuestros artículos no son pagados. La publicidad se señala siempre como tal y se mantiene separada del contenido editorial. Mencionamos productos solo de forma objetiva y sin recomendarlos, cuando ayuda a la comprensión.',
    h2_limits='Límites',
    p_limits='Medizin Aktuell ofrece información general. No sustituye una exploración, un diagnóstico ni un consejo médico. Si tiene síntomas, consulte a su médico; en caso de emergencia llame al 112 (en Alemania y en la UE).',
    h2_error='¿Ha encontrado un error?',
    p_error='Corregimos los errores con rapidez y transparencia. Escríbanos a través del [CONTACT] (en inglés) e indique el artículo y el pasaje. Quién está detrás de Medizin Aktuell se indica en el [IMPRESSUM]. Esta página también está disponible en [EN] y en [DE].',
    contact='formulario de contacto', impressum='aviso legal (Impressum, en alemán)', en='inglés', de='alemán',
)

T['fr'] = dict(
    title='Notre méthode de travail', slug='notre-methode',
    seo_title='Notre méthode : sources, IA, indépendance',
    seo_desc='Comment travaille Medizin Aktuell : recommandations et études comme base, IA vérifiée par rapport aux sources, évaluation des preuves, indépendance.',
    kw='notre méthode de travail',
    intro='Medizin Aktuell explique la médecine dans un langage clair : en allemand et en anglais et, pas à pas, dans d’autres langues aussi. Nous travaillons de façon moderne : l’intelligence artificielle nous aide à rechercher, résumer et traduire. Mais chaque article repose sur des sources vérifiables, et nous les citons toujours.',
    h2_steps='Notre méthode en cinq étapes',
    steps=[
        ('Sujet et question :', 'Nous choisissons des sujets que les gens recherchent réellement et formulons une question claire du lecteur, par exemple « À partir de quand la fièvre est-elle dangereuse ? ».'),
        ('Les sources d’abord :', 'Nous nous appuyons sur des recommandations cliniques (par exemple de l’AWMF), des sociétés savantes, des autorités publiques comme le RKI, le BfArM, l’EMA ou le NHS, ainsi que sur des études publiées dans des revues à comité de lecture. Les communiqués de presse des fabricants ne sont jamais la seule base.'),
        ('Préparation assistée par l’IA :', 'Les outils d’IA nous aident à passer en revue les études et les recommandations, à les résumer clairement et à les traduire. Les chiffres, recommandations et citations sont vérifiés par rapport à la source originale.'),
        ('Du contexte plutôt que des gros titres :', 'Pour les études, nous expliquons leur solidité (notre évaluation « Quelle est la force des preuves ? »), combien de personnes ont été étudiées et ce qui reste ouvert. Nous ne faisons aucune promesse de guérison.'),
        ('Vérifier et mettre à jour :', 'Les articles sont contrôlés par sondage pour repérer erreurs, informations obsolètes et formulations peu claires, et révisés lorsque de nouvelles données apparaissent. La date de la dernière mise à jour figure sur chaque article.'),
    ],
    h2_find='Ce que vous trouverez dans chaque article',
    find=[
        'une liste de sources avec des liens vers les originaux,',
        'pour les études, une évaluation de la force des preuves,',
        'une indication sur le moment où consulter un médecin, ainsi que les numéros d’urgence allemands 112 et 116 117,',
        'pour les vidéos, une mention précisant que la voix est une reproduction par IA autorisée.',
    ],
    h2_indep='Indépendance',
    p_indep='Nos articles ne sont pas rémunérés. La publicité est toujours signalée comme telle et séparée du contenu rédactionnel. Nous ne mentionnons des produits que de manière factuelle et sans recommandation, lorsque cela aide à la compréhension.',
    h2_limits='Limites',
    p_limits='Medizin Aktuell fournit des informations générales. Elles ne remplacent ni un examen médical, ni un diagnostic, ni un avis médical. En cas de symptômes, consultez votre médecin ; en cas d’urgence, appelez le 112 (en Allemagne et dans l’UE).',
    h2_error='Vous avez trouvé une erreur ?',
    p_error='Nous corrigeons les erreurs rapidement et en toute transparence. Écrivez-nous via le [CONTACT] (en anglais) en indiquant l’article et le passage concerné. Qui se trouve derrière Medizin Aktuell est indiqué dans les [IMPRESSUM]. Cette page existe aussi en [EN] et en [DE].',
    contact='formulaire de contact', impressum='mentions légales (Impressum, en allemand)', en='anglais', de='allemand',
)

T['it'] = dict(
    title='Come lavoriamo', slug='come-lavoriamo',
    seo_title='Come lavoriamo: fonti, IA, indipendenza',
    seo_desc='Come lavora Medizin Aktuell: linee guida e studi come base, supporto dell’IA verificato con le fonti, valutazione delle prove e indipendenza.',
    kw='come lavoriamo',
    intro='Medizin Aktuell spiega la medicina con un linguaggio chiaro: in tedesco e inglese e, passo dopo passo, anche in altre lingue. Lavoriamo in modo moderno: l’intelligenza artificiale ci aiuta a fare ricerche, riassumere e tradurre. Ma ogni articolo si basa su fonti verificabili, che citiamo sempre.',
    h2_steps='Come lavoriamo, in cinque passi',
    steps=[
        ('Tema e domanda:', 'Scegliamo temi che le persone cercano davvero e formuliamo una domanda chiara del lettore, per esempio «Quando la febbre è pericolosa?».'),
        ('Prima le fonti:', 'Ci basiamo su linee guida cliniche (per esempio dell’AWMF), società scientifiche, enti pubblici come RKI, BfArM, EMA o NHS e studi pubblicati su riviste con revisione paritaria. I comunicati stampa dei produttori non sono mai l’unica base.'),
        ('Preparazione assistita dall’IA:', 'Gli strumenti di IA ci aiutano a esaminare studi e linee guida, a riassumerli in modo chiaro e a tradurli. Cifre, raccomandazioni e citazioni vengono verificate con la fonte originale.'),
        ('Contesto, non titoloni:', 'Per gli studi spieghiamo quanto sono solidi (la nostra valutazione «Quanto sono forti le prove?»), quante persone sono state studiate e che cosa resta aperto. Non facciamo promesse di guarigione.'),
        ('Controllo e aggiornamento:', 'Gli articoli vengono controllati a campione per errori, informazioni superate e formulazioni poco chiare, e rivisti quando emergono nuove evidenze. La data dell’ultimo aggiornamento è indicata in ogni articolo.'),
    ],
    h2_find='Che cosa trovate in ogni articolo',
    find=[
        'un elenco delle fonti con i link agli originali,',
        'per gli studi, una valutazione della forza delle prove,',
        'un’indicazione su quando rivolgersi al medico e i numeri di emergenza tedeschi 112 e 116 117,',
        'per i video, una nota che la voce è una riproduzione autorizzata generata con l’IA.',
    ],
    h2_indep='Indipendenza',
    p_indep='I nostri articoli non sono a pagamento. La pubblicità è sempre contrassegnata come tale e tenuta separata dai contenuti redazionali. Citiamo i prodotti solo in modo oggettivo e senza raccomandarli, quando aiuta la comprensione.',
    h2_limits='Limiti',
    p_limits='Medizin Aktuell offre informazioni generali. Non sostituisce una visita, una diagnosi o un consiglio medico. In caso di disturbi rivolgetevi al vostro medico; in caso di emergenza chiamate il 112 (in Germania e nell’UE).',
    h2_error='Avete trovato un errore?',
    p_error='Correggiamo gli errori in modo rapido e trasparente. Scriveteci tramite il [CONTACT] (in inglese), indicando l’articolo e il passaggio. Chi sta dietro Medizin Aktuell è indicato nelle [IMPRESSUM]. Questa pagina è disponibile anche in [EN] e in [DE].',
    contact='modulo di contatto', impressum='note legali (Impressum, in tedesco)', en='inglese', de='tedesco',
)

T['fi'] = dict(
    title='Näin työskentelemme', slug='nain-tyoskentelemme',
    seo_title='Näin työskentelemme: lähteet, tekoäly',
    seo_desc='Näin Medizin Aktuell työskentelee: hoitosuositukset ja tutkimukset perustana, lähteistä tarkistettu tekoälyapu, näytön arviointi, riippumattomuus.',
    kw='näin työskentelemme',
    intro='Medizin Aktuell selittää lääketiedettä selkeällä kielellä: saksaksi ja englanniksi sekä vähitellen myös muilla kielillä. Työskentelemme nykyaikaisesti: tekoäly auttaa meitä tiedonhaussa, tiivistämisessä ja kääntämisessä. Jokainen artikkeli perustuu kuitenkin tarkistettaviin lähteisiin, ja ne mainitsemme aina.',
    h2_steps='Näin työskentelemme – viisi vaihetta',
    steps=[
        ('Aihe ja kysymys:', 'Valitsemme aiheita, joita ihmiset todella hakevat, ja muotoilemme selkeän lukijan kysymyksen, esimerkiksi ”Milloin kuume on vaarallinen?”.'),
        ('Lähteet ensin:', 'Tukeudumme hoitosuosituksiin (esimerkiksi AWMF), lääketieteellisiin yhdistyksiin, viranomaisiin kuten RKI, BfArM, EMA tai NHS sekä vertaisarvioiduissa lehdissä julkaistuihin tutkimuksiin. Valmistajien lehdistötiedotteet eivät koskaan ole ainoa perusta.'),
        ('Tekoälyavusteinen valmistelu:', 'Tekoälytyökalut auttavat meitä käymään läpi tutkimuksia ja suosituksia, tiivistämään ne selkeästi ja kääntämään ne. Luvut, suositukset ja lainaukset tarkistetaan alkuperäisestä lähteestä.'),
        ('Taustaa otsikoiden sijaan:', 'Tutkimuksista kerromme, kuinka luotettavia ne ovat (arviomme ”Kuinka vahva näyttö on?”), kuinka monta ihmistä tutkittiin ja mikä jää avoimeksi. Emme lupaa parantumista.'),
        ('Tarkistus ja päivitys:', 'Artikkeleita tarkistetaan pistokokein virheiden, vanhentuneiden tietojen ja epäselvien muotoilujen varalta, ja niitä päivitetään, kun uutta näyttöä ilmestyy. Viimeisimmän päivityksen päivämäärä näkyy jokaisessa artikkelissa.'),
    ],
    h2_find='Mitä löydät jokaisesta artikkelista',
    find=[
        'lähdeluettelon, jossa on linkit alkuperäisiin lähteisiin,',
        'tutkimuksista arvion siitä, kuinka vahva näyttö on,',
        'ohjeen siitä, milloin hakeutua lääkäriin, sekä Saksan hätänumerot 112 ja 116 117,',
        'videoissa maininnan, että ääni on valtuutettu tekoälyjäljitelmä.',
    ],
    h2_indep='Riippumattomuus',
    p_indep='Artikkelimme eivät ole maksettuja. Mainonta merkitään aina mainokseksi ja pidetään erillään toimituksellisesta sisällöstä. Mainitsemme tuotteita vain asiallisesti ja suosittelematta, kun se auttaa ymmärtämään asiaa.',
    h2_limits='Rajoitukset',
    p_limits='Medizin Aktuell tarjoaa yleistä tietoa. Se ei korvaa lääkärin tutkimusta, diagnoosia tai neuvontaa. Jos sinulla on oireita, ota yhteyttä lääkäriisi; hätätilanteessa soita numeroon 112 (Saksassa ja EU:ssa).',
    h2_error='Löysitkö virheen?',
    p_error='Korjaamme virheet nopeasti ja avoimesti. Kirjoita meille [CONTACT] (englanniksi) ja mainitse artikkeli ja kohta. Kuka Medizin Aktuellin takana on, kerrotaan [IMPRESSUM]. Tämä sivu on saatavilla myös [EN] ja [DE].',
    contact='yhteydenottolomakkeella', impressum='julkaisijatiedoissa (Impressum, saksaksi)', en='englanniksi', de='saksaksi',
)

T['da'] = dict(
    title='Sådan arbejder vi', slug='saadan-arbejder-vi',
    seo_title='Sådan arbejder vi: kilder og AI',
    seo_desc='Sådan arbejder Medizin Aktuell: retningslinjer og studier som grundlag, AI-støtte kontrolleret mod kilderne, vurdering af evidens, uafhængighed.',
    kw='sådan arbejder vi',
    intro='Medizin Aktuell forklarer medicin i et klart sprog: på tysk og engelsk og efterhånden også på andre sprog. Vi arbejder moderne: Kunstig intelligens hjælper os med at researche, sammenfatte og oversætte. Men hver artikel bygger på efterprøvelige kilder, og dem nævner vi altid.',
    h2_steps='Sådan arbejder vi – i fem trin',
    steps=[
        ('Emne og spørgsmål:', 'Vi vælger emner, som folk faktisk søger efter, og formulerer et klart læserspørgsmål, for eksempel »Hvornår er feber farlig?«.'),
        ('Kilder først:', 'Vi bygger på kliniske retningslinjer (for eksempel fra AWMF), faglige selskaber, myndigheder som RKI, BfArM, EMA eller NHS samt studier offentliggjort i fagfællebedømte tidsskrifter. Pressemeddelelser fra producenter er aldrig det eneste grundlag.'),
        ('AI-støttet bearbejdning:', 'AI-værktøjer hjælper os med at gennemgå studier og retningslinjer, sammenfatte dem forståeligt og oversætte dem. Tal, anbefalinger og citater kontrolleres mod den oprindelige kilde.'),
        ('Kontekst frem for overskrifter:', 'Ved studier forklarer vi, hvor robuste de er (vores vurdering »Hvor stærk er evidensen?«), hvor mange mennesker der blev undersøgt, og hvad der stadig er uafklaret. Vi lover ingen helbredelse.'),
        ('Kontrol og opdatering:', 'Artikler stikprøvekontrolleres for fejl, forældede oplysninger og uklare formuleringer og revideres, når der kommer ny evidens. Datoen for seneste opdatering står på hver artikel.'),
    ],
    h2_find='Det finder du i hver artikel',
    find=[
        'en kildeliste med links til originalerne,',
        'ved studier en vurdering af, hvor stærk evidensen er,',
        'en vejledning i, hvornår du bør søge læge, samt de tyske nødnumre 112 og 116 117,',
        'ved videoer en bemærkning om, at stemmen er en autoriseret AI-gengivelse.',
    ],
    h2_indep='Uafhængighed',
    p_indep='Vores artikler er ikke betalte. Reklame mærkes altid som sådan og holdes adskilt fra det redaktionelle indhold. Vi nævner kun produkter sagligt og uden anbefaling, hvor det hjælper på forståelsen.',
    h2_limits='Begrænsninger',
    p_limits='Medizin Aktuell giver generel information. Den erstatter ikke lægeundersøgelse, diagnose eller rådgivning. Har du symptomer, så kontakt din læge; i nødstilfælde ring 112 (i Tyskland og EU).',
    h2_error='Fundet en fejl?',
    p_error='Vi retter fejl hurtigt og gennemsigtigt. Skriv til os via [CONTACT] (på engelsk), og angiv artiklen og det pågældende sted. Hvem der står bag Medizin Aktuell, fremgår af [IMPRESSUM]. Denne side findes også på [EN] og [DE].',
    contact='kontaktformularen', impressum='kolofonen (Impressum, på tysk)', en='engelsk', de='tysk',
)

T['nb'] = dict(
    title='Slik arbeider vi', slug='slik-arbeider-vi',
    seo_title='Slik arbeider vi: kilder og KI',
    seo_desc='Slik arbeider Medizin Aktuell: retningslinjer og studier som grunnlag, KI-støtte kontrollert mot kildene, vurdering av evidens og uavhengighet.',
    kw='slik arbeider vi',
    intro='Medizin Aktuell forklarer medisin i et klart språk: på tysk og engelsk og etter hvert også på andre språk. Vi arbeider moderne: Kunstig intelligens hjelper oss med å undersøke, sammenfatte og oversette. Men hver artikkel bygger på etterprøvbare kilder, og dem oppgir vi alltid.',
    h2_steps='Slik arbeider vi – i fem trinn',
    steps=[
        ('Tema og spørsmål:', 'Vi velger temaer folk faktisk søker etter, og formulerer et klart leserspørsmål, for eksempel «Når er feber farlig?».'),
        ('Kilder først:', 'Vi støtter oss på kliniske retningslinjer (for eksempel fra AWMF), fagmedisinske foreninger, myndigheter som RKI, BfArM, EMA eller NHS samt studier publisert i fagfellevurderte tidsskrifter. Pressemeldinger fra produsenter er aldri det eneste grunnlaget.'),
        ('KI-støttet bearbeiding:', 'KI-verktøy hjelper oss med å gå gjennom studier og retningslinjer, sammenfatte dem forståelig og oversette dem. Tall, anbefalinger og sitater kontrolleres mot originalkilden.'),
        ('Sammenheng, ikke overskrifter:', 'For studier forklarer vi hvor robuste de er (vår vurdering «Hvor sterk er evidensen?»), hvor mange mennesker som ble undersøkt, og hva som fortsatt er uavklart. Vi lover ingen helbredelse.'),
        ('Kontroll og oppdatering:', 'Artikler stikkprøvekontrolleres for feil, utdaterte opplysninger og uklare formuleringer, og revideres når ny evidens kommer. Datoen for siste oppdatering står på hver artikkel.'),
    ],
    h2_find='Dette finner du i hver artikkel',
    find=[
        'en kildeliste med lenker til originalene,',
        'for studier en vurdering av hvor sterk evidensen er,',
        'en veiledning om når du bør søke lege, samt de tyske nødnumrene 112 og 116 117,',
        'for videoer en merknad om at stemmen er en autorisert KI-gjengivelse.',
    ],
    h2_indep='Uavhengighet',
    p_indep='Artiklene våre er ikke betalt. Reklame merkes alltid som reklame og holdes atskilt fra redaksjonelt innhold. Vi nevner produkter bare saklig og uten anbefaling, der det hjelper forståelsen.',
    h2_limits='Begrensninger',
    p_limits='Medizin Aktuell gir generell informasjon. Den erstatter ikke legeundersøkelse, diagnose eller rådgivning. Har du symptomer, kontakt legen din; i nødstilfelle ring 112 (i Tyskland og EU; i Norge 113).',
    h2_error='Funnet en feil?',
    p_error='Vi retter feil raskt og åpent. Skriv til oss via [CONTACT] (på engelsk), og oppgi artikkelen og stedet. Hvem som står bak Medizin Aktuell, finner du i [IMPRESSUM]. Denne siden finnes også på [EN] og [DE].',
    contact='kontaktskjemaet', impressum='kolofonen (Impressum, på tysk)', en='engelsk', de='tysk',
)

T['sv'] = dict(
    title='Så arbetar vi', slug='sa-arbetar-vi',
    seo_title='Så arbetar vi: källor, AI, oberoende',
    seo_desc='Så arbetar Medizin Aktuell: riktlinjer och studier som grund, AI-stöd kontrollerat mot källorna, bedömning av evidens, oberoende och rättelse av fel.',
    kw='så arbetar vi',
    intro='Medizin Aktuell förklarar medicin på ett begripligt språk: på tyska och engelska och efter hand även på andra språk. Vi arbetar modernt: Artificiell intelligens hjälper oss att researcha, sammanfatta och översätta. Men varje artikel bygger på kontrollerbara källor, och dem anger vi alltid.',
    h2_steps='Så arbetar vi – i fem steg',
    steps=[
        ('Ämne och fråga:', 'Vi väljer ämnen som människor faktiskt söker efter och formulerar en tydlig läsarfråga, till exempel ”När är feber farlig?”.'),
        ('Källorna först:', 'Vi stödjer oss på kliniska riktlinjer (till exempel från AWMF), specialistföreningar, myndigheter som RKI, BfArM, EMA eller NHS samt studier publicerade i vetenskapligt granskade tidskrifter. Pressmeddelanden från tillverkare är aldrig den enda grunden.'),
        ('AI-stödd bearbetning:', 'AI-verktyg hjälper oss att gå igenom studier och riktlinjer, sammanfatta dem begripligt och översätta dem. Siffror, rekommendationer och citat kontrolleras mot originalkällan.'),
        ('Sammanhang i stället för rubriker:', 'För studier förklarar vi hur robusta de är (vår bedömning ”Hur stark är evidensen?”), hur många personer som undersöktes och vad som fortfarande är oklart. Vi ger inga löften om bot.'),
        ('Kontroll och uppdatering:', 'Artiklar stickprovskontrolleras för fel, föråldrade uppgifter och otydliga formuleringar och revideras när ny evidens tillkommer. Datumet för senaste uppdatering står på varje artikel.'),
    ],
    h2_find='Det här hittar du i varje artikel',
    find=[
        'en källförteckning med länkar till originalen,',
        'för studier en bedömning av hur stark evidensen är,',
        'en vägledning om när du bör söka vård samt de tyska larmnumren 112 och 116 117,',
        'för videor en upplysning om att rösten är en auktoriserad AI-återgivning.',
    ],
    h2_indep='Oberoende',
    p_indep='Våra artiklar är inte betalda. Reklam märks alltid som reklam och hålls åtskild från det redaktionella innehållet. Vi nämner produkter bara sakligt och utan rekommendation, när det hjälper förståelsen.',
    h2_limits='Begränsningar',
    p_limits='Medizin Aktuell ger allmän information. Den ersätter inte läkarundersökning, diagnos eller rådgivning. Har du besvär, kontakta din läkare; i nödfall ring 112 (i Tyskland och EU).',
    h2_error='Hittat ett fel?',
    p_error='Vi rättar fel snabbt och öppet. Skriv till oss via [CONTACT] (på engelska) och ange artikeln och stället. Vem som står bakom Medizin Aktuell framgår av [IMPRESSUM]. Den här sidan finns också på [EN] och [DE].',
    contact='kontaktformuläret', impressum='kolofonen (Impressum, på tyska)', en='engelska', de='tyska',
)


def build(t):
    out = [f'<p><strong>{t["intro"]}</strong></p>', '', f'<h2>{t["h2_steps"]}</h2>', '<ol>']
    for lead, body in t['steps']:
        out.append(f'<li><strong>{lead}</strong> {body}</li>')
    out += ['</ol>', '', f'<h2>{t["h2_find"]}</h2>', '<ul>']
    for x in t['find']:
        out.append(f'<li>{x}</li>')
    out += ['</ul>', '', f'<h2>{t["h2_indep"]}</h2>', f'<p>{t["p_indep"]}</p>', '',
            f'<h2>{t["h2_limits"]}</h2>', f'<p>{t["p_limits"]}</p>', '', f'<h2>{t["h2_error"]}</h2>']
    p = (t['p_error'].replace('[CONTACT]', f'<a href="{CONTACT}">{t["contact"]}</a>')
         .replace('[IMPRESSUM]', f'<a href="{IMPRESSUM}">{t["impressum"]}</a>')
         .replace('[EN]', f'<a href="{EN_URL}">{t["en"]}</a>')
         .replace('[DE]', f'<a href="{DE_URL}">{t["de"]}</a>'))
    out.append(f'<p>{p}</p>')
    return '\n'.join(out)


class Walk(HTMLParser):
    VOID = {'br', 'img', 'hr'}
    def __init__(self):
        super().__init__(); self.tags = []; self.stack = []; self.hrefs = []
    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        if tag not in self.VOID: self.stack.append(tag)
        if tag == 'a': self.hrefs.append(dict(attrs).get('href'))
    def handle_endtag(self, tag):
        assert self.stack and self.stack[-1] == tag, f'unbalanced {tag} (stack {self.stack})'
        self.stack.pop()


def walk(h):
    w = Walk(); w.feed(h); assert not w.stack, w.stack; return w


def nums(s):
    return re.findall(r'\d+(?:[ \u00a0]\d+)*', re.sub(r'<[^>]+>', ' ', s))


en = walk(EN)
en_nums = nums(EN)
meta = {}
for lang, t in T.items():
    h = build(t)
    errs = []
    if '\\' in h: errs.append('Backslash')
    if '<script' in h.lower() or 'javascript:' in h.lower(): errs.append('script')
    w = walk(h)
    # same tag sequence as EN, plus two extra links (EN/DE version) at the end
    if w.tags[:len(en.tags)] != en.tags or w.tags[len(en.tags):] != ['a', 'a']:
        errs.append(f'tags differ: {w.tags}')
    if w.hrefs != en.hrefs + [EN_URL, DE_URL]: errs.append(f'hrefs {w.hrefs}')
    n = nums(h)
    exp = en_nums + (['113'] if lang == 'nb' else []) + (['112'] if lang == 'tr' else [])
    if sorted(n) != sorted(exp): errs.append(f'nums {n} vs {exp}')
    if '[' in h or ']' in h: errs.append('placeholder left')
    st = t['seo_title'] + ' | Medizin Aktuell'
    if len(st) > 60: errs.append(f'seo title {len(st)}')
    if len(t['seo_desc']) > 155: errs.append(f'seo desc {len(t["seo_desc"])}')
    if not re.fullmatch(r'[a-z0-9-]+', t['slug']): errs.append('slug')
    if errs:
        print(lang, 'FEHLER', errs); sys.exit(1)
    (HERE / f'{lang}.html').write_text(h)
    meta[lang] = dict(title=t['title'], slug=t['slug'], seo_title=st, seo_desc=t['seo_desc'], kw=t['kw'], chars=len(h))
    print(lang, 'ok', len(h), 'Zeichen; SEO-Titel', len(st), '; Beschr.', len(t['seo_desc']))
(HERE / 'meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1))
