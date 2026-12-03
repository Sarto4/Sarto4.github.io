#!/usr/bin/env python3
"""Builds index.html (EN) and it/index.html (IT) from one source. Run: python3 build.py"""
import json
L = {}
L["en"] = dict(
 lang="en", title="Hub Studenti: the school hub for students and schools",
 desc="Class calendar, vending machine prices and availability, assembly requests, ideas and polls in one fast web app. Open source, EU-hosted, built with students.",
 nav=[("demo","Try it"),("modules","Modules"),("schools","For schools"),("feedback","Feedback"),("faq","FAQ")],
 skip="Skip to content", pilot="Request a pilot", try_="Try the demo",
 eyebrow="School platform · Open source", h1="School life in one place students actually use.",
 lead="Class calendar, vending machine prices and availability, assembly requests and student ideas, in one fast web app that works on any phone and needs no app store.",
 status="Status: pilot preparation. First stable release planned before May 2027. Nothing here describes a live school deployment yet.",
 stats=[("4","modules, one login"),("2","languages: Italian, English"),("0","trackers or ads"),("AGPL-3.0","open source licence")],
 demo_h="Try it, right here", demo_s="This is a small working copy of three modules with sample data. Nothing you do here is sent anywhere.",
 tabs=[("cal","Calendar"),("vend","Vending machines"),("ass","Class assembly")], sample="Sample data",
 cal=dict(today="Today", month="Month", agenda="Agenda", all="All", none="Nothing scheduled", pick="Select a day to see its entries.", more="more",
   types={"test":"Test","oral":"Oral exam","hw":"Homework","event":"Event","asm":"Assembly"}, next="Next 14 days"),
 cal_events=[(2,"test","Maths test","5INFC"),(3,"hw","Operating systems report","5INFC"),(5,"oral","History oral exam","5INFC"),(6,"event","Sports day","School"),(9,"test","English test","2CSAS"),(12,"asm","Class assembly","5INFC"),(13,"hw","Lab worksheet","2CSAS"),(16,"event","Open day","School"),(19,"oral","Italian oral exam","2CSAS"),(22,"test","Physics test","5INFC"),(25,"event","Book exchange","School")],
 vend=dict(search="Search products", all="All", cats={"drink":"Drinks","snack":"Snacks","hot":"Hot"}, st={"ok":"Available","low":"Running low","out":"Sold out"},
   rep="Report as sold out", rep_done="Reported just now", ago="min ago", empty="No product matches.", note="Availability is reported by students and shown with the time of the last report.",
   machines={"a":"Atrium machine","b":"Second floor machine"}),
 vend_items=[("a","Water 50cl","drink",50,"ok",12),("a","Orange juice","drink",120,"low",34),("a","Crackers","snack",80,"ok",12),("a","Chocolate bar","snack",100,"out",55),("b","Espresso","hot",50,"ok",8),("b","Tea","hot",60,"ok",8),("b","Iced tea","drink",110,"ok",21),("b","Biscuits","snack",90,"low",40)],
 ass=dict(h="Request an assembly", date="Date", hours="Duration", topic="Agenda", topic_ph="What will the class discuss?", h1="1 hour", h2="2 hours", h3="3 hours", run="Check my request",
   rules="This school's rules", r_notice="Request at least 5 days ahead", r_hours="Maximum 2 hours", r_topic="Agenda of at least 10 characters", r_month="One request per class per month",
   ok="Request ready to send", okp="It would go to your class representative and the school staff for approval.", ko="Not valid yet", kop="Fix the items marked below and check again.", met="Met", notmet="Not met"),
 mod_h="Four modules, switched on per school", mod_s="Each school gets only what it uses. Everything is isolated from other schools.",
 mods=[("Calendar","Tests, homework, events and assemblies in month, week, day and agenda views. Import your register's file, subscribe from Google Calendar. No register credentials are ever requested.","calendar"),
   ("Vending machines","Products, prices and student-reported availability with the time of each report.","vending"),
   ("Class assemblies","Requests that follow the school's rules, with a clear status for each one.","assemblies"),
   ("Bar and hall pre-orders","For schools with a hall and bar, such as hospitality institutes. Off by default, enabled by us after the school asks by email.","bar")],
 gal="In the app, on a phone", also="Also included", also_l=["Ideas with support threshold","Polls","Notes with photos","Book exchange","Follow bell and e-mail digests","Installable on phones"],
 sch_h="For schools", sch_s="Setting up takes minutes. Choose the modules and we prepare your request.",
 steps=[("Get in touch","The school writes to us. We agree on a short pilot and a coordinator."),("We create the school","One invite code for students. Optional modules are switched on on request."),("Students join","Registration with the school code. Representatives publish events and announcements.")],
 cfg=dict(h="Plan your pilot", school="School name", city="City", students="Approximate number of students", mods="Modules", bar_note="Needs a hall and bar. We enable it after your request.", msg="Message preview", mail="Open in e-mail app", copy="Copy text", copied="Copied",
   subject="Pilot request", hello="Hello,", body="we would like to start a pilot of Hub Studenti.", l_school="School", l_city="City", l_students="Students", l_mods="Modules", thanks="Thank you."),
 mod_names={"calendar":"Calendar","vending":"Vending machines","assemblies":"Class assemblies","bar":"Bar and hall pre-orders"},
 fb_h="Tell us what you think", fb_s="Students, teachers and staff: your feedback decides what we build next. Takes two minutes.",
 sv=dict(h="Take the survey", p="Scan the code with your phone or open the link.", open="Open the survey", alt="QR code that opens the survey"),
 fb=dict(h="Send a message", cat="Type", cats=[("idea","Idea"),("problem","Problem"),("question","Question"),("other","Other")], msg="Your message", ph="What should we know?", who="Contact (optional)", who_ph="E-mail, only if you want a reply",
   priv="Please do not write health data or other sensitive personal information.", mail="Send by e-mail", issue="Open as GitHub issue", need="Write a message first.", subject="Feedback"),
 faq_h="Questions", faqs=[("Does it replace the electronic register?","No. It never asks for register credentials. The calendar can import a calendar file exported from the register, and you can subscribe from Google Calendar."),
   ("Who can see my data?","Students see only their own school. Contact data is not shown to other students. There are no ads and no trackers."),
   ("Is it free?","The code is open source under AGPL-3.0. The pilot is free for schools; pricing after the pilot is not decided yet."),
   ("What about under-18 students?","The product is designed with minors in mind: consent at registration, minimal data, account deletion. Legal documents are drafts until reviewed."),
   ("Where is it hosted?","Designed for EU hosting. It also runs on a school's own server on Linux, Windows or macOS.")],
 cta_h="Bring Hub Studenti to your school", cta_p="Plan the pilot above or write to us directly.", cta_b="Email us",
 foot="Student-led project, ISISS Valle Seriana.", src="Source code", top="Back to top", theme="Switch theme", other_lang="Italiano",
 imgalt=dict(board="Hub Studenti home screen", cal="Calendar", vend="Vending machines", ass="Class assemblies", phone="Calendar on a phone"))
L["it"] = dict(
 lang="it", title="Hub Studenti: la piattaforma per studenti e scuole",
 desc="Calendario di classe, prezzi e disponibilità delle macchinette, richieste di assemblea, idee e sondaggi in una web app veloce. Open source, hosting in UE, nata con gli studenti.",
 nav=[("demo","Provala"),("modules","Moduli"),("schools","Per le scuole"),("feedback","Feedback"),("faq","FAQ")],
 skip="Vai al contenuto", pilot="Richiedi un pilota", try_="Prova la demo",
 eyebrow="Piattaforma scolastica · Open source", h1="La vita scolastica in un unico posto, che gli studenti usano davvero.",
 lead="Calendario di classe, prezzi e disponibilità delle macchinette, richieste di assemblea e idee degli studenti in una web app veloce che funziona su ogni telefono, senza store.",
 status="Stato: preparazione del pilota. Prima versione stabile prevista entro maggio 2027. Qui non è descritta alcuna installazione già attiva in una scuola.",
 stats=[("4","moduli, un solo accesso"),("2","lingue: italiano, inglese"),("0","tracker o pubblicità"),("AGPL-3.0","licenza open source")],
 demo_h="Provala qui, subito", demo_s="Una piccola copia funzionante di tre moduli con dati di esempio. Niente di ciò che fai qui viene inviato.",
 tabs=[("cal","Calendario"),("vend","Macchinette"),("ass","Assemblea di classe")], sample="Dati di esempio",
 cal=dict(today="Oggi", month="Mese", agenda="Agenda", all="Tutti", none="Nessuna voce", pick="Seleziona un giorno per vederne le voci.", more="altre",
   types={"test":"Verifica","oral":"Interrogazione","hw":"Compito","event":"Evento","asm":"Assemblea"}, next="Prossimi 14 giorni"),
 cal_events=[(2,"test","Verifica di matematica","5INFC"),(3,"hw","Relazione sui sistemi operativi","5INFC"),(5,"oral","Interrogazione di storia","5INFC"),(6,"event","Giornata dello sport","Scuola"),(9,"test","Verifica di inglese","2CSAS"),(12,"asm","Assemblea di classe","5INFC"),(13,"hw","Scheda di laboratorio","2CSAS"),(16,"event","Open day","Scuola"),(19,"oral","Interrogazione di italiano","2CSAS"),(22,"test","Verifica di fisica","5INFC"),(25,"event","Scambio libri","Scuola")],
 vend=dict(search="Cerca prodotti", all="Tutti", cats={"drink":"Bevande","snack":"Snack","hot":"Caldi"}, st={"ok":"Disponibile","low":"In esaurimento","out":"Esaurito"},
   rep="Segnala come esaurito", rep_done="Segnalato adesso", ago="min fa", empty="Nessun prodotto corrisponde.", note="La disponibilità è segnalata dagli studenti e mostra l'ora dell'ultima segnalazione.",
   machines={"a":"Macchinetta atrio","b":"Macchinetta primo piano"}),
 vend_items=[("a","Acqua 50cl","drink",50,"ok",12),("a","Succo all'arancia","drink",120,"low",34),("a","Crackers","snack",80,"ok",12),("a","Barretta al cioccolato","snack",100,"out",55),("b","Caffè","hot",50,"ok",8),("b","Tè","hot",60,"ok",8),("b","Tè freddo","drink",110,"ok",21),("b","Biscotti","snack",90,"low",40)],
 ass=dict(h="Richiedi un'assemblea", date="Data", hours="Durata", topic="Ordine del giorno", topic_ph="Di cosa discuterà la classe?", h1="1 ora", h2="2 ore", h3="3 ore", run="Controlla la richiesta",
   rules="Regole di questa scuola", r_notice="Richiesta con almeno 5 giorni di anticipo", r_hours="Massimo 2 ore", r_topic="Ordine del giorno di almeno 10 caratteri", r_month="Una richiesta al mese per classe",
   ok="Richiesta pronta da inviare", okp="Andrebbe al rappresentante di classe e al personale della scuola per l'approvazione.", ko="Non ancora valida", kop="Correggi le voci segnate qui sotto e ricontrolla.", met="Rispettata", notmet="Non rispettata"),
 mod_h="Quattro moduli, attivati per scuola", mod_s="Ogni scuola ha solo ciò che usa. Tutto è separato dalle altre scuole.",
 mods=[("Calendario","Verifiche, compiti, eventi e assemblee in vista mese, settimana, giorno e agenda. Importi il file del registro, ti iscrivi da Google Calendar. Non vengono mai chieste le credenziali del registro.","calendar"),
   ("Macchinette","Prodotti, prezzi e disponibilità segnalata dagli studenti, con l'ora di ogni segnalazione.","vending"),
   ("Assemblee di classe","Richieste che seguono le regole della scuola, con uno stato chiaro per ciascuna.","assemblies"),
   ("Prenotazioni bar e sala","Per le scuole con sala e bar, come gli istituti alberghieri. Disattivato di default, lo attiviamo noi dopo la richiesta via e-mail della scuola.","bar")],
 gal="Nell'app, sul telefono", also="Incluso", also_l=["Idee con soglia di sostegno","Sondaggi","Appunti con foto","Scambio libri","Campanella e riepiloghi via e-mail","Installabile sul telefono"],
 sch_h="Per le scuole", sch_s="L'attivazione richiede pochi minuti. Scegli i moduli e prepariamo la richiesta.",
 steps=[("Contattateci","La scuola ci scrive. Concordiamo un breve pilota e un referente."),("Creiamo la scuola","Un codice d'invito per gli studenti. I moduli opzionali si attivano su richiesta."),("Gli studenti si iscrivono","Registrazione con il codice scuola. I rappresentanti pubblicano eventi e comunicazioni.")],
 cfg=dict(h="Pianifica il pilota", school="Nome della scuola", city="Città", students="Numero approssimativo di studenti", mods="Moduli", bar_note="Serve una sala con bar. Lo attiviamo dopo la vostra richiesta.", msg="Anteprima del messaggio", mail="Apri nel programma di posta", copy="Copia il testo", copied="Copiato",
   subject="Richiesta di pilota", hello="Buongiorno,", body="vorremmo avviare un pilota di Hub Studenti.", l_school="Scuola", l_city="Città", l_students="Studenti", l_mods="Moduli", thanks="Grazie."),
 mod_names={"calendar":"Calendario","vending":"Macchinette","assemblies":"Assemblee di classe","bar":"Prenotazioni bar e sala"},
 fb_h="Dicci cosa ne pensi", fb_s="Studenti, docenti e personale: il vostro parere decide cosa costruiamo dopo. Bastano due minuti.",
 sv=dict(h="Compila il sondaggio", p="Inquadra il codice con il telefono o apri il link.", open="Apri il sondaggio", alt="Codice QR che apre il sondaggio"),
 fb=dict(h="Invia un messaggio", cat="Tipo", cats=[("idea","Idea"),("problem","Problema"),("question","Domanda"),("other","Altro")], msg="Il tuo messaggio", ph="Cosa dobbiamo sapere?", who="Contatto (facoltativo)", who_ph="E-mail, solo se vuoi una risposta",
   priv="Non scrivere dati sulla salute o altre informazioni personali sensibili.", mail="Invia per e-mail", issue="Apri come issue su GitHub", need="Scrivi prima un messaggio.", subject="Feedback"),
 faq_h="Domande", faqs=[("Sostituisce il registro elettronico?","No. Non chiede mai le credenziali del registro. Il calendario può importare un file esportato dal registro e ci si può iscrivere da Google Calendar."),
   ("Chi vede i miei dati?","Gli studenti vedono solo la propria scuola. I dati di contatto non sono mostrati agli altri studenti. Niente pubblicità, niente tracker."),
   ("È gratuito?","Il codice è open source con licenza AGPL-3.0. Il pilota è gratuito per le scuole; i prezzi dopo il pilota non sono ancora decisi."),
   ("E per gli studenti minorenni?","Il prodotto è pensato per i minorenni: consenso alla registrazione, dati minimi, eliminazione dell'account. I documenti legali sono bozze fino alla revisione."),
   ("Dove è ospitato?","Pensato per hosting in UE. Può anche girare sul server della scuola, su Linux, Windows o macOS.")],
 cta_h="Portate Hub Studenti nella vostra scuola", cta_p="Pianificate il pilota qui sopra o scriveteci direttamente.", cta_b="Scrivici",
 foot="Progetto condotto da studenti, ISISS Valle Seriana.", src="Codice sorgente", top="Torna su", theme="Cambia tema", other_lang="English",
 imgalt=dict(board="Schermata iniziale di Hub Studenti", cal="Calendario", vend="Macchinette", ass="Assemblee di classe", phone="Calendario su telefono"))

ICONS = {
 "calendar":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 9.5h17M8 3.5v3M16 3.5v3"/></svg>',
 "vending":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8.5 7.5h4M8.5 11h4M15 8v4M9 17h6"/></svg>',
 "assemblies":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="9" r="2.5"/><circle cx="16.5" cy="9.5" r="2"/><path d="M3.5 19c.4-3 2.2-4.5 4.5-4.5s4.1 1.5 4.5 4.5M14 15c.7-.4 1.4-.5 2.2-.5 2 0 3.5 1.3 4 4"/></svg>',
 "bar":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 11h14M7 11c0 5 2 8 5 8s5-3 5-8M9 5.5c0-1 .8-1.5 1.5-1.5M13.5 6.5c0-1 .8-1.5 1.5-1.5"/></svg>',
 "sun":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg>',
}
def build(k):
    t = L[k]; pre = "" if k == "en" else "../"; other = "it/" if k == "en" else "../"
    nav = "".join(f'<a href="#{i}">{n}</a>' for i, n in t["nav"])
    stats = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t["stats"])
    tabs = "".join(f'<button role="tab" id="tab-{i}" aria-controls="p-{i}" aria-selected="{"true" if j==0 else "false"}" tabindex="{0 if j==0 else -1}">{n}</button>' for j, (i, n) in enumerate(t["tabs"]))
    mods = "".join(f'<article class="mod reveal"><span class="ico">{ICONS[ic]}</span><h3>{h}</h3><p>{p}</p></article>' for h, p, ic in t["mods"])
    gal = "".join(f'<figure><div class="frame"><img src="{pre}assets/{f}-{k}.jpg" alt="{t["mod_names"][m]}" loading="lazy" width="520" height="1125"></div><figcaption>{t["mod_names"][m]}</figcaption></figure>' for f, m in [("m-calendar","calendar"),("m-vending","vending"),("m-bar","bar")])
    also = "".join(f"<li>{x}</li>" for x in t["also_l"])
    steps = "".join(f'<li class="step reveal"><h3>{a}</h3><p>{b}</p></li>' for a, b in t["steps"])
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faqs"])
    cfgmods = "".join(f'<label class="chk"><input type="checkbox" name="mod" value="{m}" {"checked" if m!="bar" else ""}><span>{t["mod_names"][m]}</span></label>' for m in ["calendar","vending","assemblies","bar"])
    cats = "".join(f'<label class="chip"><input type="radio" name="cat" value="{v}" {"checked" if i==0 else ""}><span>{n}</span></label>' for i, (v, n) in enumerate(t["fb"]["cats"]))
    I = json.dumps({"lang": k, "cal": t["cal"], "cal_events": t["cal_events"], "vend": t["vend"], "vend_items": t["vend_items"], "ass": t["ass"], "cfg": t["cfg"], "mod_names": t["mod_names"], "fb": t["fb"], "sv": t["sv"], "copied": t["cfg"]["copied"]}, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="{k}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title><meta name="description" content="{t["desc"]}">
<meta property="og:title" content="{t["title"]}"><meta property="og:description" content="{t["desc"]}"><meta property="og:type" content="website"><meta property="og:image" content="{pre}assets/board-{k}.jpg">
<link rel="alternate" hreflang="en" href="{pre}index.html"><link rel="alternate" hreflang="it" href="{pre}it/index.html">
<link rel="icon" href="{pre}assets/icon.svg"><link rel="stylesheet" href="{pre}style.css">
<script>document.documentElement.classList.add("js");try{{var th=localStorage.getItem("hub-site-theme");if(th)document.documentElement.setAttribute("data-theme",th)}}catch(e){{}}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="top"><div class="wrap bar"><a class="mark" href="#top"><img src="{pre}assets/icon.svg" alt="" width="28" height="28">Hub Studenti</a>
<nav class="main" aria-label="Main">{nav}</nav>
<div class="tools"><button class="icon-btn" id="theme" type="button" aria-label="{t["theme"]}">{ICONS["sun"]}</button><a class="lang" href="{other}" hreflang="{"it" if k=="en" else "en"}">{t["other_lang"]}</a><a class="btn sm" href="#schools">{t["pilot"]}</a></div></div></header>
<main id="main"><span id="top"></span>
<section class="hero"><div class="wrap hero-grid"><div class="hero-copy"><p class="eyebrow">{t["eyebrow"]}</p><h1>{t["h1"]}</h1><p class="lead">{t["lead"]}</p>
<div class="cta"><a class="btn" href="#demo">{t["try_"]}</a><a class="btn ghost" href="#schools">{t["pilot"]}</a></div><p class="status">{t["status"]}</p></div>
<div class="device"><figure class="frame desk"><div class="chrome"><i></i><i></i><i></i></div><img src="{pre}assets/board-{k}.jpg" alt="{t["imgalt"]["board"]}" width="1500" height="1045" fetchpriority="high"></figure>
<figure class="frame phone"><img src="{pre}assets/m-calendar-{k}.jpg" alt="{t["imgalt"]["phone"]}" width="520" height="1125"></figure></div></div>
<div class="wrap"><div class="stats">{stats}</div></div></section>

<section class="block" id="demo"><div class="wrap"><h2>{t["demo_h"]}</h2><p class="sub">{t["demo_s"]}</p>
<div class="demo"><div class="demo-bar"><div class="tabs" role="tablist" aria-label="{t["demo_h"]}">{tabs}</div><span class="tag">{t["sample"]}</span></div>
<div class="panel" role="tabpanel" id="p-cal" aria-labelledby="tab-cal"><div id="cal"></div></div>
<div class="panel" role="tabpanel" id="p-vend" aria-labelledby="tab-vend" hidden><div id="vend"></div></div>
<div class="panel" role="tabpanel" id="p-ass" aria-labelledby="tab-ass" hidden><div id="ass"></div></div></div></div></section>

<section class="block alt" id="modules"><div class="wrap"><h2>{t["mod_h"]}</h2><p class="sub">{t["mod_s"]}</p><div class="mods">{mods}</div>
<div class="gallery reveal" tabindex="0" aria-label="{t["gal"]}">{gal}</div>
<div class="also reveal"><span>{t["also"]}</span><ul>{also}</ul></div></div></section>

<section class="block" id="schools"><div class="wrap"><h2>{t["sch_h"]}</h2><p class="sub">{t["sch_s"]}</p><ol class="steps">{steps}</ol>
<form class="plan reveal" id="plan" novalidate><h3>{t["cfg"]["h"]}</h3><div class="plan-grid"><div class="fields">
<label class="fld"><span>{t["cfg"]["school"]}</span><input name="school" autocomplete="organization"></label>
<label class="fld"><span>{t["cfg"]["city"]}</span><input name="city" autocomplete="address-level2"></label>
<label class="fld"><span>{t["cfg"]["students"]}</span><input name="students" type="number" min="0" step="50" inputmode="numeric"></label>
<fieldset class="mods-pick"><legend>{t["cfg"]["mods"]}</legend>{cfgmods}<p class="hint" id="bar-hint" hidden>{t["cfg"]["bar_note"]}</p></fieldset></div>
<div class="preview"><span class="lbl">{t["cfg"]["msg"]}</span><pre id="plan-out" aria-live="polite"></pre><div class="row"><a class="btn" id="plan-mail" href="#">{t["cfg"]["mail"]}</a><button class="btn ghost" id="plan-copy" type="button">{t["cfg"]["copy"]}</button></div></div></div></form></div></section>

<section class="block alt" id="feedback"><div class="wrap"><h2>{t["fb_h"]}</h2><p class="sub">{t["fb_s"]}</p>
<div class="fb-grid"><aside class="survey reveal" id="survey" hidden><h3>{t["sv"]["h"]}</h3><p>{t["sv"]["p"]}</p><div class="qr" id="qr" role="img" aria-label="{t["sv"]["alt"]}"></div><a class="btn" id="survey-link" href="#" target="_blank" rel="noopener">{t["sv"]["open"]}</a></aside>
<form class="feedback reveal" id="fb" novalidate><h3>{t["fb"]["h"]}</h3><fieldset class="cats"><legend>{t["fb"]["cat"]}</legend>{cats}</fieldset>
<label class="fld"><span>{t["fb"]["msg"]}</span><textarea name="msg" rows="5" maxlength="1500" placeholder="{t["fb"]["ph"]}"></textarea></label>
<label class="fld"><span>{t["fb"]["who"]}</span><input name="who" placeholder="{t["fb"]["who_ph"]}" autocomplete="email"></label>
<p class="hint">{t["fb"]["priv"]}</p><p class="err" id="fb-err" role="alert" hidden>{t["fb"]["need"]}</p>
<div class="row"><button class="btn" type="button" id="fb-mail">{t["fb"]["mail"]}</button><button class="btn ghost" type="button" id="fb-issue">{t["fb"]["issue"]}</button></div></form></div></div></section>

<section class="block" id="faq"><div class="wrap narrow"><h2>{t["faq_h"]}</h2><div class="faq">{faqs}</div></div></section>

<section class="block tight"><div class="wrap"><div class="contact reveal"><div><h2>{t["cta_h"]}</h2><p>{t["cta_p"]}</p></div><a class="btn inv" id="contact-mail" href="#">{t["cta_b"]}</a></div></div></section></main>
<footer><div class="wrap"><span>© 2026 Hub Studenti. {t["foot"]}</span><span><a href="https://github.com/0xn0rm41/gpoi-alpha">{t["src"]}</a> · <a href="#top">{t["top"]}</a></span></div></footer>
<script>window.I18N={I};</script><script src="{pre}config.js"></script><script src="{pre}assets/qrcode.js"></script><script src="{pre}app.js"></script></body></html>'''
open("index.html","w").write(build("en")); open("it/index.html","w").write(build("it")); print("built")
