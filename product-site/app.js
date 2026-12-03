/* Hub Studenti product site: interactions. No dependencies besides the vendored QR generator. All demo data stays in the browser. */
(function () {
    "use strict";
    var T = window.I18N, S = window.SITE || {}, LANG = T.lang === "it" ? "it-IT" : "en-GB";
    var $ = function (s, r) { return (r || document).querySelector(s); };
    var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
    function h(tag, attrs, kids) {
        var e = document.createElement(tag);
        Object.keys(attrs || {}).forEach(function (k) { if (k.slice(0, 5) === "aria-") e.setAttribute(k, String(attrs[k])); else if (k === "text") e.textContent = attrs[k]; else if (k === "class") e.className = attrs[k]; else if (k.slice(0, 2) === "on") e.addEventListener(k.slice(2), attrs[k]); else if (attrs[k] !== false && attrs[k] != null) e.setAttribute(k, attrs[k] === true ? "" : attrs[k]); });
        (kids || []).forEach(function (c) { if (c != null) e.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
        return e;
    }
    var day0 = function (d) { return new Date(d.getFullYear(), d.getMonth(), d.getDate()); };
    var addDays = function (d, n) { var x = new Date(d); x.setDate(x.getDate() + n); return x; };
    var same = function (a, b) { return a.getFullYear() === b.getFullYear() && a.getMonth() === b.getMonth() && a.getDate() === b.getDate(); };
    var fmt = function (d, o) { return new Intl.DateTimeFormat(LANG, o).format(d); };
    var TODAY = day0(new Date());

    /* ---- theme ---- */
    var themeBtn = $("#theme");
    if (themeBtn) themeBtn.addEventListener("click", function () {
        var cur = document.documentElement.getAttribute("data-theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
        var next = cur === "dark" ? "light" : "dark"; document.documentElement.setAttribute("data-theme", next);
        try { localStorage.setItem("hub-site-theme", next); } catch (e) { }
    });

    /* ---- reveal on scroll ---- */
    var rev = $$(".reveal");
    if ("IntersectionObserver" in window) {
        var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { threshold: .12 });
        rev.forEach(function (n) { io.observe(n); });
    } else rev.forEach(function (n) { n.classList.add("in"); });

    /* ---- tabs ---- */
    var tabs = $$('[role=tab]');
    function selectTab(t, focus) {
        tabs.forEach(function (x) { var on = x === t; x.setAttribute("aria-selected", on); x.tabIndex = on ? 0 : -1; $("#" + x.getAttribute("aria-controls")).hidden = !on; });
        if (focus) t.focus();
    }
    tabs.forEach(function (t, i) {
        t.addEventListener("click", function () { selectTab(t); });
        t.addEventListener("keydown", function (e) {
            var j = e.key === "ArrowRight" ? i + 1 : e.key === "ArrowLeft" ? i - 1 : e.key === "Home" ? 0 : e.key === "End" ? tabs.length - 1 : null;
            if (j == null) return; e.preventDefault(); selectTab(tabs[(j + tabs.length) % tabs.length], true);
        });
    });

    /* ---- calendar demo ---- */
    (function () {
        var root = $("#cal"); if (!root) return; var C = T.cal;
        var types = ["test", "oral", "hw", "event", "asm"];
        var events = T.cal_events.map(function (e) { return { d: addDays(TODAY, e[0]), type: e[1], title: e[2], who: e[3] }; });
        var st = { y: TODAY.getFullYear(), m: TODAY.getMonth(), view: "month", on: {}, sel: TODAY };
        types.forEach(function (t) { st.on[t] = true; });
        var col = function (t) { return "var(--t-" + t + ")"; };
        function visible(d) { return events.filter(function (e) { return st.on[e.type] && same(e.d, d); }); }
        function entry(e, withDate) {
            return h("div", { class: "item", style: "--c:" + col(e.type) }, [h("div", {}, [h("b", { text: e.title }), h("br"), h("small", { text: C.types[e.type] + " · " + e.who })]), h("span"), h("span", { class: "when", text: withDate ? fmt(e.d, { weekday: "short", day: "numeric", month: "short" }) : "" })]);
        }
        function render() {
            var first = new Date(st.y, st.m, 1), startOff = (first.getDay() + 6) % 7, grid = addDays(first, -startOff);
            var bar = h("div", { class: "tb" }, [
                h("button", { class: "sm-btn", type: "button", onclick: function () { st.y = TODAY.getFullYear(); st.m = TODAY.getMonth(); st.sel = TODAY; render(); }, text: C.today }),
                h("button", { class: "sm-btn", type: "button", "aria-label": "‹", onclick: function () { st.m--; if (st.m < 0) { st.m = 11; st.y--; } render(); }, text: "‹" }),
                h("button", { class: "sm-btn", type: "button", "aria-label": "›", onclick: function () { st.m++; if (st.m > 11) { st.m = 0; st.y++; } render(); }, text: "›" }),
                h("h4", { text: fmt(first, { month: "long", year: "numeric" }) }), h("span", { class: "grow" }),
                h("div", { class: "seg" }, ["month", "agenda"].map(function (v) { return h("button", { class: "sm-btn", type: "button", "aria-pressed": st.view === v, onclick: function () { st.view = v; render(); }, text: C[v] }); }))
            ]);
            var chips = h("div", { class: "chips" }, types.map(function (t) {
                return h("button", { class: "legend", type: "button", style: "--c:" + col(t), "aria-pressed": st.on[t], onclick: function () { st.on[t] = !st.on[t]; render(); } }, [h("i"), C.types[t]]);
            }));
            var body;
            if (st.view === "month") {
                var g = h("div", { class: "grid7", role: "grid" });
                for (var i = 0; i < 7; i++) g.appendChild(h("div", { class: "dow", text: fmt(new Date(2024, 0, 1 + i), { weekday: "short" }) }));
                for (var k = 0; k < 42; k++) {
                    (function (d) {
                        var ev = visible(d), cls = "day" + (d.getMonth() !== st.m ? " out" : "") + (same(d, TODAY) ? " today" : "");
                        var kids = [h("span", { class: "n", text: String(d.getDate()) })];
                        ev.slice(0, 2).forEach(function (e) { kids.push(h("span", { class: "pill", style: "--c:" + col(e.type), text: e.title })); });
                        if (ev.length > 2) kids.push(h("span", { class: "more", text: "+" + (ev.length - 2) + " " + C.more }));
                        if (ev.length) kids.push(h("span", { class: "dots" }, ev.map(function (e) { return h("i", { style: "--c:" + col(e.type) }); })));
                        g.appendChild(h("button", { class: cls, type: "button", "aria-pressed": !!(st.sel && same(st.sel, d)), "aria-label": fmt(d, { weekday: "long", day: "numeric", month: "long" }) + (ev.length ? ", " + ev.length : ""), onclick: function () { st.sel = d; render(); } }, kids));
                    })(addDays(grid, k));
                }
                var sel = st.sel ? visible(st.sel) : [];
                body = h("div", {}, [g, h("div", { class: "list", "aria-live": "polite" }, st.sel ? [h("h4", { text: fmt(st.sel, { weekday: "long", day: "numeric", month: "long" }), style: "margin:.5rem 0 0;text-transform:capitalize" })].concat(sel.length ? sel.map(function (e) { return entry(e); }) : [h("p", { class: "empty", text: C.none })]) : [h("p", { class: "empty", text: C.pick })])]);
            } else {
                var list = events.filter(function (e) { return st.on[e.type] && e.d >= TODAY && e.d <= addDays(TODAY, 14); }).sort(function (a, b) { return a.d - b.d; });
                body = h("div", {}, [h("h4", { text: C.next, style: "margin:0" }), h("div", { class: "list" }, list.length ? list.map(function (e) { return entry(e, true); }) : [h("p", { class: "empty", text: C.none })])]);
            }
            root.replaceChildren(bar, chips, body);
        }
        render();
    })();

    /* ---- vending demo ---- */
    (function () {
        var root = $("#vend"); if (!root) return; var V = T.vend;
        var st = { q: "", cat: "all", rep: {} };
        var money = new Intl.NumberFormat(LANG, { style: "currency", currency: "EUR" });
        var items = T.vend_items.map(function (r, i) { return { id: i, m: r[0], name: r[1], cat: r[2], cents: r[3], s: r[4], ago: r[5] }; });
        var search = h("input", { class: "search", type: "search", placeholder: V.search, "aria-label": V.search, oninput: function (e) { st.q = e.target.value.trim().toLowerCase(); draw(); } });
        var cats = h("div", { class: "chips" }), out = h("div", { class: "vgrid", "aria-live": "polite" });
        function chips() {
            cats.replaceChildren.apply(cats, ["all", "drink", "snack", "hot"].map(function (c) { return h("button", { class: "sm-btn", type: "button", "aria-pressed": st.cat === c, onclick: function () { st.cat = c; chips(); draw(); }, text: c === "all" ? V.all : V.cats[c] }); }));
        }
        function draw() {
            var nodes = ["a", "b"].map(function (m) {
                var rows = items.filter(function (i) { return i.m === m && (st.cat === "all" || i.cat === st.cat) && (!st.q || i.name.toLowerCase().indexOf(st.q) > -1); });
                return h("section", { class: "mach" }, [h("h4", { text: V.machines[m] })].concat(rows.length ? rows.map(function (i) {
                    var reported = st.rep[i.id], s = reported ? "out" : i.s;
                    var meta = [h("span", { class: "badge " + s, text: V.st[s] }), h("span", { class: "ago", text: reported ? V.rep_done : i.ago + " " + V.ago })];
                    if (s !== "out") meta.push(h("button", { class: "link", type: "button", onclick: function () { st.rep[i.id] = true; draw(); }, text: V.rep }));
                    return h("div", { class: "prod" }, [h("b", { text: i.name }), h("span", { class: "price", text: money.format(i.cents / 100) }), h("div", { class: "meta" }, meta)]);
                }) : [h("p", { class: "empty", style: "padding:1rem", text: V.empty })]));
            });
            out.replaceChildren.apply(out, nodes);
        }
        chips(); draw();
        root.replaceChildren(h("div", { class: "tb" }, [search]), cats, out, h("p", { class: "hint", text: V.note }));
    })();

    /* ---- assembly demo ---- */
    (function () {
        var root = $("#ass"); if (!root) return; var A = T.ass;
        var iso = function (d) { return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
        var date = h("input", { type: "date", id: "a-date", min: iso(TODAY), value: iso(addDays(TODAY, 3)) });
        var hrs = h("select", { id: "a-hrs" }, [1, 2, 3].map(function (n) { return h("option", { value: n, text: A["h" + n] }); }));
        var topic = h("textarea", { id: "a-topic", rows: 3, maxlength: 300, placeholder: A.topic_ph });
        var rules = [["notice", A.r_notice], ["hours", A.r_hours], ["topic", A.r_topic], ["month", A.r_month]];
        var ul = h("ul", { class: "rules" }, rules.map(function (r) { return h("li", { "data-k": r[0], "data-s": "" }, [h("span", { text: r[1] }), h("em", { text: "" })]); }));
        var res = h("div", { "aria-live": "polite" });
        function check() {
            var d = date.value ? new Date(date.value + "T00:00:00") : null, days = d ? Math.round((d - TODAY) / 864e5) : -1;
            var r = { notice: days >= 5, hours: +hrs.value <= 2, topic: topic.value.trim().length >= 10, month: true }, all = true;
            $$("li", ul).forEach(function (li) { var ok = r[li.dataset.k]; all = all && ok; li.dataset.s = ok ? "ok" : "ko"; $("em", li).textContent = ok ? A.met : A.notmet; });
            res.replaceChildren(h("div", { class: "result " + (all ? "ok" : "ko") }, [h("b", { text: all ? A.ok : A.ko }), h("span", { text: all ? A.okp : A.kop })]));
        }
        root.replaceChildren(h("div", { class: "agrid" }, [
            h("form", { onsubmit: function (e) { e.preventDefault(); check(); }, novalidate: true }, [h("h4", { text: A.h, style: "margin:0 0 1rem;font-size:1.125rem" }),
                h("label", { class: "fld" }, [h("span", { text: A.date }), date]), h("label", { class: "fld" }, [h("span", { text: A.hours }), hrs]), h("label", { class: "fld" }, [h("span", { text: A.topic }), topic]),
                h("button", { class: "btn", type: "submit", text: A.run })]),
            h("div", {}, [h("h4", { text: A.rules, style: "margin:0 0 1rem;font-size:1.125rem" }), ul, res])]));
    })();

    /* ---- pilot planner ---- */
    (function () {
        var f = $("#plan"); if (!f) return; var P = T.cfg, out = $("#plan-out"), mail = $("#plan-mail"), cp = $("#plan-copy");
        function text() {
            var v = function (n) { return f.elements[n].value.trim(); }, mods = $$("input[name=mod]:checked", f).map(function (i) { return T.mod_names[i.value]; });
            var L = [P.hello, P.body, ""]; if (v("school")) L.push(P.l_school + ": " + v("school")); if (v("city")) L.push(P.l_city + ": " + v("city")); if (v("students")) L.push(P.l_students + ": ~" + v("students"));
            L.push(P.l_mods + ": " + (mods.join(", ") || "-"), "", P.thanks); return L.join("\n");
        }
        function sync() {
            var t = text(); out.textContent = t; $("#bar-hint").hidden = !$("input[value=bar]", f).checked;
            mail.href = "mailto:" + (S.CONTACT_EMAIL || "") + "?subject=" + encodeURIComponent(P.subject + (f.elements.school.value.trim() ? " - " + f.elements.school.value.trim() : "")) + "&body=" + encodeURIComponent(t);
        }
        f.addEventListener("input", sync); f.addEventListener("change", sync); f.addEventListener("submit", function (e) { e.preventDefault(); });
        cp.addEventListener("click", function () {
            var done = function () { var o = cp.textContent; cp.textContent = T.copied; setTimeout(function () { cp.textContent = o; }, 1600); };
            if (navigator.clipboard) navigator.clipboard.writeText(text()).then(done, function () { }); else { var r = document.createRange(); r.selectNodeContents(out); var s = getSelection(); s.removeAllRanges(); s.addRange(r); try { document.execCommand("copy"); done(); } catch (e) { } }
        });
        sync();
    })();

    /* ---- survey QR + feedback ---- */
    (function () {
        var box = $("#survey"), grid = $(".fb-grid");
        if (box && (S.SURVEY_URL || S.QR_IMAGE)) {
            var qr = $("#qr");
            if (S.QR_IMAGE) qr.appendChild(h("img", { src: S.QR_IMAGE, alt: "" }));
            else if (window.qrcode) { var q = window.qrcode(0, "M"); q.addData(S.SURVEY_URL); q.make(); qr.innerHTML = q.createSvgTag({ scalable: true, margin: 0 }); }
            var a = $("#survey-link"); if (S.SURVEY_URL) a.href = S.SURVEY_URL; else a.hidden = true;
            box.hidden = false;
        } else if (grid) grid.classList.add("solo");
        var f = $("#fb"); if (!f) return; var F = T.fb, err = $("#fb-err");
        function payload() {
            var cat = $("input[name=cat]:checked", f), label = F.cats.filter(function (c) { return c[0] === cat.value; })[0][1], msg = f.elements.msg.value.trim(), who = f.elements.who.value.trim();
            if (!msg) { err.hidden = false; f.elements.msg.focus(); return null; } err.hidden = true;
            return { subject: F.subject + ": " + label, body: msg + (who ? "\n\n" + who : "") };
        }
        $("#fb-mail").addEventListener("click", function () { var p = payload(); if (p) location.href = "mailto:" + (S.CONTACT_EMAIL || "") + "?subject=" + encodeURIComponent(p.subject) + "&body=" + encodeURIComponent(p.body); });
        var ib = $("#fb-issue");
        if (!S.REPO) ib.hidden = true;
        else { var note = T.lang === "it" ? "Le issue di GitHub sono pubbliche: non inserire contatti." : "GitHub issues are public: do not include contact details."; ib.title = note; ib.addEventListener("click", function () { var p = payload(); if (p) window.open("https://github.com/" + S.REPO + "/issues/new?title=" + encodeURIComponent(p.subject) + "&body=" + encodeURIComponent(f.elements.msg.value.trim()), "_blank", "noopener"); }); }
        f.addEventListener("input", function () { err.hidden = true; });
    })();

    var cm = $("#contact-mail"); if (cm) cm.href = "mailto:" + (S.CONTACT_EMAIL || "");
})();
