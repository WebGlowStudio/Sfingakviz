import json, re
BASE="https://webglowstudio.github.io/Sfingakviz/"
TITLE="Pab kviz Niš | Sfinga Kviz"
DESC="Sfinga Kviz je pab kviz u Nišu, u klubu The Hub pub&club. Ponedeljkom i sredom u 20:30. Pogledajte raspored, pravila i prijavite svoj tim online."
EVENTS=[
 ("e1","2026-12-09","Sreda","9. decembar","Muzički kviz","Pitanja iz muzike za ekipe koje znaju svaki refren."),
 ("e2","2026-12-14","Ponedeljak","14. decembar","Sfingalica kviz","Večer u znaku Sfinge, za ekipe koje vole malo drugačija pitanja."),
 ("e3","2026-12-16","Sreda","16. decembar","Friends kviz","Pitanja o omiljenoj seriji, za prave fanove."),
 ("e4","2026-12-21","Ponedeljak","21. decembar","Mix kviz","Raznovrsne teme, od svega po malo."),
 ("e5","2026-12-23","Sreda","23. decembar","Muzički kviz","Muzička večer uoči praznika."),
 ("e6","2026-12-28","Ponedeljak","28. decembar","Novogodišnji specijal","Praznični kviz za kraj godine."),
]
FAQ=[
 ("Kako da prijavim ekipu?","Ekipe se prijavljuju unapred. Popunite formu na sajtu ili pošaljite poruku na Instagramu, a mi potvrđujemo mesto za vašu ekipu."),
 ("Kada i gde se održava kviz?","Kvizovi se održavaju ponedeljkom i sredom sa početkom u 20:30, u klubu The Hub pub&club u Nišu."),
 ("Koliko članova ima ekipa?","Broj članova ekipe dogovara se pri prijavi, tako da možete da dođete sa drugarima, kolegama ili porodicom."),
 ("Da li moram da znam sve odgovore?","Ne. Kviz je pre svega dobra zabava, a ekipa sa različitim interesovanjima uvek ima prednost."),
 ("Kako da saznam više o učešću?","Za sve detalje oko učešća pišite nam u poruci na Instagramu, rado odgovaramo."),
]
def ev_ld():
    out=[]
    for id,iso,day,dl,name,desc in EVENTS:
        out.append({"@type":"Event","name":f"{name} u Nišu","startDate":f"{iso}T20:30:00+01:00","eventStatus":"https://schema.org/EventScheduled","eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode","description":desc,"image":BASE+"img/og.jpg","location":{"@type":"Place","name":"The Hub pub&club","address":{"@type":"PostalAddress","streetAddress":"Generala Tranijea 1","addressLocality":"Niš","addressCountry":"RS"}},"organizer":{"@id":BASE+"#org"}})
    return out
ld={"@context":"https://schema.org","@graph":[
 {"@type":"Organization","@id":BASE+"#org","name":"Sfinga Kviz","url":BASE,"logo":BASE+"favicon.svg","description":"Pab kviz u Nišu, svakog ponedeljka i srede u 20:30.","sameAs":["https://instagram.com/sfinga_quiz"],"areaServed":{"@type":"City","name":"Niš"}},
 {"@type":"WebSite","@id":BASE+"#site","url":BASE,"name":"Sfinga Kviz","inLanguage":"sr-Latn","publisher":{"@id":BASE+"#org"}},
 *ev_ld(),
 {"@type":"FAQPage","@id":BASE+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
]}
ld_json=json.dumps(ld,ensure_ascii=False,indent=2)

events_html="\n".join(f'''          <li class="event reveal" data-id="{id}" data-start="{iso}T20:30:00+01:00" data-date-label="{day}, {dl}" data-name="{name}">
            <div class="event-date"><span class="event-day">{dl.split('.')[0]}.</span><span class="event-month">{dl.split(' ')[1]}</span></div>
            <div class="event-main">
              <h3>{name}</h3>
              <p>{desc}</p>
              <p class="event-meta">{day} · 20:30 · The Hub pub&amp;club, Niš</p>
            </div>
            <div class="event-side"><span class="event-badge">{"Sledeći" if i==0 else ""}</span><a class="btn btn-ghost" href="#prijava">Prijavi tim</a></div>
          </li>''' for i,(id,iso,day,dl,name,desc) in enumerate(EVENTS))
options="\n".join(f'            <option value="{id}">{day}, {dl} · {name}</option>' for id,iso,day,dl,name,desc in EVENTS)
faq_html="\n".join(f'''          <details class="faq-item reveal"{" open" if i==0 else ""}>
            <summary>{q}</summary>
            <p>{a}</p>
          </details>''' for i,(q,a) in enumerate(FAQ))

board=[("Mudre Sove",482,12),("Kafanski Znalci",471,9),("Poslednji Odgovor",455,8),("Pet Plus Jedan",447,6),("Sivi Profesori",438,5),("Brzi Prsti",421,4),("Nulti Sat",409,3),("Dobar Pokušaj",396,2)]
board_html="\n".join(f'''            <li class="board-row{" top" if i<3 else ""}"><span class="rank">{i+1}</span><span class="team">{n}</span><span class="pts">{p}<small> bod.</small></span><span class="wins">{w}<small> pob.</small></span></li>''' for i,(n,p,w) in enumerate(board))

types=[("Opšti kviz iznenađenja","Pitanja iz svih oblasti, sa po nekim iznenađenjem usput.","M12 3l2.4 5.6 6.1.5-4.6 4 1.4 6-5.3-3.2L6.7 19l1.4-6-4.6-4 6.1-.5z"),
("Muzički kviz","Pogodite numeru, izvođača i godinu. Ekipe koje pevaju u glas su u prednosti.","M9 18V6l10-2v12M9 18a3 3 0 11-6 0 3 3 0 016 0zm10-2a3 3 0 11-6 0 3 3 0 016 0z"),
("Sfingalica kviz","Naš posebni format, za ekipe koje vole da se izazovu.","M4 19c3-9 6-12 8-12s5 3 8 12M12 7V4"),
("Friends kviz","Tematska večer za fanove serije koju svi znaju napamet.","M4 7h16M4 12h16M4 17h10"),
("Mix kviz","Raznovrsne teme u jednoj večeri, od svega po malo.","M5 5h6v6H5zM13 13h6v6h-6zM13 5h6v6h-6zM5 13h6v6H5z"),
("Novogodišnji specijal","Praznično izdanje kviza za kraj godine.","M12 3v18M3 12h18M6 6l12 12M18 6L6 18")]
types_html="\n".join(f'''          <article class="type reveal">
            <svg class="type-ic" viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>
            <h3>{t}</h3>
            <p>{d}</p>
          </article>''' for t,d,p in types)

html=f'''<!DOCTYPE html>
<html lang="sr-Latn">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{TITLE}</title>
  <meta name="description" content="{DESC}">
  <meta name="robots" content="noindex, nofollow">
  <meta name="theme-color" content="#0B0B0C">
  <meta name="author" content="WebGlow Studio">
  <link rel="canonical" href="{BASE}">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Sfinga Kviz">
  <meta property="og:title" content="{TITLE}">
  <meta property="og:description" content="{DESC}">
  <meta property="og:url" content="{BASE}">
  <meta property="og:locale" content="sr_RS">
  <meta property="og:image" content="{BASE}img/og.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Sfinga Kviz, pab kviz u Nišu, u tamnom pabu sa zlatnim akcentom">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{TITLE}">
  <meta name="twitter:description" content="{DESC}">
  <meta name="twitter:image" content="{BASE}img/og.jpg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&amp;family=Playfair+Display:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="preload" as="image" href="img/hero.webp" type="image/webp" fetchpriority="high">
  <link rel="stylesheet" href="style.css">
  <script type="application/ld+json">
{ld_json}
  </script>
</head>
<body>
  <a class="skip" href="#sadrzaj">Preskoči na sadržaj</a>

  <header class="site-header">
    <div class="wrap header-in">
      <a class="brand" href="#vrh" aria-label="Sfinga Kviz, početak stranice">
        <svg class="brand-mark" viewBox="0 0 64 64" width="38" height="38" aria-hidden="true"><circle cx="32" cy="32" r="28" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M23.5 25.5c0-5.2 3.8-8.5 8.7-8.5 4.9 0 8.3 3 8.3 7.3 0 6.3-8.4 6.2-8.4 13" fill="none" stroke="currentColor" stroke-width="4.2" stroke-linecap="round"/><circle cx="32.1" cy="46.6" r="2.9" fill="currentColor"/></svg>
        <span class="brand-text">Sfinga <span>Kviz</span></span>
      </a>
      <nav id="glavni-meni" class="nav" aria-label="Glavni meni">
        <a href="#kako">Kako funkcioniše</a>
        <a href="#raspored">Raspored</a>
        <a href="#rang">Rang lista</a>
        <a href="#galerija">Galerija</a>
        <a href="#lokacija">Lokacija</a>
        <a href="#pitanja">Pitanja</a>
        <a class="btn btn-gold nav-cta" href="#prijava">Prijavi tim</a>
      </nav>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="glavni-meni" aria-label="Otvori meni"><span></span><span></span><span></span></button>
    </div>
  </header>

  <main id="sadrzaj">
    <section class="hero" id="vrh">
      <img class="hero-img" src="img/hero.webp" width="1600" height="1067" alt="Gosti za šankom i stolovima u tamnom pabu, spremni za veče kviza" fetchpriority="high" decoding="async">
      <div class="hero-shade" aria-hidden="true"></div>
      <div class="wrap hero-in">
        <p class="eyebrow">Pab kviz u Nišu · The Hub pub&amp;club</p>
        <h1>Pab kviz Niš: <span>Sfinga Kviz</span></h1>
        <p class="hero-lead">Svakog ponedeljka i srede u 20:30 okupljamo ekipe koje vole da znaju. Dovedite drugare, odgovarajte na pitanja i borite se za titulu večeri.</p>
        <div class="hero-cta">
          <a class="btn btn-gold btn-lg" href="#prijava">Prijavi tim</a>
          <a class="btn btn-line btn-lg" href="#raspored">Pogledaj raspored</a>
        </div>
        <div class="next-card">
          <span class="next-label">Sledeći kviz</span>
          <strong data-next-name>Muzički kviz</strong>
          <span class="next-when"><span data-next-date>Sreda, 9. decembar</span> · 20:30</span>
        </div>
      </div>
    </section>

    <section class="facts" aria-label="Ukratko o kvizu">
      <ul class="wrap facts-in">
        <li><strong>2 večeri</strong><span>nedeljno, ponedeljak i sreda</span></li>
        <li><strong>20:30</strong><span>početak svakog kviza</span></li>
        <li><strong>6 formata</strong><span>od muzičkog do novogodišnjeg</span></li>
        <li><strong>5.000+</strong><span>pratilaca na Instagramu</span></li>
      </ul>
    </section>

    <section class="sec" id="kako">
      <div class="wrap split">
        <div class="split-text">
          <p class="eyebrow">Kako funkcioniše</p>
          <h2 class="reveal">Jednostavno: prijavite se, dođite, pobedite</h2>
          <ol class="steps">
            <li class="reveal"><span class="step-n">01</span><div><h3>Prijavite ekipu</h3><p>Pošaljite prijavu preko forme ili porukom na Instagramu, najbolje dan ranije.</p></div></li>
            <li class="reveal"><span class="step-n">02</span><div><h3>Dođite u The Hub</h3><p>Pronađite svoj sto, naručite piće i spremite se. Kviz počinje u 20:30.</p></div></li>
            <li class="reveal"><span class="step-n">03</span><div><h3>Odgovarajte u rundama</h3><p>Voditelj postavlja pitanja, a ekipa zajedno upisuje odgovore na listić.</p></div></li>
            <li class="reveal"><span class="step-n">04</span><div><h3>Saznajte pobednika</h3><p>Na kraju večeri se sabiraju poeni i proglašava se ekipa večeri.</p></div></li>
          </ol>
        </div>
        <figure class="frame frame-tall reveal">
          <img src="img/pen.webp" width="1600" height="1201" loading="lazy" decoding="async" alt="Naliv-pero na beležnici na drvenom stolu, spremno za upisivanje odgovora">
          <figcaption>Odgovori se upisuju na listić, uz olovku i dobar tajming.</figcaption>
        </figure>
      </div>
      <div class="wrap rules reveal">
        <h3>Pravila u kratkim crtama</h3>
        <ul>
          <li>Ekipa se prijavljuje unapred, a mesto potvrđujemo porukom.</li>
          <li>Tokom runde se odgovara samo svojim znanjem, bez telefona.</li>
          <li>Pobeđuje ekipa sa najviše poena, a za nerešeno sledi dodatno pitanje.</li>
          <li>Odluka voditelja je konačna, a atmosfera uvek fer i prijateljska.</li>
        </ul>
        <p class="note">Ovo je primer teksta pravila. U pravoj verziji ubacujemo vaša tačna pravila.</p>
      </div>
    </section>

    <section class="sec sec-alt" id="formati">
      <div class="wrap">
        <p class="eyebrow">Vrste kvizova</p>
        <h2 class="reveal">Svaka večer ima svoju temu</h2>
        <div class="types">
{types_html}
        </div>
      </div>
    </section>

    <section class="sec" id="raspored">
      <div class="wrap">
        <p class="eyebrow">Raspored</p>
        <h2 class="reveal">Predstojeći kvizovi</h2>
        <p class="sec-lead reveal">Svaki ponedeljak i sredu, od 20:30, u The Hub pub&amp;club.</p>
        <ul class="events">
{events_html}
        </ul>
      </div>
    </section>

    <section class="sec sec-alt" id="prijava">
      <div class="wrap signup">
        <div class="signup-text">
          <p class="eyebrow">Prijava tima</p>
          <h2 class="reveal">Prijavite ekipu za sledeći kviz</h2>
          <p class="sec-lead reveal">Unesite podatke o ekipi i izaberite večer. Prijava traje manje od minuta.</p>
          <p class="signup-or reveal">Više volite poruku? <a class="link-gold" href="https://instagram.com/sfinga_quiz" target="_blank" rel="noopener">Prijavite tim u DM-u na Instagramu</a>.</p>
        </div>
        <div class="card reveal">
          <form id="prijava-forma" novalidate>
            <div class="field">
              <label for="ekipa">Naziv ekipe</label>
              <input id="ekipa" name="ekipa" type="text" autocomplete="off" placeholder="npr. Mudre Sove" required>
            </div>
            <div class="field-row">
              <div class="field">
                <label for="kapiten">Ime kapitena</label>
                <input id="kapiten" name="kapiten" type="text" autocomplete="name" placeholder="Ime i prezime" required>
              </div>
              <div class="field">
                <label for="clanovi">Broj članova</label>
                <select id="clanovi" name="clanovi" required>
                  <option value="" disabled selected>Izaberite</option>
                  <option>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7 ili više</option>
                </select>
              </div>
            </div>
            <div class="field">
              <label for="kviz">Večer kviza</label>
              <select id="kviz" name="kviz" required>
{options}
              </select>
            </div>
            <div class="field">
              <label for="kontakt">Instagram ili kontakt kapitena</label>
              <input id="kontakt" name="kontakt" type="text" autocomplete="off" placeholder="@vasprofil" required>
            </div>
            <button class="btn btn-gold btn-lg btn-block" type="submit">Prijavi tim</button>
            <p class="note">Demo forma. U pravoj verziji prijave stižu direktno vama.</p>
          </form>
          <div id="prijava-ok" class="ok" tabindex="-1" hidden>
            <svg viewBox="0 0 48 48" width="52" height="52" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="24" r="21"/><path d="M15 25l6 6 12-14"/></svg>
            <h3>Ekipa <span data-team></span> je prijavljena</h3>
            <p>Hvala! Potvrdu mesta dobijate porukom. Ovo je demo, pa se prijava ne šalje nikuda.</p>
            <button class="btn btn-line" type="button" id="prijava-nova">Prijavi još jednu ekipu</button>
          </div>
        </div>
      </div>
    </section>

    <section class="sec" id="rang">
      <div class="wrap board-wrap">
        <div class="board-text">
          <p class="eyebrow">Rang lista</p>
          <h2 class="reveal">Zid slavnih</h2>
          <p class="sec-lead reveal">Ekipe sa najviše poena kroz sezonu. Pogledajte ko je trenutno na vrhu i ko ga juri.</p>
          <figure class="frame frame-portrait reveal">
            <img src="img/trophy.webp" width="1000" height="1250" loading="lazy" decoding="async" alt="Zlatni pehar na crnom postolju, simbol pobednika večeri">
          </figure>
        </div>
        <div class="board reveal">
          <div class="board-head"><span>Sezona</span><span class="tag">Primer podataka</span></div>
          <ol class="board-list">
{board_html}
          </ol>
          <p class="note">Imena ekipa i rezultati su izmišljeni. U pravoj verziji ovde stoje vaši stvarni rezultati.</p>
        </div>
      </div>
    </section>

    <section class="sec sec-alt" id="galerija">
      <div class="wrap">
        <p class="eyebrow">Galerija</p>
        <h2 class="reveal">Atmosfera večeri</h2>
        <div class="gallery">
          <figure class="g g-a reveal"><img src="img/hero.webp" width="1600" height="1067" loading="lazy" decoding="async" alt="Šank sa točenim pivom i gosti u tamnom pabu"><figcaption>Šank i prva runda</figcaption></figure>
          <figure class="g g-b reveal"><img src="img/vinyl.webp" width="1400" height="930" loading="lazy" decoding="async" alt="Niz starih ploča sa slušalicama, za muzički kviz"><figcaption>Muzički kviz</figcaption></figure>
          <figure class="g g-c reveal"><img src="img/table.webp" width="1400" height="933" loading="lazy" decoding="async" alt="Čaša piva i tanjir grickalica na drvenom stolu"><figcaption>Sto, ekipa i grickalice</figcaption></figure>
          <figure class="g g-d reveal"><img src="img/bar.webp" width="780" height="520" loading="lazy" decoding="async" alt="Točena piva i pivske slavine na šanku u pabu"><figcaption>Šank i točeno pivo</figcaption></figure>
        </div>
        <p class="note center">Fotografije su ilustrativne (Unsplash). U pravoj verziji ubacujemo vaše slike sa kvizova.</p>
      </div>
    </section>

    <section class="sec" id="lokacija">
      <div class="wrap loc">
        <div class="loc-text">
          <p class="eyebrow">Lokacija</p>
          <h2 class="reveal">The Hub pub&amp;club, Niš</h2>
          <p class="sec-lead reveal">Kvizovi se održavaju u klubu The Hub, u Ulici generala Tranijea 1, u Nišu.</p>
          <ul class="loc-list reveal">
            <li><span>Kada</span><strong>Ponedeljkom i sredom, 20:30</strong></li>
            <li><span>Gde</span><strong>Generala Tranijea 1, Niš</strong></li>
            <li><span>Prijave</span><strong>Unapred, putem sajta ili Instagrama</strong></li>
          </ul>
          <a class="btn btn-line" href="https://www.google.com/maps/search/?api=1&amp;query=The+Hub+pub%26club+Generala+Tranijea+1+Ni%C5%A1" target="_blank" rel="noopener">Otvori na mapi</a>
        </div>
        <div class="map reveal">
          <iframe title="Mapa: The Hub pub&amp;club, Niš" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=The+Hub+pub%26club+Generala+Tranijea+1+Ni%C5%A1&amp;output=embed"></iframe>
        </div>
      </div>
    </section>

    <section class="sec sec-alt" id="pitanja">
      <div class="wrap faq">
        <p class="eyebrow">Česta pitanja</p>
        <h2 class="reveal">Sve što vas zanima</h2>
        <div class="faq-list">
{faq_html}
        </div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap cta-in">
        <h2>Spremni za sledeću večer?</h2>
        <p>Okupite ekipu i rezervišite mesto na vreme.</p>
        <a class="btn btn-gold btn-lg" href="#prijava">Prijavi tim</a>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap foot-in">
      <div class="foot-brand">
        <strong>Sfinga Kviz</strong>
        <span>Pab kviz u Nišu · The Hub pub&amp;club</span>
      </div>
      <a class="link-gold" href="https://instagram.com/sfinga_quiz" target="_blank" rel="noopener">Instagram @sfinga_quiz</a>
      <p class="credit">Demo: <a href="https://webglowstudio.github.io/Webglowstudioportfolio/" target="_blank" rel="noopener">WebGlow Studio</a></p>
    </div>
  </footer>

  <a class="dm-fab" href="https://instagram.com/sfinga_quiz" target="_blank" rel="noopener" aria-label="Prijavi tim u DM na Instagramu">
    <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.4" cy="6.6" r=".8" fill="currentColor"/></svg>
    <span>Prijavi tim u DM</span>
  </a>

  <script src="site.js" defer></script>
</body>
</html>
'''
open('index.html','w').write(html)
print(len(TITLE),len(DESC))
