# Builds ru/index.html and it/index.html from index.html by exact replacements.
# Every English fragment must occur exactly as often as listed (default once), so a later
# edit of the English page that breaks a translation fails loudly instead of silently.
import sys, pathlib

root = pathlib.Path(sys.argv[1])
en = (root / "index.html").read_text(encoding="utf-8")

# (english, russian, italian[, expected count])
T = [
  ('<html lang="en">', '<html lang="ru">', '<html lang="it">'),
  ('<title>davyd velychko</title>', '<title>давыд величко</title>', '<title>davyd velychko</title>'),
  ('content="Davyd Velychko — Python developer. Telegram bots, automation scripts, FastAPI backends and React frontends; open-source tools for network security. Freelance since 2020."',
   'content="Давыд Величко — Python-разработчик. Telegram-боты, скрипты автоматизации, бэкенды на FastAPI и фронтенды на React; open-source инструменты для сетевой безопасности. Фриланс с 2020 года."',
   'content="Davyd Velychko — sviluppatore Python. Bot Telegram, script di automazione, backend FastAPI e frontend React; strumenti open source per la sicurezza di rete. Freelance dal 2020."'),
  ('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="ru_RU">', '<meta property="og:locale" content="it_IT">'),
  ('content="davyd velychko — python developer · telegram bots · automation · fastapi &amp; react"',
   'content="давыд величко — python-разработчик · telegram-боты · автоматизация · fastapi и react"',
   'content="davyd velychko — sviluppatore python · bot telegram · automazione · fastapi e react"'),
  ('content="Python developer: Telegram bots, automation and web backends for clients since 2020. Open-source tools for networks and security: a packet-capture analyzer, a DNS resolver, a Redis-compatible server, a mini SIEM."',
   'content="Python-разработчик: Telegram-боты, автоматизация и веб-бэкенды для клиентов с 2020 года. Open-source инструменты для сетей и безопасности: анализатор сетевого трафика, DNS-резолвер, Redis-совместимый сервер, мини-SIEM."',
   'content="Sviluppatore Python: bot Telegram, automazione e backend web per clienti dal 2020. Strumenti open source per reti e sicurezza: un analizzatore di traffico, un resolver DNS, un server compatibile con Redis, un mini SIEM."'),
  ('<meta property="og:url" content="https://dav1dushka.github.io/">', '<meta property="og:url" content="https://dav1dushka.github.io/ru/">', '<meta property="og:url" content="https://dav1dushka.github.io/it/">'),
  ('<link rel="canonical" href="https://dav1dushka.github.io/">', '<link rel="canonical" href="https://dav1dushka.github.io/ru/">', '<link rel="canonical" href="https://dav1dushka.github.io/it/">'),

  # language switch: move aria-current
  ('<a href="/" lang="en" hreflang="en" aria-current="page">en</a> <a href="/ru/" lang="ru" hreflang="ru">ru</a> <a href="/it/" lang="it" hreflang="it">it</a>',
   '<a href="/" lang="en" hreflang="en">en</a> <a href="/ru/" lang="ru" hreflang="ru" aria-current="page">ru</a> <a href="/it/" lang="it" hreflang="it">it</a>',
   '<a href="/" lang="en" hreflang="en">en</a> <a href="/ru/" lang="ru" hreflang="ru">ru</a> <a href="/it/" lang="it" hreflang="it" aria-current="page">it</a>'),
  ('<nav class="lang" aria-label="language">', '<nav class="lang" aria-label="язык">', '<nav class="lang" aria-label="lingua">'),
  ('<b>7</b> jump &nbsp;<b>/</b> terminal', '<b>7</b> разделы &nbsp;<b>/</b> терминал', '<b>7</b> sezioni &nbsp;<b>/</b> terminale'),

  # header
  ('<h1 data-scramble>davyd velychko</h1>', '<h1 data-scramble>давыд величко</h1>', '<h1 data-scramble>davyd velychko</h1>'),
  ('python developer &mdash; telegram bots &middot; automation &middot; fastapi &amp; react &middot; network security',
   'python-разработчик &mdash; telegram-боты &middot; автоматизация &middot; fastapi и react &middot; сетевая безопасность',
   'sviluppatore python &mdash; bot telegram &middot; automazione &middot; fastapi e react &middot; sicurezza di rete'),
  ('<dt>status</dt><dd><span class="dot" aria-hidden="true"></span>online &middot; open to work &middot; taking freelance projects</dd>',
   '<dt>статус</dt><dd><span class="dot" aria-hidden="true"></span>онлайн &middot; открыт к предложениям &middot; беру фриланс-проекты</dd>',
   '<dt>stato</dt><dd><span class="dot" aria-hidden="true"></span>online &middot; disponibile &middot; accetto progetti freelance</dd>'),
  ('<dt>i build</dt><dd>telegram bots, automation scripts, rest apis, react frontends</dd>',
   '<dt>делаю</dt><dd>telegram-боты, скрипты автоматизации, rest api, фронтенды на react</dd>',
   '<dt>realizzo</dt><dd>bot telegram, script di automazione, api rest, frontend react</dd>'),
  ('<dt>looking for</dt><dd>freelance tasks &middot; a junior developer role, remote or relocation</dd>',
   '<dt>ищу</dt><dd>фриланс-задачи &middot; позицию junior-разработчика, удалённо или с релокацией</dd>',
   '<dt>cerco</dt><dd>lavori freelance &middot; un ruolo da sviluppatore junior, da remoto o con trasferimento</dd>'),
  ('<dt>focus</dt><dd>python backend, networking, detection &amp; defensive security</dd>',
   '<dt>фокус</dt><dd>бэкенд на python, сети, обнаружение атак и защита</dd>',
   '<dt>focus</dt><dd>backend python, reti, rilevamento e sicurezza difensiva</dd>'),
  ('<dt>reach me</dt>', '<dt>связь</dt>', '<dt>contatto</dt>'),
  ('<dt>cv</dt><dd><a href="/Davyd_Velychko_CV.pdf" download>download pdf</a> <span class="dim">&middot; one page</span></dd>',
   '<dt>резюме</dt><dd><a href="/Davyd_Velychko_CV.pdf" download>скачать pdf</a> <span class="dim">&middot; одна страница, на английском</span></dd>',
   '<dt>cv</dt><dd><a href="/Davyd_Velychko_CV.pdf" download>scarica pdf</a> <span class="dim">&middot; una pagina, in inglese</span></dd>'),
  ('<dt>last update</dt>', '<dt>обновлено</dt>', '<dt>aggiornato</dt>'),
  ('aria-label="Output of pcaplens on a demo capture"', 'aria-label="Вывод pcaplens на демонстрационном дампе"', 'aria-label="Output di pcaplens su una cattura dimostrativa"'),
  ('<span>real findings, shortened &middot; synthetic demo capture</span>',
   '<span>реальные находки, сокращено &middot; синтетический демо-дамп</span>',
   '<span>risultati reali, abbreviati &middot; cattura sintetica di prova</span>'),
  ('<span class="dim">&hellip; full report: </span>', '<span class="dim">&hellip; полный отчёт: </span>', '<span class="dim">&hellip; report completo: </span>'),
  ('<span>freelance since <b>2020</b></span> &middot; <span><b>8</b> open-source projects</span> &middot; <span><b>230+</b> automated tests</span> &middot; <span>ci on every push</span> &middot; <span><b>5</b> live demos</span>',
   '<span>фриланс с <b>2020</b></span> &middot; <span><b>8</b> open-source проектов</span> &middot; <span><b>230+</b> автотестов</span> &middot; <span>ci на каждый push</span> &middot; <span><b>5</b> живых демо</span>',
   '<span>freelance dal <b>2020</b></span> &middot; <span><b>8</b> progetti open source</span> &middot; <span><b>230+</b> test automatici</span> &middot; <span>ci a ogni push</span> &middot; <span><b>5</b> demo online</span>'),

  # about
  ('<p>I started with frontend &mdash; React and TypeScript &mdash; and now write mostly backend software in Python. I like the layers most people never look at: packets, protocols, logs &mdash; the places where things break and where attacks hide.</p>',
   '<p>Я начинал с фронтенда &mdash; React и TypeScript &mdash; а сейчас пишу в основном бэкенд на Python. Мне нравятся слои, в которые большинство никогда не заглядывает: пакеты, протоколы, логи &mdash; места, где всё ломается и где прячутся атаки.</p>',
   '<p>Ho iniziato con il frontend &mdash; React e TypeScript &mdash; e oggi scrivo soprattutto backend in Python. Mi piacciono i livelli che quasi nessuno guarda: pacchetti, protocolli, log &mdash; i punti in cui le cose si rompono e dove si nascondono gli attacchi.</p>'),
  ('<p>Most of what I build starts from a question like <span class="acc">&ldquo;how does this actually work?&rdquo;</span> So I built a DNS resolver, a Redis-compatible server and a packet-capture analyzer from scratch, each with tests, CI and documentation.</p>',
   '<p>Почти всё, что я делаю, начинается с вопроса <span class="acc">&laquo;а как это на самом деле работает?&raquo;</span> Поэтому я с нуля написал DNS-резолвер, Redis-совместимый сервер и анализатор сетевого трафика &mdash; каждый с тестами, CI и документацией.</p>',
   '<p>Quasi tutto ciò che costruisco nasce da una domanda come <span class="acc">&laquo;come funziona davvero?&raquo;</span> Così ho scritto da zero un resolver DNS, un server compatibile con Redis e un analizzatore di traffico di rete, ognuno con test, CI e documentazione.</p>'),
  ('<p>Since 2020 I have also been building things for clients directly: Telegram bots and automation scripts for small businesses &mdash; for example a bot that schedules and tracks plant watering at a warehouse &mdash; and a website for a client.</p>',
   '<p>С 2020 года я также работаю напрямую с клиентами: Telegram-боты и скрипты автоматизации для малого бизнеса &mdash; например, бот, который планирует и отслеживает полив растений на складе, &mdash; и сайт для одного клиента.</p>',
   '<p>Dal 2020 lavoro anche direttamente per clienti: bot Telegram e script di automazione per piccole imprese &mdash; per esempio un bot che pianifica e controlla l&rsquo;irrigazione delle piante in un magazzino &mdash; e un sito web per un cliente.</p>'),
  ('<p>I studied in two countries: informatics and telecommunications at ITIS &ldquo;Galileo Galilei&rdquo; in Livorno, Italy, and a diploma in software development in Kyiv (2025). Now I study software engineering at Chernihiv Polytechnic. Alongside that I completed Cisco networking courses and the Genius.Space frontend and full-stack track. I also worked in delivery and hospitality while studying, which taught me to be reliable and calm when things get busy.</p>',
   '<p>Я учился в двух странах: информатика и телекоммуникации в ITIS &laquo;Galileo Galilei&raquo; в Ливорно (Италия) и диплом по разработке ПО в Киеве (2025). Сейчас изучаю программную инженерию в Черниговской политехнике. Параллельно прошёл сетевые курсы Cisco и программу Genius.Space по фронтенду и full-stack. Во время учёбы работал в доставке и общепите &mdash; это научило меня быть надёжным и спокойным, когда всё горит.</p>',
   '<p>Ho studiato in due paesi: informatica e telecomunicazioni all&rsquo;ITIS &laquo;Galileo Galilei&raquo; di Livorno e un diploma in sviluppo software a Kyiv (2025). Ora studio ingegneria del software al Politecnico di Chernihiv. Nel frattempo ho completato i corsi di networking Cisco e il percorso frontend e full-stack di Genius.Space. Durante gli studi ho lavorato anche nelle consegne e nella ristorazione, e questo mi ha insegnato a restare affidabile e calmo quando c&rsquo;è tanto da fare.</p>'),

  # services
  ('<dt>telegram bots</dt><dd>aiogram &mdash; reminders, notifications, orders, admin panels, several languages</dd>',
   '<dt>telegram-боты</dt><dd>aiogram &mdash; напоминания, уведомления, заказы, админ-панели, несколько языков</dd>',
   '<dt>bot telegram</dt><dd>aiogram &mdash; promemoria, notifiche, ordini, pannelli di amministrazione, più lingue</dd>'),
  ('<dt>automation</dt><dd>scripts that take manual work off your hands: reports, scheduled tasks, data processing</dd>',
   '<dt>автоматизация</dt><dd>скрипты, которые снимают с вас ручную работу: отчёты, задачи по расписанию, обработка данных</dd>',
   '<dt>automazione</dt><dd>script che ti tolgono il lavoro manuale: report, attività pianificate, elaborazione dati</dd>'),
  ('<dt>backends</dt><dd>rest apis with fastapi, postgresql, redis, docker</dd>',
   '<dt>бэкенды</dt><dd>rest api на fastapi, postgresql, redis, docker</dd>',
   '<dt>backend</dt><dd>api rest con fastapi, postgresql, redis, docker</dd>'),
  ('<dt>frontends</dt><dd>react / typescript apps and responsive websites</dd>',
   '<dt>фронтенды</dt><dd>приложения на react / typescript и адаптивные сайты</dd>',
   '<dt>frontend</dt><dd>app react / typescript e siti responsive</dd>'),
  ('I write clean, tested code and explain what I did in plain words. Send me your task &mdash; I&rsquo;ll tell you honestly how I would solve it and how long it takes:',
   'Пишу чистый код с тестами и объясняю, что сделал, простыми словами. Пришлите задачу &mdash; честно скажу, как бы я её решил и сколько это займёт:',
   'Scrivo codice pulito e testato e spiego quello che ho fatto con parole semplici. Mandami il tuo progetto &mdash; ti dirò onestamente come lo risolverei e quanto tempo serve:'),

  # projects (names stay as they are: the terminal and previews use them as keys)
  ('reminder bot with a calendar date picker, snooze, repeats, shared reminders and four languages',
   'бот-напоминалка: выбор даты в календаре, отложить, повторы, общие напоминания, четыре языка',
   'bot di promemoria con calendario per la data, posticipo, ripetizioni, promemoria condivisi e quattro lingue'),
  ('finds attacks in pcap/pcapng captures: port scans, ARP spoofing, DNS tunnels, beaconing, clear-text passwords<small>python &middot; own parsers',
   'находит атаки в дампах pcap/pcapng: сканирование портов, ARP-спуфинг, DNS-туннели, beaconing, пароли открытым текстом<small>python &middot; свои парсеры',
   'trova attacchi nelle catture pcap/pcapng: scansioni di porte, ARP spoofing, tunnel DNS, beaconing, password in chiaro<small>python &middot; parser propri'),
  ('self-hosted security monitoring: log agent &rarr; detection rules &rarr; alerts dashboard',
   'self-hosted мониторинг безопасности: агент логов &rarr; правила обнаружения &rarr; панель алертов',
   'monitoraggio della sicurezza self-hosted: agente dei log &rarr; regole di rilevamento &rarr; dashboard degli alert'),
  ('a redis-compatible server: works with redis-cli and redis-py, ttl expiry, append-only persistence',
   'сервер, совместимый с redis: работает с redis-cli и redis-py, истечение по ttl, append-only хранение',
   'un server compatibile con redis: funziona con redis-cli e redis-py, scadenza ttl, persistenza append-only'),
  ('a dns resolver from scratch that walks root &rarr; tld &rarr; domain and shows every hop',
   'dns-резолвер с нуля: проходит root &rarr; tld &rarr; домен и показывает каждый шаг',
   'un resolver dns scritto da zero che percorre root &rarr; tld &rarr; dominio e mostra ogni passaggio'),
  ('browser extension that shows where a link really goes: homoglyphs, look-alike domains, lying link text',
   'расширение для браузера, которое показывает, куда на самом деле ведёт ссылка: гомоглифы, похожие домены, обманчивый текст ссылки',
   'estensione del browser che mostra dove porta davvero un link: omoglifi, domini sosia, testo del link ingannevole'),
  ('a game: write firewall rules that let users in and keep attackers out, 8 levels<small>typescript &middot; canvas &middot; iptables-like rule language',
   'игра: пиши правила файрвола, чтобы пропускать пользователей и не пускать атакующих, 8 уровней<small>typescript &middot; canvas &middot; язык правил в стиле iptables',
   'un gioco: scrivi regole del firewall che fanno entrare gli utenti e tengono fuori gli attaccanti, 8 livelli<small>typescript &middot; canvas &middot; linguaggio di regole simile a iptables'),
  ('60-second subnetting game that explains every mistake bit by bit<small>typescript &middot; ipv4 maths',
   'игра на 60 секунд по разбиению на подсети, разбирает каждую ошибку бит за битом<small>typescript &middot; математика ipv4',
   'gioco di subnetting da 60 secondi che spiega ogni errore bit per bit<small>typescript &middot; matematica ipv4'),
  ('<p class="sub"># earlier work</p>', '<p class="sub"># ранние работы</p>', '<p class="sub"># lavori precedenti</p>'),
  ('jwt auth, refresh-token rotation, roles, audit trail', 'jwt-авторизация, ротация refresh-токенов, роли, журнал аудита', 'autenticazione jwt, rotazione dei refresh token, ruoli, audit trail'),
  ('ssh/auth log analysis with explainable alerts', 'анализ логов ssh/auth с понятными алертами', 'analisi dei log ssh/auth con alert spiegabili'),
  ('uptime, latency and security-header checks', 'проверка доступности, задержек и заголовков безопасности', 'controlli di uptime, latenza e header di sicurezza'),
  ('<span class="desc">ipv4 subnet calculator</span>', '<span class="desc">калькулятор подсетей ipv4</span>', '<span class="desc">calcolatore di sottoreti ipv4</span>'),
  ('job-application tracker, installable pwa', 'трекер откликов на вакансии, устанавливаемое pwa', 'tracker delle candidature, pwa installabile'),
  ('inventory of it devices, react + typescript', 'учёт it-оборудования, react + typescript', 'inventario dei dispositivi it, react + typescript'),
  ('forecast dashboard on open-meteo', 'панель прогноза погоды на open-meteo', 'dashboard meteo su open-meteo'),

  # stack
  ('<dt>languages</dt><dd>python', '<dt>языки</dt><dd>python', '<dt>linguaggi</dt><dd>python'),
  ('<dt>bots</dt><dd>aiogram, telegram bot api, inline keyboards, scheduled jobs, automation scripts</dd>',
   '<dt>боты</dt><dd>aiogram, telegram bot api, inline-клавиатуры, задачи по расписанию, скрипты автоматизации</dd>',
   '<dt>bot</dt><dd>aiogram, telegram bot api, tastiere inline, job pianificati, script di automazione</dd>'),
  ('<dt>data</dt>', '<dt>данные</dt>', '<dt>dati</dt>'),
  ('<dt>network</dt><dd>tcp/ip, dns, tls handshakes, subnetting, sockets, pcap</dd>',
   '<dt>сети</dt><dd>tcp/ip, dns, tls-рукопожатия, подсети, сокеты, pcap</dd>',
   '<dt>reti</dt><dd>tcp/ip, dns, handshake tls, subnetting, socket, pcap</dd>'),
  ('<dt>security</dt><dd>log analysis, detection rules, mitre att&amp;ck, auth &amp; password hashing, xss/csp</dd>',
   '<dt>безопасность</dt><dd>анализ логов, правила обнаружения, mitre att&amp;ck, авторизация и хеширование паролей, xss/csp</dd>',
   '<dt>sicurezza</dt><dd>analisi dei log, regole di rilevamento, mitre att&amp;ck, autenticazione e hashing delle password, xss/csp</dd>'),
  ('<dt>frontend</dt><dd>react, typescript, vite, html/css, responsive layout, canvas, chrome extensions</dd>',
   '<dt>фронтенд</dt><dd>react, typescript, vite, html/css, адаптивная вёрстка, canvas, расширения chrome</dd>',
   '<dt>frontend</dt><dd>react, typescript, vite, html/css, layout responsive, canvas, estensioni chrome</dd>'),
  ('<dt>tooling</dt>', '<dt>инструменты</dt>', '<dt>strumenti</dt>'),

  # log
  ('<time datetime="2026-08">2026-08 &rarr; now</time><span>software engineering (f2 / 121) &middot; chernihiv polytechnic national university</span>',
   '<time datetime="2026-08">2026-08 &rarr; сейчас</time><span>инженерия программного обеспечения (f2 / 121) &middot; национальный университет &laquo;черниговская политехника&raquo;</span>',
   '<time datetime="2026-08">2026-08 &rarr; oggi</time><span>ingegneria del software (f2 / 121) &middot; università nazionale politecnico di chernihiv</span>'),
  ('<span>shipped pcaplens, minidis', '<span>выпустил pcaplens, minidis', '<span>pubblicati pcaplens, minidis'),
  ('<span>diploma in software development &middot; kyiv college of telecommunications and it</span>',
   '<span>диплом по разработке программного обеспечения &middot; киевский колледж телекоммуникаций и it</span>',
   '<span>diploma in sviluppo software &middot; college di telecomunicazioni e it di kyiv</span>'),
  ('<span class="dim">courier, warehouse and restaurant jobs while studying</span>',
   '<span class="dim">курьер, склад и ресторан параллельно с учёбой</span>',
   '<span class="dim">lavori come corriere, in magazzino e al ristorante durante gli studi</span>'),
  ('<span>informatics &amp; telecommunications &middot; itis &ldquo;galileo galilei&rdquo;, livorno, italy</span>',
   '<span>информатика и телекоммуникации &middot; itis &laquo;galileo galilei&raquo;, ливорно, италия</span>',
   '<span>informatica e telecomunicazioni &middot; itis &laquo;galileo galilei&raquo;, livorno</span>'),
  ('<time datetime="2020-01">2020 &rarr; now</time><span>freelance python developer &middot; telegram bots, automation scripts and a website for direct clients</span>',
   '<time datetime="2020-01">2020 &rarr; сейчас</time><span>python-разработчик на фрилансе &middot; telegram-боты, скрипты автоматизации и сайт для прямых клиентов</span>',
   '<time datetime="2020-01">2020 &rarr; oggi</time><span>sviluppatore python freelance &middot; bot telegram, script di automazione e un sito web per clienti diretti</span>'),
  ('<p class="sub"># courses</p>', '<p class="sub"># курсы</p>', '<p class="sub"># corsi</p>'),
  ('<span>introduction to networks &middot; networking devices and initial configuration</span>',
   '<span>introduction to networks &middot; networking devices and initial configuration</span>',
   '<span>introduction to networks &middot; networking devices and initial configuration</span>'),

  # spoken languages
  ('<dt>ukrainian</dt><dd><span class="bar">██████<i>░</i></span> native</dd>',
   '<dt>украинский</dt><dd><span class="bar">██████<i>░</i></span> родной</dd>',
   '<dt>ucraino</dt><dd><span class="bar">██████<i>░</i></span> madrelingua</dd>'),
  ('<dt>russian</dt><dd><span class="bar">██████<i>░</i></span> native</dd>',
   '<dt>русский</dt><dd><span class="bar">██████<i>░</i></span> родной</dd>',
   '<dt>russo</dt><dd><span class="bar">██████<i>░</i></span> madrelingua</dd>'),
  ('<dt>belarusian</dt>', '<dt>белорусский</dt>', '<dt>bielorusso</dt>'),
  ('<dt>italian</dt>', '<dt>итальянский</dt>', '<dt>italiano</dt>'),
  ('<dt>english</dt>', '<dt>английский</dt>', '<dt>inglese</dt>'),
  ('<dt>polish</dt>', '<dt>польский</dt>', '<dt>polacco</dt>'),

  # contact
  ('<dt>mail</dt>', '<dt>почта</dt>', '<dt>email</dt>'),
  ('Davyd_Velychko_CV.pdf</a> &middot; one page, pdf</dd>', 'Davyd_Velychko_CV.pdf</a> &middot; одна страница, pdf, на английском</dd>', 'Davyd_Velychko_CV.pdf</a> &middot; una pagina, pdf, in inglese</dd>'),
  ('<dt>cv</dt><dd><a href="/Davyd_Velychko_CV.pdf" download>Davyd', '<dt>резюме</dt><dd><a href="/Davyd_Velychko_CV.pdf" download>Davyd', '<dt>cv</dt><dd><a href="/Davyd_Velychko_CV.pdf" download>Davyd'),
  ('Write about anything: a role, a freelance task, a project, a bug you think I&rsquo;d enjoy.',
   'Пишите о чём угодно: вакансия, фриланс-задача, проект, баг, который мне наверняка понравится.',
   'Scrivimi per qualsiasi cosa: un ruolo, un lavoro freelance, un progetto, un bug che pensi mi piacerebbe.'),

  # terminal + footer
  ('the terminal needs javascript. everything above works without it.', 'терминалу нужен javascript. всё остальное работает без него.', 'il terminale richiede javascript. tutto il resto funziona anche senza.'),
  ('type <span class="acc">help</span>', 'набери <span class="acc">help</span>', 'scrivi <span class="acc">help</span>'),
  ('aria-label="terminal command"', 'aria-label="команда терминала"', 'aria-label="comando del terminale"'),
  ('<p>0 trackers &middot; 0 cookies &middot; 0 external requests &middot; works with javascript disabled</p>',
   '<p>0 трекеров &middot; 0 cookies &middot; 0 внешних запросов &middot; работает с отключённым javascript</p>',
   '<p>0 tracker &middot; 0 cookie &middot; 0 richieste esterne &middot; funziona con javascript disattivato</p>'),
  ('<p>plain html, css and a little javascript &middot; no frameworks &middot; &copy; 2026 davyd velychko</p>',
   '<p>чистый html, css и немного javascript &middot; без фреймворков &middot; &copy; 2026 давыд величко</p>',
   '<p>html, css e un po&rsquo; di javascript &middot; nessun framework &middot; &copy; 2026 davyd velychko</p>'),
]

for lang, col in (("ru", 1), ("it", 2)):
    out = en
    for row in T:
        src, dst = row[0], row[col]
        n = row[3] if len(row) > 3 else 1
        if out.count(src) != n:
            sys.exit(f"{lang}: expected {n}x, found {out.count(src)}x: {src[:70]}")
        out = out.replace(src, dst)
    (root / lang).mkdir(exist_ok=True)
    (root / lang / "index.html").write_text(out, encoding="utf-8")
    print(lang, "ok")
