/* K-Travel Kit booking requests: product calendar + request form.
   No payment, no backend: the request is sent as an email to info@ktravelkit.com,
   and the partner confirms the slot before the visit. */
(function () {
  "use strict";
  var DOW = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function $(s, r) { return (r || document).querySelector(s); }
  function el(tag, attrs, text) {
    var e = document.createElement(tag);
    if (attrs) for (var k in attrs) { if (k === "class") e.className = attrs[k]; else e.setAttribute(k, attrs[k]); }
    if (text != null) e.textContent = text;
    return e;
  }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function iso(d) { return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
  function fromIso(s) { var p = s.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function nice(s) { var d = fromIso(s); return DOW[d.getDay()] + ", " + MON[d.getMonth()].slice(0, 3) + " " + d.getDate(); }
  function won(n) { return "₩" + Number(n).toLocaleString("en-US"); }
  // "Now" in Korea, whatever the visitor's own time zone is.
  function nowKST() { var n = new Date(); return new Date(n.getTime() + (n.getTimezoneOffset() + 540) * 60000); }
  function products() { try { return JSON.parse($("#ktk-products").textContent); } catch (e) { return []; } }

  /* ---------- Product page ---------- */
  function productPage(root) {
    var P = JSON.parse($("#ktk-product").textContent);
    var st = { opt: 0, date: null, time: null, n: 1, add: [] };
    // Ticket types (e.g. Adult / Child): each option then has one price per type in o.prices.
    var T = P.types && P.types.length > 1 ? P.types : null;
    if (T) st.counts = T.map(function (_, i) { return i ? 0 : 1; });
    function tprice(o, i) { return (o.prices && o.prices[i] != null) ? o.prices[i] : o.price; }
    function base(o) {
      if (T) { var t = 0; st.counts.forEach(function (n, i) { t += n * tprice(o, i); }); return t; }
      return P.perGroup ? o.price : o.price * st.n;
    }
    function countsText() { return st.counts.map(function (n, i) { return n ? n + " " + T[i].name : ""; }).filter(Boolean).join(", "); }
    var today = nowKST(); today.setHours(0, 0, 0, 0);
    var first = new Date(today.getTime()); first.setDate(first.getDate() + (P.leadDays || 0));
    var last = new Date(today.getTime()); last.setDate(last.getDate() + (P.horizonDays || 60));
    if (P.dates && P.dates.length) { var fd = fromIso(P.dates.slice().sort()[0]); if (fd > first) first = fd; }
    var view = new Date(first.getFullYear(), first.getMonth(), 1);
    // Booking for a date closes cutoffDays days before it at P.cutoff (Korea time). Old products: cutoff only = the day before.
    function closed(d) {
      var days = P.cutoffDays != null ? +P.cutoffDays : (P.cutoff ? 1 : null);
      if (days == null) return false;
      var c = (P.cutoff || "23:59").split(":"), dl = new Date(d.getFullYear(), d.getMonth(), d.getDate() - days, +c[0], +c[1]);
      return nowKST() >= dl;
    }

    // Cars left on a date: per-date override, else stockPerDay; 0 once the cutoff has passed.
    function left(d) {
      if (closed(d)) return 0;
      var k = iso(d);
      if (P.leftByDate && k in P.leftByDate) return P.leftByDate[k];
      return P.stockPerDay == null ? null : P.stockPerDay;
    }
    function openDay(d) {
      if (P.dates && P.dates.indexOf(iso(d)) < 0) return false;
      if (closed(d)) return false;
      if (left(d) === 0) return false;
      if (d < first || d > last) return false;
      if ((P.closedDays || []).indexOf(d.getDay()) >= 0) return false;
      if (P.weekdays && P.weekdays.length && P.weekdays.indexOf(d.getDay()) < 0) return false;
      if (P.startDate && iso(d) < P.startDate) return false;
      if (P.endDate && iso(d) > P.endDate) return false;
      if ((P.blackout || []).indexOf(iso(d)) >= 0 || (P.closedDates || []).indexOf(iso(d)) >= 0) return false;
      return true;
    }
    function slots(dateStr) {
      if (P.slots) return P.slots.slice();
      var out = [], o = P.open.split(":"), c = P.close.split(":");
      var hrs = (P.options[st.opt] || {}).hours, back = hrs ? hrs * 60 : (P.lastStartBeforeClose || 0);
      var t = +o[0] * 60 + +o[1], end = +c[0] * 60 + +c[1] - back;
      for (; t <= end; t += (P.slotMin || 60)) out.push(pad(Math.floor(t / 60)) + ":" + pad(t % 60));
      return out;
    }
    function drawOpts() {
      var box = $("#bk-opts", root); box.innerHTML = "";
      P.options.forEach(function (o, i) {
        var b = el("button", { type: "button", class: "bk-opt" + (i === st.opt ? " on" : ""), "aria-pressed": i === st.opt ? "true" : "false" });
        var l = el("span", { class: "bk-opt-l" });
        l.appendChild(el("b", null, o.name)); if (o.dur) l.appendChild(el("small", null, o.dur));
        b.appendChild(l);
        // With adult/child prices the card shows only the service; prices sit in the Tickets rows below.
        if (!T) {
          var pr = el("span", { class: "bk-opt-p" });
          if (o.was) pr.appendChild(el("s", null, won(o.was)));
          pr.appendChild(document.createTextNode(won(o.price)));
          b.appendChild(pr);
        }
        b.onclick = function () { st.opt = i; if (st.time && slots(st.date).indexOf(st.time) < 0) st.time = null; drawOpts(); drawTimes(); sum(); };
        box.appendChild(b);
      });
    }
    function drawCal() {
      $("#bk-month", root).textContent = MON[view.getMonth()] + " " + view.getFullYear();
      var g = $("#bk-days", root); g.innerHTML = "";
      var pre = view.getDay(), dim = new Date(view.getFullYear(), view.getMonth() + 1, 0).getDate();
      for (var i = 0; i < pre; i++) g.appendChild(el("span", { class: "bk-day blank", "aria-hidden": "true" }));
      for (var d = 1; d <= dim; d++) {
        var day = new Date(view.getFullYear(), view.getMonth(), d), s = iso(day), ok = openDay(day);
        var b = el("button", { type: "button", class: "bk-day" + (ok ? "" : " off") + (s === st.date ? " on" : ""), "aria-label": nice(s) + (ok ? "" : " (not available)") }, String(d));
        if (!ok) b.disabled = true;
        (function (s) { b.onclick = function () { st.date = s; st.time = null; drawCal(); drawTimes(); sum(); }; })(s);
        g.appendChild(b);
      }
      $("#bk-prev", root).disabled = view <= new Date(first.getFullYear(), first.getMonth(), 1);
      $("#bk-next", root).disabled = view >= new Date(last.getFullYear(), last.getMonth(), 1);
    }
    function drawTimes() {
      var wrap = $("#bk-times-wrap", root);
      if (P.mode === "date") { wrap.hidden = true; return; }
      var g = $("#bk-times", root); g.innerHTML = "";
      var lft = st.date ? left(fromIso(st.date)) : null;
      $("#bk-date-label", root).textContent = st.date ? nice(st.date) + " · Korea time (KST)" + (lft && lft <= 30 ? " · " + lft + " " + (P.unit || "spot") + (lft > 1 ? "s" : "") + " left" : "") : "Pick a date first";
      if (!st.date) return;
      var now = nowKST(), isToday = st.date === iso(now);
      slots(st.date).forEach(function (t) {
        var hm = t.split(":"), past = isToday && (+hm[0] * 60 + +hm[1]) <= now.getHours() * 60 + now.getMinutes() + 60;
        var nm = P.slotNames && P.slotNames[t];
        var b = el("button", { type: "button", class: "bk-time" + (nm ? " named" : "") + (t === st.time ? " on" : "") + (past ? " off" : "") }, nm ? t + " · " + nm : t);
        if (past) b.disabled = true;
        b.onclick = function () { st.time = t; drawTimes(); sum(); };
        g.appendChild(b);
      });
    }
    function drawAddons() {
      var box = $("#bk-addons", root); if (!box || !P.addons || !P.addons.length) return; box.innerHTML = "";
      box.appendChild(el("h2", null, "Add-ons"));
      P.addons.forEach(function (a, i) {
        var on = st.add.indexOf(i) >= 0;
        var b = el("button", { type: "button", class: "bk-opt" + (on ? " on" : ""), "aria-pressed": on ? "true" : "false" });
        var l = el("span", { class: "bk-opt-l" }); l.appendChild(el("b", null, (on ? "✓ " : "+ ") + a.name));
        b.appendChild(l); b.appendChild(el("span", { class: "bk-opt-p" }, "+" + won(a.price)));
        b.onclick = function () { var k = st.add.indexOf(i); if (k >= 0) st.add.splice(k, 1); else st.add.push(i); drawAddons(); sum(); };
        box.appendChild(b);
      });
    }
    function addTotal() { var t = 0; st.add.forEach(function (i) { t += P.addons[i].price; }); return t; }
    function sum() {
      var o = P.options[st.opt];
      if (T) { drawTypes(); } else $("#bk-n", root).textContent = st.n;
      $("#bk-total", root).textContent = won(base(o) + addTotal()) + (P.unit && !T ? " / " + P.unit : "");
      var bits = [o.name + (T ? " · " + countsText() : P.perGroup ? " · " + st.n + (st.n > 1 ? " people" : " person") : "")];
      st.add.forEach(function (i) { bits.push("+ " + P.addons[i].name); });
      if (st.date) bits.push(nice(st.date)); if (st.time) bits.push(st.time);
      $("#bk-sum", root).textContent = bits.join(" · ");
      var ready = st.date && (P.mode === "date" || st.time) && st.n > 0;
      var go = $("#bk-go", root);
      go.setAttribute("aria-disabled", ready ? "false" : "true");
      go.classList.toggle("off", !ready);
      var q = "item=" + encodeURIComponent(P.slug) + "&opt=" + st.opt + "&n=" + st.n + (T ? "&c=" + st.counts.join(".") : "");
      if (st.add.length) q += "&add=" + st.add.join(".");
      if (st.date) q += "&date=" + st.date; if (st.time) q += "&time=" + encodeURIComponent(st.time);
      go.href = "book.html?" + q;
      $("#bk-hint", root).textContent = ready ? "" : (P.mode === "date" ? "Pick a date to continue" : "Pick a date and a time to continue");
    }
    $("#bk-prev", root).onclick = function () { view = new Date(view.getFullYear(), view.getMonth() - 1, 1); drawCal(); };
    $("#bk-next", root).onclick = function () { view = new Date(view.getFullYear(), view.getMonth() + 1, 1); drawCal(); };
    function drawTypes() {
      var box = $(".bk-people", root), o = P.options[st.opt];
      st.n = st.counts.reduce(function (a, b) { return a + b; }, 0);
      box.innerHTML = "";
      var head = el("div"); head.appendChild(el("h2", null, "Tickets")); head.appendChild(el("p", { class: "bk-sub" }, "Up to " + (P.maxPeople || 20) + " tickets per booking"));
      box.appendChild(head);
      var list = el("div", { class: "bk-types" });
      T.forEach(function (t, i) {
        var row = el("div", { class: "bk-type" }), l = el("div");
        var nm = el("b", null, t.name + " ");
        nm.appendChild(el("span", { class: "bk-type-p" }, tprice(o, i) ? won(tprice(o, i)) : "Free"));
        l.appendChild(nm);
        if (t.note) l.appendChild(el("small", null, t.note.replace(/ · free$/i, "")));
        var stp = el("div", { class: "bk-step" });
        var mi = el("button", { type: "button", "aria-label": "Fewer " + t.name }, "−"), pl = el("button", { type: "button", "aria-label": "More " + t.name }, "+");
        mi.onclick = function () { st.counts[i] = Math.max(0, st.counts[i] - 1); sum(); };
        pl.onclick = function () { if (st.n >= (P.maxPeople || 20)) return; st.counts[i]++; sum(); };
        stp.appendChild(mi); stp.appendChild(el("b", null, String(st.counts[i]))); stp.appendChild(pl);
        row.appendChild(l); row.appendChild(stp); list.appendChild(row);
      });
      box.appendChild(list);
    }
    if (!T) {
      $("#bk-minus", root).onclick = function () { st.n = Math.max(1, st.n - 1); sum(); };
      $("#bk-plus", root).onclick = function () { st.n = Math.min(P.maxPeople || 6, st.n + 1); sum(); };
    }
    $("#bk-go", root).addEventListener("click", function (e) { if (this.getAttribute("aria-disabled") === "true") { e.preventDefault(); $("#bk-hint", root).classList.add("shake"); setTimeout(function () { $("#bk-hint", root).classList.remove("shake"); }, 400); } });
    drawOpts(); drawCal(); drawTimes(); drawAddons(); sum();
    if (P.stockPerDay) {
      fetch("/api/stock?item=" + encodeURIComponent(P.slug), { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
        if (!d) return; P.leftByDate = d.left || {};
        if (st.date && left(fromIso(st.date)) === 0) { st.date = null; st.time = null; }
        drawCal(); drawTimes(); sum();
      }).catch(function () {});
    }
  }

  /* ---------- Back from the payment page ---------- */
  function payReturn(root, q) {
    var form = $("#rq-form", root), done = $("#rq-done", root), id = q.get("paid") || q.get("cancelled"), s = q.get("s") || "";
    form.hidden = true; done.hidden = false; done.innerHTML = "";
    if (q.get("cancelled")) {
      fetch("/api/pay-cancel", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ id: id, s: s }) }).catch(function () {});
      done.appendChild(el("h2", null, "Payment cancelled"));
      done.appendChild(el("p", null, "Nothing was charged and your spot was released. You can pick a date again whenever you're ready."));
      var a = el("a", { class: "qp-btn", href: q.get("back") || "/" }, "Back to booking"); done.appendChild(a);
      return;
    }
    done.appendChild(el("h2", null, "Checking your payment…"));
    var tries = 0;
    (function check() {
      fetch("/api/pay-status?id=" + encodeURIComponent(id) + "&s=" + encodeURIComponent(s), { cache: "no-store" }).then(function (r) { return r.json(); }).then(function (d) {
        if (d.status !== "paid" && tries++ < 10) { setTimeout(check, 1500); return; }
        done.innerHTML = "";
        if (d.status !== "paid") { done.appendChild(el("h2", null, "Payment received, confirming…")); done.appendChild(el("p", null, "Your booking no. is " + id + ". We'll confirm by email shortly. Questions? Email info@ktravelkit.com.")); return; }
        done.appendChild(el("div", { class: "rq-check" }, "✓"));
        done.appendChild(el("h2", null, "Booking confirmed"));
        var p1 = el("p"); p1.appendChild(document.createTextNode("Booking no. ")); p1.appendChild(el("b", null, d.id));
        p1.appendChild(document.createTextNode(" · " + d.option + " · " + nice(d.date) + (d.time ? " " + d.time + " KST" : "") + " · paid " + won(d.total) + ".")); done.appendChild(p1);
        var ol = el("ol", { class: "rq-steps" });
        [["Paid", "Stripe emailed your receipt"], ["Details from us", "We message you on your chosen messenger before your date"], ["Enjoy your day", "Questions? Email info@ktravelkit.com with your booking number"]]
          .forEach(function (x) { var li = el("li"); li.appendChild(el("b", null, x[0])); li.appendChild(el("small", null, x[1])); ol.appendChild(li); });
        done.appendChild(ol);
      }).catch(function () { if (tries++ < 10) setTimeout(check, 1500); });
    })();
  }

  /* ---------- Request form ---------- */
  function bookPage(root) {
    var q = new URLSearchParams(location.search), list = products(), P = null;
    // Back from Stripe: paid, or cancelled on the payment page.
    if (q.get("paid") || q.get("cancelled")) { payReturn(root, q); return; }
    for (var i = 0; i < list.length; i++) if (list[i].slug === q.get("item")) P = list[i];
    var form = $("#rq-form", root), ch = "WhatsApp", totalKrw = 0;
    if (P) {
      var o = P.options[+q.get("opt") || 0] || P.options[0], n = Math.max(1, +q.get("n") || 1);
      var TT = P.types && P.types.length > 1 ? P.types : null, cnt = TT ? (q.get("c") || "1").split(".").map(function (x) { return Math.max(0, parseInt(x, 10) || 0); }) : null;
      if (TT) n = Math.max(1, cnt.reduce(function (a, b) { return a + b; }, 0));
      var who = TT ? cnt.map(function (k, i) { return k && TT[i] ? k + " " + TT[i].name : ""; }).filter(Boolean).join(", ") : "";
      $("#rq-item", root).hidden = false;
      var ph = $(".rq-item-ph", root); if (ph && P.photo) { ph.style.backgroundImage = "url(\"" + P.photo + "\")"; ph.style.backgroundSize = "cover"; ph.style.backgroundPosition = "center"; }
      $("#rq-item-name", root).textContent = o.name;
      $("#rq-item-where", root).textContent = P.partner + " · " + P.area;
      if (P.timeLabel) { var tl = form.time.closest("label"); if (tl && tl.firstChild) tl.firstChild.nodeValue = P.timeLabel + " (KST)"; }
      $("#rq-item-when", root).textContent = (q.get("date") ? nice(q.get("date")) : "Date to confirm") + (q.get("time") ? " · " + q.get("time") + " KST" + (P.slotNames && P.slotNames[q.get("time")] ? " · " + P.slotNames[q.get("time")] : "") : "") + " · " + (who || n + (n > 1 ? " people" : " person"));
      var adds = (q.get("add") || "").split(".").filter(function (x) { return x !== "" && P.addons && P.addons[+x]; }).map(function (x) { return P.addons[+x]; });
      var at = 0; adds.forEach(function (a) { at += a.price; });
      if (adds.length) $("#rq-item-name", root).textContent = o.name + " + " + adds.map(function (a) { return a.name; }).join(", ");
      var bt = TT ? cnt.reduce(function (t, k, i) { return t + k * ((o.prices && o.prices[i] != null) ? o.prices[i] : o.price); }, 0) : (P.perGroup ? o.price : o.price * n);
      totalKrw = bt + at;
      $("#rq-item-price", root).textContent = won(bt + at) + (P.unit && P.perGroup ? " per " + P.unit : " total") + " · " + (P.pay || "pay at the shop");
      $("#rq-what-wrap", root).hidden = true;
      var wv = P.name + " — " + o.name + (adds.length ? " + " + adds.map(function (a) { return a.name + " (+" + won(a.price) + ")"; }).join(", ") : ""); form.what.appendChild(el("option", null, wv)); form.what.value = wv; form.date.value = q.get("date") || ""; form.time.value = q.get("time") || ""; form.people.value = n;
      // Date, time/pickup and tickets were picked on the product page and are what gets booked: show them, don't ask again.
      var dr = form.date.closest(".rq-row"), pl = form.people.closest("label");
      if (dr) dr.style.display = "none"; if (pl) pl.style.display = "none";
      // These fields are hidden here; switch them off so their browser checks (15-minute steps, min date, max people) can't block payment.
      [form.date, form.time, form.people].forEach(function (f) { f.required = false; f.disabled = true; });
      form.notes.placeholder = "e.g. flight number, allergies, special requests";
      var chg = el("a", { class: "rq-change", href: "p-" + P.slug + ".html" }, "← Change date, " + (P.timeLabel ? P.timeLabel.toLowerCase() : "time") + " or tickets");
      chg.onclick = function (e) { if (document.referrer.indexOf("p-" + P.slug) >= 0 && history.length > 1) { e.preventDefault(); history.back(); } };
      $("#rq-item-when", root).parentNode.appendChild(chg);
    } else {
      var pre = q.get("what"); if (pre) form.what.value = pre;
    }
    var min = nowKST(); form.date.min = iso(min);
    root.querySelectorAll(".rq-ch").forEach(function (b) {
      b.onclick = function () {
        ch = b.getAttribute("data-ch");
        root.querySelectorAll(".rq-ch").forEach(function (x) { x.classList.toggle("on", x === b); x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        $("#rq-contact-label", root).textContent = ch === "Email" ? "Backup phone (optional)" : ch + " number or ID";
        form.contact.required = ch !== "Email";
      };
    });
    var live = P && P.stockPerDay;
    if (live) {
      $("h1", root).textContent = "Confirm your booking";
      $(".lead", root).textContent = "Check the details and press Confirm booking. Your " + (P.unit === "car" ? "car" : "spot") + " is held right away, and we send the payment link on your messenger.";
      $(".rq-submit", root).textContent = "Confirm booking";
      $("#rq-send-note", root).textContent = "Nothing is charged now. We message you the payment link after you confirm.";
      if (P.payNow !== false) fetch("/api/config", { cache: "no-store" }).then(function (r) { return r.json(); }).then(function (c) {
        if (!c.payOnline) return;
        var pr = $("#rq-item-price", root); pr.textContent = pr.textContent.replace(/ · .*$/, " · paid now, online");
        $(".bk-sub", form).textContent = "Free cancellation up to 24 hours before, unless the product page says otherwise. Email info@ktravelkit.com to cancel.";
        if (c.provider === "paypal") { paypalSetup(c); return; }
        $(".lead", root).textContent = "Check the details, then pay securely by card, Apple Pay or Google Pay. Your " + (P.unit === "car" ? "car" : "spot") + " is held for 30 minutes while you pay.";
        $(".rq-submit", root).textContent = "Continue to payment";
        $("#rq-send-note", root).textContent = "Secure payment by Stripe. Prices are in Korean won (KRW); your bank converts them. You get a receipt by email.";
      }).catch(function () {});
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      if (live) { sendLive(); return; }
      var id = "KTK-" + iso(nowKST()).replace(/-/g, "").slice(2) + "-" + Math.random().toString(36).slice(2, 6).toUpperCase();
      var lines = [
        "Request no.: " + id,
        "What: " + form.what.value,
        "Date: " + (form.date.value || "flexible") + (form.time.value ? "  Time: " + form.time.value + " KST" : ""),
        "People: " + form.people.value,
        "Name: " + form.name.value,
        "Email: " + form.email.value,
        "Reply on: " + ch + (form.contact.value ? " (" + form.contact.value + ")" : ""),
        "Notes: " + (form.notes.value || "-"),
        "",
        "Sent from " + location.href
      ];
      var body = lines.join("\n");
      $("#rq-copy-text", root).value = body;
      $("#rq-id", root).textContent = id;
      $("#rq-ch", root).textContent = ch;
      form.hidden = true; $("#rq-item", root).classList.add("sent"); $("#rq-done", root).hidden = false;
      window.scrollTo({ top: 0, behavior: "smooth" });
      location.href = "mailto:info@ktravelkit.com?subject=" + encodeURIComponent("[Booking request " + id + "] " + form.what.value) + "&body=" + encodeURIComponent(body);
    });
    function payload() {
      return { item: P.slug, opt: +q.get("opt") || 0, add: q.get("add") || "", date: q.get("date") || "", time: q.get("time") || "",
        people: +form.people.value || 1, counts: q.get("c") || "", name: form.name.value, email: form.email.value, channel: ch, contact: form.contact.value,
        notes: form.notes.value, website: form.website.value };
    }
    function confirmed(d, how) {
      var done = $("#rq-done", root); done.innerHTML = "";
      done.appendChild(el("div", { class: "rq-check" }, "✓"));
      done.appendChild(el("h2", null, "Booking confirmed"));
      var p1 = el("p"); p1.appendChild(document.createTextNode("Booking no. ")); p1.appendChild(el("b", null, d.id));
      p1.appendChild(document.createTextNode(" · paid " + won(d.total) + (d.usd ? " (US$" + d.usd + ")" : "") + " by " + how + ".")); done.appendChild(p1);
      var ol = el("ol", { class: "rq-steps" });
      [["Paid", how + " emails your receipt"], ["Details from us", "We message you on " + ch + " before your date"], ["Enjoy your day", "Questions? Email info@ktravelkit.com with your booking number"]]
        .forEach(function (x) { var li = el("li"); li.appendChild(el("b", null, x[0])); li.appendChild(el("small", null, x[1])); ol.appendChild(li); });
      done.appendChild(ol);
      form.hidden = true; $("#rq-item", root).classList.add("sent"); done.hidden = false;
      window.scrollTo({ top: 0, behavior: "smooth" });
    }
    // PayPal: its own buttons (PayPal account or debit/credit card) replace the submit button.
    function paypalSetup(c) {
      var btn = $(".rq-submit", root), err = $("#rq-err", root), usd = (Math.ceil(totalKrw * c.usdRate * 100) / 100).toFixed(2), bookingId = null;
      $(".lead", root).textContent = "Check the details, then pay with " + (c.card ? "PayPal or a debit/credit card" : "PayPal") + ". Your " + (P.unit === "car" ? "car" : "spot") + " is held for 30 minutes while you pay.";
      $("#rq-send-note", root).textContent = "Charged in US dollars: US$" + usd + " (" + won(totalKrw) + " at today's rate). Secure payment by PayPal" + (c.card ? "; no PayPal account needed to pay by card." : ".");
      var box = el("div", { id: "pp-buttons", class: "pp-buttons" }); btn.parentNode.insertBefore(box, btn); btn.style.display = "none";
      var sc = document.createElement("script");
      sc.src = "https://www.paypal.com/sdk/js?client-id=" + encodeURIComponent(c.clientId) + "&currency=USD&intent=capture&components=buttons" + (c.card ? "" : "&disable-funding=card,credit,paylater");
      sc.onerror = function () { btn.style.display = ""; box.remove(); err.textContent = "PayPal didn't load. Check your connection or email info@ktravelkit.com."; err.hidden = false; };
      sc.onload = function () {
        window.paypal.Buttons({
          style: { layout: "vertical", shape: "pill", label: "pay" },
          onClick: function (d, actions) {
            err.hidden = true;
            var say = function (m) { err.textContent = m; err.hidden = false; err.scrollIntoView({ block: "center", behavior: "smooth" }); };
            if (!form.reportValidity()) {
              var bad = [].filter.call(form.elements, function (f) { return f.willValidate && !f.checkValidity(); })[0];
              var lab = bad && bad.closest("label"), what = lab ? lab.firstChild.nodeValue.trim() : "your details";
              say("Please check: " + what + (bad && bad.validationMessage ? " (" + bad.validationMessage + ")" : "") + ".");
              return actions.reject();
            }
            if (!form.contact.value && ch !== "Email") { form.contact.focus(); say("Please add your " + ch + " number or ID so we can reach you."); return actions.reject(); }
            return actions.resolve();
          },
          createOrder: function () {
            return fetch("/api/book", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(payload()) })
              .then(function (r) { return r.json().then(function (d) { if (!r.ok || !d.ok || !d.paypal) throw new Error(d.error || "Booking failed"); return d; }); })
              .then(function (d) { bookingId = d.id; return d.paypal.orderID; });
          },
          onApprove: function (data) {
            return fetch("/api/paypal/capture", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ id: bookingId, orderID: data.orderID }) })
              .then(function (r) { return r.json().then(function (d) { if (!r.ok || !d.ok) throw new Error(d.error || "Payment failed"); return d; }); })
              .then(function (d) { confirmed(d, "PayPal"); })
              .catch(function (x) { err.textContent = x.message; err.hidden = false; });
          },
          onCancel: function (data) {
            if (bookingId) fetch("/api/pay-cancel", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ id: bookingId, s: data.orderID }) });
            err.textContent = "Payment cancelled. Nothing was charged; you can try again."; err.hidden = false;
          },
          onError: function (x) { var m = (x && x.message) || ""; err.textContent = /popup|window/i.test(m) ? "Your browser blocked the PayPal window. Please allow pop-ups for ktravelkit.com and try again." : (m || "Something went wrong with PayPal. Please try again."); err.hidden = false; err.scrollIntoView({ block: "center", behavior: "smooth" }); }
        }).render(box);
      };
      document.head.appendChild(sc);
    }
    function sendLive() {
      var btn = $(".rq-submit", root), err = $("#rq-err", root);
      if (!form.contact.value && ch !== "Email") { form.contact.focus(); return; }
      btn.disabled = true; btn.textContent = "Confirming…"; err.hidden = true;
      var data = payload();
      fetch("/api/book", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(data) })
        .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
        .then(function (res) {
          if (!res.ok || !res.d.ok) throw new Error(res.d.error || "Booking failed");
          if (res.d.checkout_url) { btn.textContent = "Opening payment…"; location.href = res.d.checkout_url; return; }
          var done = $("#rq-done", root);
          done.innerHTML = "";
          done.appendChild(el("div", { class: "rq-check" }, "✓"));
          done.appendChild(el("h2", null, "Booking received"));
          var p1 = el("p"); p1.appendChild(document.createTextNode("Booking no. ")); p1.appendChild(el("b", null, res.d.id));
          p1.appendChild(document.createTextNode(" · " + won(res.d.total) + ". Your " + (P.unit === "car" ? "car" : "spot") + " is held. We'll send the payment link on ")); p1.appendChild(el("b", null, ch)); p1.appendChild(document.createTextNode("."));
          done.appendChild(p1);
          var ol = el("ol", { class: "rq-steps" });
          [["Booking held", "Your date is reserved now"], ["Payment link", "Sent on your messenger, usually within a few hours (10:00–20:00 KST)"], P.unit === "car" ? ["Driver details", "The day before: car plate and driver contact"] : ["Your tickets", "We send your confirmation and how to use it before your date"], ["Enjoy your day", "Questions? Reply on your messenger any time"]]
            .forEach(function (x) { var li = el("li"); li.appendChild(el("b", null, x[0])); li.appendChild(el("small", null, x[1])); ol.appendChild(li); });
          done.appendChild(ol);
          done.appendChild(el("p", { class: "bk-sub" }, "Questions? Email info@ktravelkit.com with your booking number."));
          form.hidden = true; $("#rq-item", root).classList.add("sent"); done.hidden = false;
          window.scrollTo({ top: 0, behavior: "smooth" });
        })
        .catch(function (x) {
          err.textContent = x.message + (/sold out|closed/.test(x.message) ? "" : " If it keeps failing, email info@ktravelkit.com.");
          err.hidden = false; btn.disabled = false; btn.textContent = "Confirm booking";
        });
    }
    $("#rq-copy", root).onclick = function () {
      var t = $("#rq-copy-text", root); t.hidden = false; t.select();
      try { navigator.clipboard.writeText(t.value); this.textContent = "Copied — paste it into an email to info@ktravelkit.com"; } catch (err) { document.execCommand("copy"); }
    };
  }

  document.addEventListener("DOMContentLoaded", function () {
    var p = $("#bk"); if (p) productPage(p);
    var b = $("#rq"); if (b) bookPage(b);
  });
})();
