"""All text. Every entry is (Nederlands, English, Português, العربية). Edit here, then run: python3 src/build.py"""
LANGS = ["nl", "en", "pt", "ar"]
LANG_NAMES = {"nl": "Nederlands", "en": "English", "pt": "Português", "ar": "العربية"}
KVK, BTW = "97096229", ""  # KvK number from the Kiwa register, let him confirm. BTW: fill in, it then appears in the footer
PHONE, PHONE_TXT, MAIL = "31631346430", "+31 6 31346430", "info@hetwerktma.nl"

T = {
 # navigation and general
 "skip": ("Naar de inhoud", "Skip to content", "Ir para o conteúdo", "انتقل إلى المحتوى"),
 "home": ("Home", "Home", "Início", "الرئيسية"),
 "jobs": ("Vacatures", "Jobs", "Vagas", "الوظائف"),
 "sectors": ("Sectoren", "Sectors", "Setores", "القطاعات"),
 "employers": ("Werkgevers", "Employers", "Empresas", "لأصحاب العمل"),
 "seekers": ("Werkzoekenden", "Job seekers", "Candidatos", "للباحثين عن عمل"),
 "about": ("Over ons", "About us", "Sobre nós", "من نحن"),
 "contact": ("Contact", "Contact", "Contacto", "اتصل بنا"),
 "menu": ("Menu", "Menu", "Menu", "القائمة"),
 "close": ("Sluiten", "Close", "Fechar", "إغلاق"),
 "language": ("Taal", "Language", "Idioma", "اللغة"),
 "request": ("Personeel aanvragen", "Request staff", "Pedir pessoal", "اطلب موظفين"),
 "viewjobs": ("Bekijk vacatures", "View jobs", "Ver vagas", "عرض الوظائف"),
 "alljobs": ("Alle vacatures", "All jobs", "Todas as vagas", "كل الوظائف"),
 "apply": ("Solliciteer", "Apply", "Candidatar-me", "قدّم الآن"),
 "contactus": ("Neem contact op", "Get in touch", "Fale connosco", "تواصل معنا"),
 "nvac": ("{} vacatures", "{} jobs", "{} vagas", "{} وظائف"),
 "meta": ("SNA-gecertificeerd uitzendbureau voor transport, schoonmaak, beveiliging en bouw. Vanuit Lijnden, bij Schiphol.", "SNA-certified employment agency for transport, cleaning, security and construction. Based in Lijnden, near Schiphol.", "Agência de trabalho temporário com certificação SNA para transportes, limpeza, segurança e construção. Em Lijnden, perto de Schiphol.", "وكالة توظيف معتمدة من SNA للنقل والنظافة والأمن والبناء. مقرنا في لايندن بالقرب من مطار سخيبول."),
 # home scene
 "h1a": ("Het werkt.", "It works.", "Funciona.", "العمل مستمر."),
 "h1b": ("Dag en nacht.", "Day and night.", "Dia e noite.", "ليلًا ونهارًا."),
 "herop": ("Chauffeurs, bouwvakkers, schoonmakers en beveiligers. Wij brengen mensen en bedrijven bij elkaar, in heel Nederland.", "Drivers, builders, cleaners and security guards. We bring people and companies together, all over the Netherlands.", "Motoristas, operários, profissionais de limpeza e seguranças. Juntamos pessoas e empresas em todos os Países Baixos.", "سائقون وعمال بناء وعمال نظافة وحراس أمن. نجمع بين الناس والشركات في جميع أنحاء هولندا."),
 "wantwork": ("Ik zoek werk", "I'm looking for work", "Procuro trabalho", "أبحث عن عمل"),
 "wantstaff": ("Ik zoek personeel", "I'm looking for staff", "Procuro pessoal", "أبحث عن موظفين"),
 "ride": ("Scroll en rij mee", "Scroll and ride along", "Deslize e venha connosco", "مرّر للأسفل ورافقنا"),
 # swipe
 "swh": ("Swipe naar je volgende baan", "Swipe to your next job", "Deslize até ao seu próximo emprego", "اسحب نحو وظيفتك القادمة"),
 "swp": ("Naar rechts is ja, naar links is nee. Bij een match laat je je naam en nummer achter en bellen wij jou. Een cv is niet nodig om te beginnen.", "Right means yes, left means no. When it's a match, leave your name and number and we'll call you. You don't need a CV to start.", "Direita é sim, esquerda é não. Se der match, deixe o nome e o número e nós ligamos. Não precisa de CV para começar.", "اليمين يعني نعم واليسار يعني لا. عند التطابق اترك اسمك ورقمك وسنتصل بك. لا تحتاج إلى سيرة ذاتية للبدء."),
 "yes": ("Ja", "Yes", "Sim", "نعم"), "no": ("Nee", "No", "Não", "لا"),
 "undo": ("Vorige", "Go back", "Voltar", "السابق"),
 "all": ("Alles", "All", "Tudo", "الكل"),
 "deckend": ("Dat waren ze allemaal", "That's all of them", "São todas", "هذه كل الوظائف"),
 "again": ("Begin opnieuw", "Start again", "Recomeçar", "ابدأ من جديد"),
 "match": ("Het is een match!", "It's a match!", "Deu match!", "لقد حصل التطابق!"),
 "matchp": ("Laat je naam en nummer achter. Wij bellen je over deze baan:", "Leave your name and number. We'll call you about this job:", "Deixe o nome e o número. Ligamos-lhe sobre esta vaga:", "اترك اسمك ورقمك وسنتصل بك بخصوص هذه الوظيفة:"),
 "keep": ("Verder swipen", "Keep swiping", "Continuar a deslizar", "تابع السحب"),
 # forms
 "name": ("Naam", "Name", "Nome", "الاسم"), "phone": ("Telefoonnummer", "Phone number", "Telefone", "رقم الهاتف"),
 "email": ("E-mailadres", "Email address", "E-mail", "البريد الإلكتروني"), "optional": ("optioneel", "optional", "opcional", "اختياري"),
 "job": ("Gewenste functie", "Job you want", "Função pretendida", "الوظيفة المطلوبة"), "message": ("Bericht", "Message", "Mensagem", "الرسالة"),
 "company": ("Bedrijfsnaam", "Company name", "Nome da empresa", "اسم الشركة"), "person": ("Contactpersoon", "Contact person", "Pessoa de contacto", "الشخص المسؤول"),
 "sector": ("Sector", "Sector", "Setor", "القطاع"), "howmany": ("Aantal mensen", "Number of people", "Número de pessoas", "عدد الأشخاص"),
 "start": ("Startdatum", "Start date", "Data de início", "تاريخ البدء"), "where": ("Werklocatie", "Work location", "Local de trabalho", "موقع العمل"),
 "viawa": ("Verstuur via WhatsApp", "Send via WhatsApp", "Enviar por WhatsApp", "أرسل عبر واتساب"),
 "viamail": ("Verstuur via e-mail", "Send by email", "Enviar por e-mail", "أرسل بالبريد"),
 "consent": ("Het Werkt MA mag mijn gegevens gebruiken om contact met mij op te nemen.", "Het Werkt MA may use my details to contact me.", "A Het Werkt MA pode usar os meus dados para me contactar.", "أوافق على أن تستخدم Het Werkt MA بياناتي للتواصل معي."),
 "readpriv": ("Lees ons privacybeleid", "Read our privacy policy", "Leia a política de privacidade", "اقرأ سياسة الخصوصية"),
 "opens": ("Je bericht staat klaar. Druk op verzenden in de app die opent.", "Your message is ready. Press send in the app that opens.", "A mensagem está pronta. Carregue em enviar na aplicação que abrir.", "رسالتك جاهزة. اضغط إرسال في التطبيق الذي سيفتح."),
 "cvnote": ("Heb je een cv, of ben je zzp'er met een KvK-uittreksel? Stuur het als bijlage mee in hetzelfde gesprek.", "Do you have a CV, or a KvK extract as a freelancer? Attach it in the same chat.", "Tem CV, ou certidão KvK como independente? Anexe-o na mesma conversa.", "هل لديك سيرة ذاتية، أو مستخرج KvK كصاحب عمل حر؟ أرفقه في نفس المحادثة."),
 "msgapply": ("Hallo Het Werkt MA, ik wil graag werken.", "Hello Het Werkt MA, I would like to work.", "Olá Het Werkt MA, gostaria de trabalhar.", "مرحبًا Het Werkt MA، أرغب في العمل."),
 "msgstaff": ("Hallo Het Werkt MA, wij zoeken personeel.", "Hello Het Werkt MA, we are looking for staff.", "Olá Het Werkt MA, procuramos pessoal.", "مرحبًا Het Werkt MA، نبحث عن موظفين."),
 "msgq": ("Hallo Het Werkt MA, ik heb een vraag.", "Hello Het Werkt MA, I have a question.", "Olá Het Werkt MA, tenho uma pergunta.", "مرحبًا Het Werkt MA، لدي سؤال."),
 # route
 "routeh": ("Van hallo tot eerste werkdag", "From hello to your first day", "Do olá ao primeiro dia", "من أول تحية إلى أول يوم عمل"),
 # languages band
 "langh": ("Wij spreken jouw taal", "We speak your language", "Falamos a sua língua", "نتحدث لغتك"),
 "langp": ("Nederlands, Engels, Portugees en Arabisch. Aan de telefoon, op WhatsApp en op deze website.", "Dutch, English, Portuguese and Arabic. On the phone, on WhatsApp and on this website.", "Neerlandês, inglês, português e árabe. Ao telefone, no WhatsApp e neste site.", "الهولندية والإنجليزية والبرتغالية والعربية. على الهاتف وواتساب وعلى هذا الموقع."),
 # employers teaser / final
 "emph": ("Personeel nodig?", "Need staff?", "Precisa de pessoal?", "هل تحتاج إلى موظفين؟"),
 "empp": ("Van één dag tot een langdurig project. U vertelt wat u zoekt, wij stellen gescreende mensen voor.", "From one day to a long project. Tell us what you need and we introduce screened people.", "De um dia a um projeto longo. Diga-nos o que procura e apresentamos pessoas verificadas.", "من يوم واحد إلى مشروع طويل. أخبرنا بما تحتاجه وسنقدم لك أشخاصًا تم التحقق منهم."),
 "st1": ("vacatures", "jobs", "vagas", "وظيفة"), "st2": ("sectoren", "sectors", "setores", "قطاعات"), "st3": ("talen", "languages", "línguas", "لغات"), "st4": ("opgericht", "founded", "fundação", "سنة التأسيس"),
 "endh2": ("Koffie in Lijnden?", "Coffee in Lijnden?", "Um café em Lijnden?", "قهوة في Lijnden؟"),
 "endp2": ("Kom langs op de Tokyostraat 19-H of stuur een bericht.", "Visit us at Tokyostraat 19-H or send a message.", "Visite-nos na Tokyostraat 19-H ou envie uma mensagem.", "زرنا في Tokyostraat 19-H أو أرسل لنا رسالة."),
 "endh3": ("Staat je baan er niet bij?", "Can't find your job?", "Não encontrou o seu trabalho?", "لم تجد وظيفتك؟"),
 "endp3": ("Vertel ons wat je zoekt. We kijken met je mee.", "Tell us what you're looking for. We'll look with you.", "Diga-nos o que procura. Procuramos consigo.", "أخبرنا عمّا تبحث وسنبحث معك."),
 "endh4": ("Welke uren passen bij jou?", "Which hours suit you?", "Que horário lhe convém?", "ما الأوقات التي تناسبك؟"),
 "endp4": ("Vroeg, laat of in de nacht. Vertel het ons.", "Early, late or at night. Tell us.", "Cedo, tarde ou à noite. Diga-nos.", "صباحًا أو مساءً أو ليلًا. أخبرنا."),
 "whye": ("Waarom bedrijven ons bellen", "Why companies call us", "Porque as empresas nos ligam", "لماذا تتصل بنا الشركات"),
 "four": ("Vier stappen. Meer niet.", "Four steps. That's all.", "Quatro passos. Só isso.", "أربع خطوات فقط"),
 "endh": ("Morgen aan het werk?", "Working tomorrow?", "A trabalhar amanhã?", "تعمل غدًا؟"),
 "endp": ("App of bel ons. Je krijgt een echt mens aan de lijn.", "Message or call us. You'll talk to a real person.", "Envie mensagem ou ligue. Vai falar com uma pessoa real.", "راسلنا أو اتصل بنا وستتحدث مع شخص حقيقي."),
 "callus": ("Bel ons", "Call us", "Ligue-nos", "اتصل بنا"),
 # vacancies page
 "vach": ("Vind werk dat past", "Find work that fits", "Encontre o trabalho certo", "اعثر على عمل يناسبك"),
 "vacp": ("Neem contact op voor de actuele uren, locatie en het salaris.", "Contact us for current hours, location and pay.", "Contacte-nos para saber horários, local e salário atuais.", "تواصل معنا لمعرفة الساعات والموقع والراتب الحالي."),
 "search": ("Zoek op functie of plaats", "Search by job or place", "Procurar por função ou local", "ابحث عن وظيفة أو مكان"),
 "found": ("vacatures gevonden", "jobs found", "vagas encontradas", "وظيفة متاحة"),
 "none": ("Niets gevonden. Probeer een ander woord, of stuur ons een bericht: we zoeken met je mee.", "Nothing found. Try another word, or message us and we'll help you look.", "Nada encontrado. Tente outra palavra ou envie-nos mensagem.", "لا توجد نتائج. جرّب كلمة أخرى أو راسلنا وسنساعدك في البحث."),
 "contract": ("ZZP of loondienst", "Freelance or employed", "Independente ou contrato", "عمل حر أو بعقد"),
 "hours": ("Uren in overleg", "Hours to be agreed", "Horário a combinar", "الساعات حسب الاتفاق"),
 "list": ("Liever een lijst?", "Prefer a list?", "Prefere uma lista?", "تفضّل قائمة؟"),
 # employers page
 "eh": ("Mensen die er staan", "People who show up", "Pessoas que aparecem", "أشخاص يمكنك الاعتماد عليهم"),
 "ep": ("Betrouwbaar personeel wanneer u het nodig heeft, zonder papierwerk.", "Reliable staff when you need them, without the paperwork.", "Pessoal de confiança quando precisa, sem burocracia.", "موظفون موثوقون عند الحاجة وبدون أعمال ورقية."),
 "servh": ("Drie manieren om samen te werken", "Three ways to work together", "Três formas de trabalhar juntos", "ثلاث طرق للتعاون"),
 "formh": ("Hoeveel handen heeft u nodig?", "How many hands do you need?", "De quantas mãos precisa?", "كم عاملًا تحتاج؟"),
 "formp": ("We nemen binnen 24 uur contact met u op.", "We contact you within 24 hours.", "Contactamos em 24 horas.", "سنتواصل معك خلال 24 ساعة."),
 "howh": ("Van telefoontje tot versterking", "From phone call to extra hands", "Do telefonema ao reforço da equipa", "من المكالمة إلى الدعم"),
 "zzph": ("ZZP of loondienst?", "Freelance or employed?", "Independente ou contrato?", "عمل حر أم بعقد؟"),
 "caolink": ("Lees de cao bij de ABU", "Read the agreement at ABU", "Leia o acordo na ABU", "اقرأ الاتفاقية لدى ABU"),
 # seekers page
 "wh": ("Jij werkt. Wij regelen de rest.", "You work. We sort the rest.", "Você trabalha. Nós tratamos do resto.", "أنت تعمل ونحن نتولى الباقي."),
 "wp": ("Schrijf je gratis in. Je krijgt een vaste contactpersoon die jouw taal spreekt.", "Sign up for free. You get one contact person who speaks your language.", "Inscrição gratuita. Terá uma pessoa de contacto que fala a sua língua.", "سجّل مجانًا. ستحصل على شخص اتصال دائم يتحدث لغتك."),
 "whatyou": ("Wat je van ons krijgt", "What you get from us", "O que recebe de nós", "ما الذي نقدمه لك"),
 "signup": ("Schrijf je in", "Sign up", "Inscreva-se", "سجّل الآن"),
 # about
 "ah": ("Begonnen in de transport. Nu overal.", "Started in transport. Now everywhere.", "Começámos nos transportes. Hoje, em todo o lado.", "بدأنا في النقل واليوم في كل مكان."),
 "ap": ("Uw partner in personeel sinds 2025.", "Your staffing partner since 2025.", "O seu parceiro de recrutamento desde 2025.", "شريككم في التوظيف منذ 2025."),
 "a1": ("Het Werkt MA is opgericht met één doel: werkzoekenden en werkgevers op een persoonlijke manier bij elkaar brengen.", "Het Werkt MA was founded with one goal: bringing job seekers and employers together in a personal way.", "A Het Werkt MA nasceu com um objetivo: aproximar candidatos e empresas de forma pessoal.", "تأسست Het Werkt MA بهدف واحد: الجمع بين الباحثين عن عمل وأصحاب العمل بطريقة شخصية."),
 "a2": ("Onze wortels liggen in transport en logistiek. Van daaruit groeiden we door naar schoonmaak, beveiliging en de bouw. We spreken Nederlands, Engels, Portugees en Arabisch, zodat meer mensen bij ons terechtkunnen.", "Our roots are in transport and logistics. From there we grew into cleaning, security and construction. We speak Dutch, English, Portuguese and Arabic, so more people can turn to us.", "As nossas raízes estão nos transportes e na logística. Daí crescemos para a limpeza, a segurança e a construção. Falamos neerlandês, inglês, português e árabe, para que mais pessoas possam contar connosco.", "جذورنا في النقل واللوجستيات، ومنها توسعنا إلى النظافة والأمن والبناء. نتحدث الهولندية والإنجليزية والبرتغالية والعربية ليتمكن عدد أكبر من الناس من اللجوء إلينا."),
 "first": ("Voornaam", "First name", "Nome próprio", "الاسم الأول"), "last": ("Achternaam", "Last name", "Apelido", "اسم العائلة"),
 "subject": ("Onderwerp", "Subject", "Assunto", "الموضوع"), "question": ("Algemene vraag", "General question", "Pergunta geral", "سؤال عام"), "complaint": ("Klacht", "Complaint", "Reclamação", "شكوى"),
 "need": ("Vul dit nog in", "Please fill this in", "Preencha este campo", "يرجى ملء هذا الحقل"), "badmail": ("Dit e-mailadres klopt niet", "This email address isn't right", "Este e-mail não está correto", "عنوان البريد غير صحيح"), "tick": ("Zet hier een vinkje", "Please tick this box", "Assinale esta caixa", "يرجى وضع علامة هنا"),
 "writeh": ("Stuur ons een bericht", "Send us a message", "Envie-nos uma mensagem", "أرسل لنا رسالة"), "writep": ("Hoe kunnen we helpen? We reageren zo snel mogelijk.", "How can we help? We reply as soon as we can.", "Como podemos ajudar? Respondemos o mais depressa possível.", "كيف يمكننا المساعدة؟ سنرد في أقرب وقت ممكن."),
 "phoneh": ("Telefoon", "Phone", "Telefone", "الهاتف"), "country": ("Nederland", "The Netherlands", "Países Baixos", "هولندا"),
 "a3": ("Vandaag zijn we trots op een groeiende groep tevreden werkgevers en werknemers. Onze persoonlijke aanpak en snelle service maken het verschil.", "Today we are proud of a growing group of satisfied employers and employees. Our personal approach and fast service make the difference.", "Hoje orgulhamo-nos de um grupo crescente de empresas e trabalhadores satisfeitos. A abordagem pessoal e o serviço rápido fazem a diferença.", "نفتخر اليوم بمجموعة متنامية من أصحاب العمل والموظفين الراضين. نهجنا الشخصي وخدمتنا السريعة يصنعان الفرق."),
 "whyh": ("Waarom Het Werkt MA?", "Why Het Werkt MA?", "Porquê a Het Werkt MA?", "لماذا Het Werkt MA؟"),
 "zzpok": ("SNA-gecertificeerd. Bevoegd voor zzp-detachering.", "SNA certified. Authorised for freelance (ZZP) secondment.", "Certificação SNA. Autorizados para destacamento de independentes (ZZP).", "معتمدون من SNA ومخولون بإعارة أصحاب العمل الحر (ZZP)."),
 "right1": ("De juiste mensen,", "The right people,", "As pessoas certas,", "الأشخاص المناسبون"),
 "right2": ("op de juiste plek", "in the right place", "no lugar certo", "في المكان المناسب"),
 "valh": ("Waar we voor staan", "What we stand for", "Os nossos valores", "قيمنا"),
 "certp": ("Het werkt MA B.V. staat in het officiële SNA-register.", "Het werkt MA B.V. is listed in the official SNA register.", "A Het werkt MA B.V. consta no registo oficial da SNA.", "شركة ‎Het werkt MA B.V.‎ مدرجة في سجل SNA الرسمي."),
 "certb": ("Bekijk het zelf", "Check it yourself", "Confirme aqui", "تحقق بنفسك"),
 "snah": ("SNA-keurmerk", "SNA quality mark", "Selo SNA", "علامة الجودة SNA"),
 "snap": ("Het SNA-keurmerk is er voor uitzendbureaus en onderaannemers. Een onafhankelijke instelling controleert periodiek of we voldoen aan de norm.", "The SNA mark is for employment agencies and subcontractors. An independent body checks regularly that we meet the standard.", "O selo SNA destina-se a agências de trabalho e subempreiteiros. Uma entidade independente verifica periodicamente se cumprimos a norma.", "علامة SNA مخصصة لوكالات التوظيف والمقاولين من الباطن. وتتحقق جهة مستقلة بشكل دوري من التزامنا بالمعيار."),
 # contact
 "ch": ("Zeg het maar", "Talk to us", "Fale connosco", "تحدث إلينا"),
 "cp": ("Bel, app of kom langs in Lijnden.", "Call, message or visit us in Lijnden.", "Ligue, envie mensagem ou visite-nos em Lijnden.", "اتصل أو راسلنا أو زرنا في لايندن."),
 "address": ("Adres", "Address", "Morada", "العنوان"), "openh": ("Openingstijden", "Opening hours", "Horário", "ساعات العمل"),
 "opennow": ("Nu open", "Open now", "Aberto agora", "مفتوح الآن"), "closednow": ("Nu gesloten, app gerust", "Closed now, feel free to message", "Fechado agora, envie mensagem", "مغلق الآن، يمكنك مراسلتنا"),
 "days": ("Maandag t/m vrijdag|Zaterdag|Zondag|Gesloten", "Monday to Friday|Saturday|Sunday|Closed", "Segunda a sexta|Sábado|Domingo|Fechado", "من الاثنين إلى الجمعة|السبت|الأحد|مغلق"),
 "maps": ("Open in Google Maps", "Open in Google Maps", "Abrir no Google Maps", "افتح في خرائط Google"),
 # sector page
 "roles": ("Functies in deze sector", "Jobs in this sector", "Funções neste setor", "وظائف هذا القطاع"),
 "why": ("Zo pakken wij het aan", "How we do it", "Como trabalhamos", "كيف نعمل"),
 "other": ("Andere sectoren", "Other sectors", "Outros setores", "قطاعات أخرى"),
 # footer / legal
 "privacy": ("Privacybeleid", "Privacy policy", "Política de privacidade", "سياسة الخصوصية"), "terms": ("Voorwaarden", "Terms", "Termos", "الشروط"), "cookies": ("Cookies", "Cookies", "Cookies", "ملفات الارتباط"),
 "draft": ("Concept. Laat deze tekst controleren voordat de website live gaat.", "Draft. Have this text checked before the website goes live.", "Rascunho. Este texto deve ser revisto antes da publicação.", "مسودة. يجب مراجعة هذا النص قبل نشر الموقع."),
 "nf": ("Verkeerde afslag", "Wrong turn", "Saída errada", "منعطف خاطئ"), "nfp": ("Deze pagina bestaat niet. We brengen je terug naar de weg.", "This page doesn't exist. Let's get you back on the road.", "Esta página não existe. Voltemos à estrada.", "هذه الصفحة غير موجودة. لنعد إلى الطريق."),
 "backhome": ("Naar home", "Go home", "Ir para o início", "إلى الرئيسية"),
}

# key: (slug, clock, camera position in the world, name, headline, text, reasons[4])
SECTORS = {
 "transport": ("transport-logistiek", "05:30", 1800, ("Transport & Logistiek", "Transport & Logistics", "Transportes e Logística", "النقل واللوجستيات"),
  ("De eerste rit vertrekt", "The first truck leaves", "Parte o primeiro camião", "تنطلق أول شاحنة"),
  ("Van CE-chauffeur tot loodsmedewerker: mensen die uw goederen op tijd laten aankomen.", "From CE drivers to warehouse staff: people who get your goods there on time.", "De motoristas CE a operadores de armazém: pessoas que fazem a mercadoria chegar a horas.", "من سائقي CE إلى عمال المستودعات: أشخاص يوصلون بضائعك في الوقت المحدد."),
  [(('Ervaren chauffeurs', 'Experienced drivers', 'Motoristas com experiência', 'سائقون ذوو خبرة'), ('C en CE, met geldige papieren en code 95.', 'C and CE, with valid papers and Code 95.', 'C e CE, com documentos válidos e código 95.', 'رخص C وCE مع أوراق سارية وشهادة Code 95.')),
   (('Magazijnpersoneel', 'Warehouse staff', 'Pessoal de armazém', 'موظفو المستودعات'), ('Loodsmedewerkers en orderpickers.', 'Warehouse workers and order pickers.', 'Operadores de armazém e preparadores de encomendas.', 'عمال مستودعات ومجهزو طلبات.')),
   (('Flexibele inzet', 'Flexible hours', 'Disponibilidade flexível', 'مرونة في العمل'), ('24/7 beschikbaar voor uw planning.', 'Available 24/7 for your schedule.', 'Disponíveis 24/7 para o seu planeamento.', 'متاحون على مدار الساعة حسب جدولك.')),
   (('In heel Nederland', 'All over the Netherlands', 'Em todos os Países Baixos', 'في جميع أنحاء هولندا'), ('Medewerkers in elke regio.', 'Staff in every region.', 'Pessoal em todas as regiões.', 'موظفون في كل المناطق.')),
   (('Vaste teams', 'Regular teams', 'Equipas fixas', 'فرق ثابتة'), ('Constante kwaliteit, met bekende gezichten.', 'Steady quality, with familiar faces.', 'Qualidade constante, com caras conhecidas.', 'جودة ثابتة ووجوه مألوفة.')),
   (('Gecertificeerd', 'Certified', 'Certificados', 'معتمدون'), ('Onze chauffeurs hebben VCA en ADR.', 'Our drivers hold VCA and ADR certificates.', 'Os nossos motoristas têm VCA e ADR.', 'سائقونا حاصلون على شهادتي VCA وADR.'))]),
 "bouw": ("bouw-techniek-infra", "10:00", 3230, ("Bouw, Techniek & Infra", "Construction, Technical & Infra", "Construção, Técnica e Infraestruturas", "البناء والتقنية والبنية التحتية"),
  ("De bouw draait op volle toeren", "The site is in full swing", "A obra está a todo o vapor", "موقع البناء في أوج نشاطه"),
  ("Loodgieters, elektriciens, timmerlieden en grondwerkers voor nieuwbouw en renovatie.", "Plumbers, electricians, carpenters and ground workers for new builds and renovation.", "Canalizadores, eletricistas, carpinteiros e trabalhadores de terraplenagem para obra nova e renovação.", "سباكون وكهربائيون ونجارون وعمال حفر للمباني الجديدة والترميم."),
  [(('Veiligheid eerst', 'Safety first', 'Segurança em primeiro lugar', 'السلامة أولًا'), ('Medewerkers met VCA Basis of VCA VOL.', 'Workers with VCA Basic or VCA VOL.', 'Trabalhadores com VCA Básico ou VCA VOL.', 'عمال حاصلون على شهادة VCA الأساسية أو VOL.')),
   (('Vakbekwaam', 'Skilled', 'Qualificados', 'مهارة مهنية'), ("Ervaren mensen met de juiste diploma's.", 'Experienced people with the right diplomas.', 'Pessoas experientes com os diplomas certos.', 'أشخاص ذوو خبرة بالشهادات المناسبة.')),
   (('Diverse projecten', 'All kinds of projects', 'Vários projetos', 'مشاريع متنوعة'), ('Van nieuwbouw tot renovatie.', 'From new builds to renovation.', 'Da obra nova à renovação.', 'من المباني الجديدة إلى الترميم.')),
   (('Precisiewerk', 'Precision work', 'Trabalho de precisão', 'عمل دقيق'), ('Kwaliteit staat voorop.', 'Quality comes first.', 'A qualidade está em primeiro lugar.', 'الجودة أولًا.')),
   (('Teamwerk', 'Teamwork', 'Trabalho em equipa', 'عمل جماعي'), ('Ploegen die goed op elkaar zijn ingespeeld.', 'Crews that work well together.', 'Equipas que trabalham bem em conjunto.', 'فرق متفاهمة تعمل معًا جيدًا.'))]),
 "schoonmaak": ("schoonmaak", "18:00", 4700, ("Schoonmaak", "Cleaning", "Limpeza", "النظافة"),
  ("Kantoor leeg, wij beginnen", "The office empties, we begin", "O escritório esvazia, nós começamos", "يفرغ المكتب ونبدأ نحن"),
  ("Voor kantoren en industrie. Van dagelijks onderhoud tot glasbewassing en specialistische vloeren.", "For offices and industry. From daily cleaning to windows and specialist floors.", "Para escritórios e indústria. Da limpeza diária aos vidros e pavimentos especiais.", "للمكاتب والمصانع. من التنظيف اليومي إلى النوافذ والأرضيات المتخصصة."),
  [(('Topkwaliteit', 'Top quality', 'Qualidade superior', 'جودة عالية'), ('Elke keer hetzelfde hoge niveau.', 'The same high level every time.', 'Sempre o mesmo nível elevado.', 'نفس المستوى العالي في كل مرة.')),
   (('Kantoorschoonmaak', 'Office cleaning', 'Limpeza de escritórios', 'تنظيف المكاتب'), ('Dagelijks onderhoud van kantoorpanden.', 'Daily cleaning of office buildings.', 'Limpeza diária de edifícios de escritórios.', 'صيانة يومية لمباني المكاتب.')),
   (('Flexibele tijden', 'Flexible times', 'Horários flexíveis', 'أوقات مرنة'), ('Schoonmaak op de tijden die u wenst.', 'Cleaning at the times you want.', 'Limpeza nas horas que quiser.', 'تنظيف في الأوقات التي تريدها.')),
   (('Betrouwbaar', 'Reliable', 'De confiança', 'موثوق'), ('Vaste medewerkers die u kunt vertrouwen.', 'Regular staff you can trust.', 'Pessoal fixo em quem pode confiar.', 'موظفون ثابتون يمكنك الوثوق بهم.')),
   (('Getraind personeel', 'Trained staff', 'Pessoal com formação', 'موظفون مدربون'), ('Medewerkers met een professionele training.', 'Staff with professional training.', 'Trabalhadores com formação profissional.', 'موظفون حاصلون على تدريب مهني.')),
   (('Volgens de norm', 'To the standard', 'Segundo as normas', 'وفق المعايير'), ('We werken volgens de branchestandaarden.', 'We work to industry standards.', 'Trabalhamos segundo as normas do setor.', 'نعمل وفق معايير القطاع.'))]),
 "beveiliging": ("beveiliging", "23:00", 6170, ("Beveiliging", "Security", "Segurança", "الأمن"),
  ("Iemand let op", "Someone is watching over it", "Alguém está de vigia", "هناك من يحرس"),
  ("Gecertificeerde beveiligers met de juiste pas, van objecten en evenementen tot luchtvaart.", "Certified guards with the right pass, from buildings and events to aviation.", "Seguranças certificados com o cartão certo, de edifícios e eventos à aviação.", "حراس معتمدون يحملون البطاقة المناسبة، من المباني والفعاليات إلى الطيران."),
  [(('Gecertificeerd', 'Certified', 'Certificados', 'معتمدون'), ('Met alle benodigde beveiligingspassen.', 'With all the security passes required.', 'Com todos os cartões de segurança necessários.', 'مع جميع بطاقات الأمن المطلوبة.')),
   (('Surveillance', 'Surveillance', 'Vigilância', 'المراقبة'), ('Professionele bewaking en toezicht.', 'Professional guarding and supervision.', 'Vigilância e supervisão profissionais.', 'حراسة ومراقبة احترافية.')),
   (('24/7 beschikbaar', 'Available 24/7', 'Disponíveis 24/7', 'متاحون على مدار الساعة'), ('Beveiliging op elk gewenst moment.', 'Security whenever you need it.', 'Segurança a qualquer hora.', 'الأمن في أي وقت تحتاجه.')),
   (('Getraind', 'Trained', 'Com formação', 'مدربون'), ('Personeel met EHBO en BHV.', 'Staff trained in first aid (EHBO) and emergency response (BHV).', 'Pessoal com primeiros socorros (EHBO) e emergência (BHV).', 'موظفون مدربون على الإسعافات الأولية (EHBO) والطوارئ (BHV).')),
   (('Vaste teams', 'Regular teams', 'Equipas fixas', 'فرق ثابتة'), ('Bekende gezichten op uw locatie.', 'Familiar faces at your site.', 'Caras conhecidas no seu local.', 'وجوه مألوفة في موقعك.')),
   (('Snelle respons', 'Fast response', 'Resposta rápida', 'استجابة سريعة'), ('Direct handelen bij incidenten.', 'Immediate action when something happens.', 'Ação imediata em caso de incidente.', 'تصرف فوري عند وقوع أي حادث.'))]),
}
LOC = {"nl": ("Heel Nederland", "All over the Netherlands", "Todos os Países Baixos", "جميع أنحاء هولندا"), "div": ("Diverse locaties", "Various locations", "Vários locais", "مواقع مختلفة"), "ran": ("Randstad", "Randstad", "Randstad", "راندستاد")}

JOBS = [
 ("transport", "nl", ("CE-chauffeur", "CE truck driver", "Motorista CE", "سائق شاحنة CE"), ("Ervaren CE-chauffeurs voor diverse opdrachtgevers in het transport.", "Experienced CE drivers for various transport clients.", "Motoristas CE com experiência para vários clientes.", "سائقو CE ذوو خبرة لعملاء مختلفين في قطاع النقل.")),
 ("bouw", "nl", ("Timmerman", "Carpenter", "Carpinteiro", "نجار"), ("Timmerlieden voor diverse bouwprojecten.", "Carpenters for a range of building projects.", "Carpinteiros para vários projetos de construção.", "نجارون لمشاريع بناء متنوعة.")),
 ("schoonmaak", "nl", ("Schoonmaakmedewerker", "Cleaner", "Profissional de limpeza", "عامل نظافة"), ("Allround schoonmakers voor kantoren en bedrijfspanden.", "All-round cleaners for offices and business premises.", "Limpeza geral de escritórios e instalações.", "عمال نظافة للمكاتب ومباني الشركات.")),
 ("beveiliging", "nl", ("Beveiliger grijze pas", "Security guard, grey pass", "Segurança, cartão cinzento", "حارس أمن، بطاقة رمادية"), ("Beveiligers met grijze pas voor luchtvaartbeveiliging.", "Guards with a grey pass for aviation security.", "Seguranças com cartão cinzento para a aviação.", "حراس ببطاقة رمادية لأمن الطيران.")),
 ("transport", "div", ("Loodsmedewerker", "Warehouse worker", "Operador de armazém", "عامل مستودع"), ("Loodsmedewerkers voor magazijnen en distributiecentra.", "Warehouse workers for depots and distribution centres.", "Operadores para armazéns e centros de distribuição.", "عمال للمستودعات ومراكز التوزيع.")),
 ("bouw", "nl", ("Loodgieter", "Plumber", "Canalizador", "سباك"), ("Ervaren loodgieters voor nieuwbouw en renovatie.", "Experienced plumbers for new builds and renovation.", "Canalizadores com experiência em obra nova e renovação.", "سباكون ذوو خبرة للمباني الجديدة والترميم.")),
 ("schoonmaak", "nl", ("Vloerspecialist", "Floor specialist", "Especialista em pavimentos", "أخصائي أرضيات"), ("Ervaren specialisten voor alle soorten vloeren.", "Experienced specialists for all types of floor.", "Especialistas para todos os tipos de pavimento.", "متخصصون ذوو خبرة لجميع أنواع الأرضيات.")),
 ("beveiliging", "nl", ("Beveiliger blauwe pas", "Security guard, blue pass", "Segurança, cartão azul", "حارس أمن، بطاقة زرقاء"), ("Beveiligers met blauwe pas voor objectbeveiliging.", "Guards with a blue pass for site security.", "Seguranças com cartão azul para instalações.", "حراس ببطاقة زرقاء لحراسة المنشآت.")),
 ("transport", "nl", ("C-chauffeur", "C truck driver", "Motorista C", "سائق شاحنة C"), ("C-chauffeurs voor nationaal en regionaal transport.", "C drivers for national and regional transport.", "Motoristas C para transporte nacional e regional.", "سائقو C للنقل الوطني والإقليمي.")),
 ("bouw", "nl", ("Elektricien", "Electrician", "Eletricista", "كهربائي"), ("Elektriciens met ervaring in woningbouw en utiliteit.", "Electricians with experience in homes and commercial buildings.", "Eletricistas com experiência em habitação e edifícios comerciais.", "كهربائيون ذوو خبرة في المساكن والمباني التجارية.")),
 ("schoonmaak", "ran", ("Glazenwasser", "Window cleaner", "Limpador de vidros", "منظف نوافذ"), ("Ervaren glazenwassers voor particulier en zakelijk.", "Experienced window cleaners for homes and businesses.", "Limpadores de vidros para particulares e empresas.", "منظفو نوافذ ذوو خبرة للمنازل والشركات.")),
 ("beveiliging", "nl", ("Beveiliger groene pas", "Security guard, green pass", "Segurança, cartão verde", "حارس أمن، بطاقة خضراء"), ("Beveiligers met groene pas voor evenementen en horeca.", "Guards with a green pass for events and hospitality.", "Seguranças com cartão verde para eventos e restauração.", "حراس ببطاقة خضراء للفعاليات والضيافة.")),
 ("transport", "nl", ("Planner of manager", "Planner or manager", "Planeador ou gestor", "مخطط أو مدير"), ("Planners en managers voor logistieke operaties.", "Planners and managers for logistics operations.", "Planeadores e gestores para operações logísticas.", "مخططون ومديرون للعمليات اللوجستية.")),
 ("bouw", "nl", ("Infra-medewerker", "Infrastructure worker", "Operário de infraestruturas", "عامل بنية تحتية"), ("Medewerkers voor infraprojecten en grondwerk.", "Workers for infrastructure projects and groundwork.", "Operários para infraestruturas e terraplenagem.", "عمال لمشاريع البنية التحتية والحفر.")),
 ("schoonmaak", "ran", ("Vloeronderhouder", "Floor maintenance worker", "Manutenção de pavimentos", "عامل صيانة أرضيات"), ("Specialisten in onderhoud en reiniging van vloeren.", "Specialists in floor care and cleaning.", "Especialistas em manutenção e limpeza de pavimentos.", "متخصصون في صيانة الأرضيات وتنظيفها.")),
 ("beveiliging", "div", ("Beveiliger gele pas", "Security guard, yellow pass", "Segurança, cartão amarelo", "حارس أمن، بطاقة صفراء"), ("Beveiligers met gele pas voor winkels en retail.", "Guards with a yellow pass for shops and retail.", "Seguranças com cartão amarelo para lojas.", "حراس ببطاقة صفراء للمتاجر.")),
 ("schoonmaak", "div", ("Planner schoonmaak", "Cleaning planner", "Planeador de limpeza", "مخطط خدمات النظافة"), ("Planners voor schoonmaakdiensten en roosters.", "Planners for cleaning services and rosters.", "Planeadores para serviços de limpeza e escalas.", "مخططون لخدمات النظافة وجداول العمل.")),
 ("beveiliging", "nl", ("Beveiliger oranje pas", "Security guard, orange pass", "Segurança, cartão laranja", "حارس أمن، بطاقة برتقالية"), ("Beveiligers met oranje pas voor waardetransport.", "Guards with an orange pass for valuables transport.", "Seguranças com cartão laranja para transporte de valores.", "حراس ببطاقة برتقالية لنقل الأموال.")),
]

STEPS = [
 (("Aanmelden", "Sign up", "Inscrição", "التسجيل"), ("Swipe, app, bel of vul het formulier in.", "Swipe, message, call or fill in the form.", "Deslize, envie mensagem, ligue ou preencha o formulário.", "اسحب أو راسلنا أو اتصل أو املأ النموذج.")),
 (("Kennismaken", "Meet", "Conhecer", "التعارف"), ("We bellen je binnen 24 uur en bespreken wat je zoekt.", "We call you within 24 hours to talk about what you want.", "Ligamos em 24 horas para falar do que procura.", "نتصل بك خلال 24 ساعة لنتحدث عما تبحث عنه.")),
 (("Matchen", "Match", "Match", "المطابقة"), ("We zoeken een opdrachtgever die bij je past.", "We find a client that suits you.", "Encontramos um cliente adequado para si.", "نبحث عن صاحب عمل يناسبك.")),
 (("Aan de slag", "Start", "Começar", "ابدأ العمل"), ("Je begint. Wij blijven je aanspreekpunt.", "You start. We stay your point of contact.", "Começa a trabalhar. Continuamos ao seu lado.", "تبدأ العمل ونبقى نقطة اتصالك.")),
]
ESTEPS = [
 (("Contact", "Contact", "Contacto", "التواصل"), ("Bel, app of stuur het formulier.", "Call, message or send the form.", "Ligue, envie mensagem ou o formulário.", "اتصل أو راسلنا أو أرسل النموذج.")),
 (("Intake", "Intake", "Análise", "تحديد الاحتياجات"), ("We bespreken uw wensen en eisen.", "We discuss your needs and requirements.", "Falamos sobre as suas necessidades.", "نناقش احتياجاتك ومتطلباتك.")),
 (("Selectie", "Selection", "Seleção", "الاختيار"), ("We stellen geschikte kandidaten voor.", "We introduce suitable candidates.", "Apresentamos candidatos adequados.", "نقدم لك مرشحين مناسبين.")),
 (("Plaatsing", "Placement", "Colocação", "بدء العمل"), ("De medewerker start bij uw organisatie.", "The employee starts at your company.", "O trabalhador começa na sua empresa.", "يبدأ الموظف العمل لديك.")),
]
SERVICES = [
 (("Uitzenden", "Temporary staffing", "Trabalho temporário", "التوظيف المؤقت"), ("Flexibel personeel voor korte of lange tijd. Wij regelen de administratie.", "Flexible staff for a short or long time. We handle the admin.", "Pessoal flexível por pouco ou muito tempo. Tratamos da administração.", "موظفون مرنون لفترة قصيرة أو طويلة. ونتولى نحن الإدارة.")),
 (("Detacheren", "Secondment", "Destacamento", "الإعارة"), ("Een vaste medewerker op uw locatie voor langere projecten. Wij blijven juridisch werkgever.", "A regular employee at your site for longer projects. We remain the legal employer.", "Um trabalhador fixo no seu local para projetos longos. Continuamos a ser o empregador legal.", "موظف ثابت في موقعك للمشاريع الطويلة. ونبقى نحن صاحب العمل القانوني.")),
 (("Payrolling", "Payrolling", "Payroll", "إدارة الرواتب"), ("U kiest zelf uw mensen. Wij verzorgen het werkgeverschap en de salarissen.", "You choose your own people. We take care of employment and pay.", "Escolhe as suas pessoas. Tratamos do contrato e dos salários.", "تختار موظفيك بنفسك ونتولى نحن التوظيف والرواتب.")),
]
ZZP = [
 (("ZZP / freelance", "Freelance (ZZP)", "Independente (ZZP)", "العمل الحر (ZZP)"), ("Flexibele inzet, eigen tarieven en directe facturatie. We werken vooral met zzp'ers.", "Flexible work, own rates and direct invoicing. We mainly work with freelancers.", "Trabalho flexível, tarifas próprias e faturação direta. Trabalhamos sobretudo com independentes.", "عمل مرن وأسعار خاصة وفوترة مباشرة. نعمل بشكل أساسي مع أصحاب العمل الحر.")),
 (("Loondienst", "Employed", "Contrato de trabalho", "عمل بعقد"), ("Volgens de ABU-cao voor uitzendkrachten, met pensioenopbouw, vakantiegeld en doorbetaling bij ziekte.", "Under the ABU agreement for agency workers, with pension, holiday pay and sick pay.", "Segundo o acordo coletivo ABU, com pensão, subsídio de férias e baixa paga.", "وفق اتفاقية ABU للعمل المؤقت، مع معاش وبدل إجازة وأجر في حالة المرض.")),
]
PERKS = [
 (("Eén vast gezicht", "One familiar face", "Uma cara conhecida", "شخص واحد تعرفه"), ("Steeds dezelfde contactpersoon, die weet wie je bent.", "Always the same contact person, who knows who you are.", "Sempre a mesma pessoa, que sabe quem é.", "نفس شخص الاتصال دائمًا، ويعرفك جيدًا.")),
 (("Hulp in je eigen taal", "Help in your language", "Ajuda na sua língua", "مساعدة بلغتك"), ("Nederlands, Engels, Portugees of Arabisch.", "Dutch, English, Portuguese or Arabic.", "Neerlandês, inglês, português ou árabe.", "الهولندية أو الإنجليزية أو البرتغالية أو العربية.")),
 (("Eerlijk loon", "Fair pay", "Salário justo", "أجر عادل"), ("Marktconform, met secundaire voorwaarden.", "At market rate, with extra benefits.", "Valor de mercado, com regalias adicionais.", "حسب السوق مع مزايا إضافية.")),
 (("Ruimte om te groeien", "Room to grow", "Espaço para crescer", "فرصة للتطور"), ("Van losse diensten naar een vaste functie.", "From single shifts to a permanent job.", "De turnos avulsos a um emprego fixo.", "من ورديات متفرقة إلى وظيفة ثابتة.")),
 (("Flexibele werktijden", "Flexible hours", "Horários flexíveis", "ساعات عمل مرنة"), ("Werk wanneer het jou uitkomt.", "Work when it suits you.", "Trabalhe quando lhe convém.", "اعمل في الوقت الذي يناسبك.")),
 (("Diverse vacatures", "All kinds of jobs", "Vagas variadas", "وظائف متنوعة"), ("Kies uit functies in vier sectoren.", "Choose from jobs in four sectors.", "Escolha entre funções em quatro setores.", "اختر من وظائف في أربعة قطاعات.")),
 (("Zekerheid", "Security", "Segurança", "الأمان الوظيفي"), ("Correct salaris en goede arbeidsvoorwaarden.", "Correct pay and good working conditions.", "Salário correto e boas condições de trabalho.", "راتب صحيح وظروف عمل جيدة.")),
]
WHY = [  # reasons for employers
 (("Snel geregeld", "Arranged fast", "Rápido", "سرعة في التنفيذ"), ("Binnen 24 uur contact en geschikte kandidaten.", "Contact and suitable candidates within 24 hours.", "Contacto e candidatos adequados em 24 horas.", "تواصل ومرشحون مناسبون خلال 24 ساعة.")),
 (("Groot netwerk", "Large network", "Grande rede", "شبكة واسعة"), ("Gekwalificeerde mensen in vier sectoren.", "Qualified people in four sectors.", "Pessoas qualificadas em quatro setores.", "أشخاص مؤهلون في أربعة قطاعات.")),
 (("Gescreend", "Screened", "Verificados", "تم التحقق منهم"), ("Alle medewerkers zijn gecheckt.", "All staff are checked.", "Todos os trabalhadores são verificados.", "جميع الموظفين تم التحقق منهم.")),
 (("SNA-gecertificeerd", "SNA certified", "Certificação SNA", "معتمدون من SNA"), ("En bevoegd voor zzp-detachering.", "And authorised for freelance (ZZP) secondment.", "E autorizados para destacamento de independentes (ZZP).", "ومخولون بإعارة أصحاب العمل الحر (ZZP).")),
 (("Flexibel", "Flexible", "Flexível", "مرونة"), ("Van één dag tot langdurige detachering.", "From one day to long-term secondment.", "De um dia a um destacamento prolongado.", "من يوم واحد إلى إعارة طويلة الأمد.")),
 (("24/7 ondersteuning", "24/7 support", "Apoio 24/7", "دعم على مدار الساعة"), ("Altijd bereikbaar voor vragen.", "Always available for questions.", "Sempre disponíveis para perguntas.", "متاحون دائمًا للإجابة عن أسئلتك.")),
]
WHYHOME = [  # home page
 (("SNA-gecertificeerd", "SNA certified", "Certificação SNA", "معتمدون من SNA"), ("We voldoen aan de kwaliteitseisen van de Stichting Normering Arbeid.", "We meet the quality requirements of the Labour Standards Foundation (SNA).", "Cumprimos os requisitos de qualidade da Stichting Normering Arbeid (SNA).", "نستوفي متطلبات الجودة لمؤسسة معايير العمل (SNA).")),
 (("Snelle plaatsing", "Fast placement", "Colocação rápida", "توظيف سريع"), ("Binnen 24 uur contact en snel een geschikte kandidaat.", "Contact within 24 hours and a suitable candidate fast.", "Contacto em 24 horas e um candidato adequado rapidamente.", "تواصل خلال 24 ساعة ومرشح مناسب بسرعة.")),
 (("Betrouwbare vakmensen", "Reliable professionals", "Profissionais de confiança", "مهنيون موثوقون"), ("Gecheckt en gemotiveerd.", "Checked and motivated.", "Verificados e motivados.", "تم التحقق منهم ولديهم الحافز.")),
 (("Meertalig", "Multilingual", "Multilingue", "متعددو اللغات"), ("We spreken Nederlands, Engels, Portugees en Arabisch.", "We speak Dutch, English, Portuguese and Arabic.", "Falamos neerlandês, inglês, português e árabe.", "نتحدث الهولندية والإنجليزية والبرتغالية والعربية.")),
 (("Persoonlijke aanpak", "Personal approach", "Abordagem pessoal", "نهج شخصي"), ("Directe lijnen en een vaste contactpersoon.", "Direct lines and one contact person.", "Contacto direto e uma pessoa fixa.", "تواصل مباشر وشخص اتصال ثابت.")),
]
STATS = [  # the owner's own numbers, from his current website. Let him confirm them
 (500, "+", ("Succesvolle plaatsingen", "Successful placements", "Colocações bem-sucedidas", "عملية توظيف ناجحة")),
 (150, "+", ("Tevreden klanten", "Satisfied clients", "Clientes satisfeitos", "عميل راضٍ")),
 (98, "%", ("Tevredenheid", "Satisfaction", "Satisfação", "نسبة الرضا")),
 (0, "24/7", ("Ondersteuning", "Support", "Apoio", "الدعم")),
]
SERVLIST = [
 [("Snelle invulling van vacatures", "Vacancies filled fast", "Vagas preenchidas rapidamente", "شغل الوظائف بسرعة"), ("Geen langlopende verplichtingen", "No long-term obligations", "Sem obrigações a longo prazo", "بدون التزامات طويلة الأمد")],
 [("Vaste medewerker op uw locatie", "A regular employee at your site", "Trabalhador fixo no seu local", "موظف ثابت في موقعك"), ("Flexibiliteit met zekerheid", "Flexibility with certainty", "Flexibilidade com segurança", "مرونة مع ضمان")],
 [("U behoudt de selectie", "You keep control of selection", "A seleção continua a ser sua", "الاختيار يبقى بيدك"), ("Volledige salarisadministratie", "Full payroll administration", "Processamento salarial completo", "إدارة كاملة للرواتب")],
]
FREE = [("Gratis inschrijving", "Free sign-up", "Inscrição gratuita", "تسجيل مجاني"), ("Persoonlijke begeleiding", "Personal guidance", "Acompanhamento pessoal", "مرافقة شخصية"), ("Snel aan het werk", "At work fast", "A trabalhar rapidamente", "بدء العمل بسرعة"), ("Hulp in vier talen", "Help in four languages", "Ajuda em quatro línguas", "مساعدة بأربع لغات")]
SNA = [
 ("Correcte afdracht van loonheffingen en btw", "Payroll taxes and VAT paid correctly", "Impostos salariais e IVA pagos corretamente", "سداد ضرائب الأجور وضريبة القيمة المضافة بشكل صحيح"),
 ("Gecontroleerde identiteit van uitzendkrachten", "Identity of agency workers checked", "Identidade dos trabalhadores verificada", "التحقق من هوية العمال"),
 ("Correcte arbeidsovereenkomsten", "Correct employment contracts", "Contratos de trabalho corretos", "عقود عمل صحيحة"),
 ("Bevoegd voor zzp-detachering", "Authorised for freelance (ZZP) secondment", "Autorizados para destacamento de independentes (ZZP)", "مخولون بإعارة أصحاب العمل الحر (ZZP)"),
]
VALUES = [
 (("Persoonlijk", "Personal", "Pessoal", "شخصي"), ("Iedereen heeft een vaste contactpersoon.", "Everyone has one contact person.", "Todos têm uma pessoa de contacto.", "لكل شخص جهة اتصال ثابتة.")),
 (("Betrouwbaar", "Reliable", "De confiança", "موثوق"), ("We komen onze afspraken na.", "We do what we promise.", "Cumprimos o que prometemos.", "نفي بوعودنا.")),
 (("Kwaliteit", "Quality", "Qualidade", "جودة"), ("Alleen gecheckte professionals.", "Only checked professionals.", "Só profissionais verificados.", "محترفون تم التحقق منهم فقط.")),
 (("Eerlijk", "Honest", "Honestos", "صدق"), ("Altijd open en duidelijk.", "Always open and clear.", "Sempre abertos e claros.", "وضوح وصراحة دائمًا.")),
]
LEGAL = {
 "privacy": [
  (("Wie wij zijn", "Who we are", "Quem somos", "من نحن"), ("Het Werkt MA, Tokyostraat 19-H, 1175 RB Lijnden. KvK 97096229. Vragen over je gegevens? Mail info@hetwerktma.nl.", "Het Werkt MA, Tokyostraat 19-H, 1175 RB Lijnden, the Netherlands. Chamber of Commerce 97096229. Questions about your data? Email info@hetwerktma.nl.", "Het Werkt MA, Tokyostraat 19-H, 1175 RB Lijnden, Países Baixos. Registo comercial 97096229. Dúvidas? info@hetwerktma.nl.", "Het Werkt MA، العنوان Tokyostraat 19-H, 1175 RB Lijnden، هولندا. السجل التجاري 97096229. للأسئلة: info@hetwerktma.nl.")),
  (("Welke gegevens", "Which data", "Que dados", "ما البيانات"), ("Wat je zelf stuurt: naam, telefoonnummer, e-mailadres, gewenste functie en eventueel je cv. Stuur geen kopie van je identiteitsbewijs of je BSN via WhatsApp of e-mail.", "What you send us: name, phone number, email address, the job you want and your CV if you choose. Do not send a copy of your ID or your BSN by WhatsApp or email.", "O que nos envia: nome, telefone, e-mail, função pretendida e, se quiser, o CV. Não envie cópia do documento de identidade nem o BSN por WhatsApp ou e-mail.", "ما ترسله لنا: الاسم ورقم الهاتف والبريد الإلكتروني والوظيفة المطلوبة وسيرتك الذاتية إن رغبت. لا ترسل نسخة من هويتك أو رقم BSN عبر واتساب أو البريد.")),
  (("Waarom", "Why", "Porquê", "لماذا"), ("Om contact met je op te nemen en werk of personeel te vinden, met jouw toestemming of om een overeenkomst voor te bereiden.", "To contact you and find work or staff, with your consent or to prepare an agreement.", "Para o contactar e encontrar trabalho ou pessoal, com o seu consentimento ou para preparar um contrato.", "للتواصل معك وإيجاد عمل أو موظفين، بموافقتك أو للتحضير لاتفاق.")),
  (("Hoe lang", "How long", "Quanto tempo", "المدة"), ("Gegevens van kandidaten verwijderen we uiterlijk [BEWAARTERMIJN] na het laatste contact, tenzij de wet een langere termijn eist.", "We delete candidate data no later than [RETENTION PERIOD] after our last contact, unless the law requires longer.", "Apagamos os dados dos candidatos até [PRAZO] após o último contacto, salvo obrigação legal.", "نحذف بيانات المرشحين خلال [مدة الاحتفاظ] من آخر تواصل، ما لم يفرض القانون مدة أطول.")),
  (("Met wie", "Who we share with", "Com quem", "مع من نشارك"), ("Met opdrachtgevers, alleen als dat nodig is voor een baan die jij wilt. Als je WhatsApp gebruikt, gelden ook de voorwaarden van WhatsApp.", "With clients, only when needed for a job you want. If you use WhatsApp, WhatsApp's own terms apply too.", "Com clientes, só quando necessário para uma vaga que pretende. No WhatsApp aplicam-se também os termos do WhatsApp.", "مع أصحاب العمل فقط عند الحاجة لوظيفة تريدها. وعند استخدام واتساب تسري أيضًا شروط واتساب.")),
  (("Jouw rechten", "Your rights", "Os seus direitos", "حقوقك"), ("Je mag je gegevens inzien, verbeteren, laten verwijderen en je toestemming intrekken. Kom je er met ons niet uit, dan kun je een klacht indienen bij de Autoriteit Persoonsgegevens.", "You may view, correct or delete your data and withdraw consent. If we can't resolve it, you can complain to the Dutch Data Protection Authority (Autoriteit Persoonsgegevens).", "Pode consultar, corrigir ou apagar os seus dados e retirar o consentimento. Pode também reclamar junto da Autoriteit Persoonsgegevens.", "يمكنك الاطلاع على بياناتك وتصحيحها وحذفها وسحب موافقتك. ويمكنك تقديم شكوى إلى هيئة حماية البيانات الهولندية (Autoriteit Persoonsgegevens).")),
 ],
 "voorwaarden": [
  (("Gebruik van deze website", "Using this website", "Utilização do site", "استخدام الموقع"), ("We houden de informatie zo actueel mogelijk. Aan een vacature op deze website kun je geen rechten ontlenen: uren, locatie en salaris spreken we altijd persoonlijk af.", "We keep the information as up to date as we can. A job on this website is not an offer of employment: hours, location and pay are always agreed personally.", "Mantemos a informação tão atual quanto possível. Uma vaga neste site não é uma proposta de contrato: horário, local e salário são sempre acordados pessoalmente.", "نحرص على تحديث المعلومات قدر الإمكان. الوظيفة المنشورة ليست عرض عمل ملزمًا: يتم الاتفاق على الساعات والموقع والأجر شخصيًا.")),
  (("Opdrachten en contracten", "Assignments and contracts", "Contratos", "العقود"), ("Voor opdrachtgevers gelden de algemene voorwaarden die we bij de offerte meesturen: [VOORWAARDEN TOEVOEGEN].", "Clients are subject to the general terms sent with our quote: [ADD TERMS].", "Aos clientes aplicam-se as condições gerais enviadas com a proposta: [ADICIONAR CONDIÇÕES].", "تسري على العملاء الشروط العامة المرفقة بعرض السعر: [أضف الشروط].")),
  (("Toepasselijk recht", "Applicable law", "Lei aplicável", "القانون المطبق"), ("Op deze website is Nederlands recht van toepassing.", "Dutch law applies to this website.", "Aplica-se a lei neerlandesa.", "يخضع هذا الموقع للقانون الهولندي.")),
 ],
 "cookies": [
  (("Geen trackingcookies", "No tracking cookies", "Sem cookies de rastreio", "لا ملفات تتبع"), ("Deze website plaatst geen cookies en volgt je niet. Daarom zie je hier ook geen cookiemelding.", "This website sets no cookies and does not track you. That's why you don't see a cookie banner.", "Este site não usa cookies nem o rastreia. Por isso não vê nenhum aviso de cookies.", "هذا الموقع لا يستخدم ملفات الارتباط ولا يتتبعك. لذلك لا يظهر لك أي إشعار.")),
  (("Links naar andere diensten", "Links to other services", "Ligações externas", "روابط خارجية"), ("Open je WhatsApp of Google Maps via onze website, dan gelden de regels van die dienst.", "If you open WhatsApp or Google Maps from our website, that service's own rules apply.", "Ao abrir o WhatsApp ou o Google Maps, aplicam-se as regras desses serviços.", "عند فتح واتساب أو خرائط Google من موقعنا تسري قواعد تلك الخدمة.")),
 ],
}


# every sector page has its own headings: (how we work, the jobs)
SECHEAD = {
    "transport": (("Zo houden we alles rijdend", "How we keep things moving", "Como mantemos tudo em movimento", "هكذا نُبقي كل شيء في حركة"), ("Vacatures in transport", "Jobs in transport", "Vagas em transportes", "وظائف النقل")),
    "bouw": (("Zo bouwen we", "How we build", "Como construímos", "هكذا نبني"), ("Vacatures in de bouw", "Jobs in construction", "Vagas na construção", "وظائف البناء")),
    "schoonmaak": (("Zo maken we schoon", "How we clean", "Como limpamos", "هكذا ننظّف"), ("Vacatures in de schoonmaak", "Jobs in cleaning", "Vagas na limpeza", "وظائف التنظيف")),
    "beveiliging": (("Zo waken we", "How we keep watch", "Como vigiamos", "هكذا نحرس"), ("Vacatures in de beveiliging", "Jobs in security", "Vagas na segurança", "وظائف الأمن")),
}
