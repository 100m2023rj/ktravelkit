/* Approximate currency next to every ₩ price. Rates refresh daily; falls back to built-in rates. */
(function () {
  var FALLBACK = { date: "2026-11-30", rates: { USD: 0.000749, EUR: 0.000685, GBP: 0.000572, JPY: 0.119491, CNY: 0.004965, AUD: 0.001127, SGD: 0.000967, TWD: 0.024697, HKD: 0.005864 } };
  var CURS = ["USD", "EUR", "GBP", "JPY", "CNY", "TWD", "HKD", "SGD", "AUD"];
  var KEY = "ktk:fx", PREF = "ktk:cur";
  function get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }

  var cur = get(PREF) || guess();
  function guess() {
    var l = (navigator.language || "en-US");
    if (/^ja/.test(l)) return "JPY";
    if (/^zh-(TW|Hant)/i.test(l)) return "TWD";
    if (/^zh-HK/i.test(l)) return "HKD";
    if (/^zh/.test(l)) return "CNY";
    if (/-GB$/.test(l)) return "GBP";
    if (/-AU$/.test(l)) return "AUD";
    if (/-SG$/.test(l)) return "SGD";
    if (/^(de|fr|es|it|nl|pt-PT|fi|el)/.test(l)) return "EUR";
    return "USD";
  }
  function fmt(v, c) {
    var dec = (c === "JPY" || c === "TWD") ? 0 : (v < 10 ? 1 : 0);
    try { return new Intl.NumberFormat("en", { style: "currency", currency: c, maximumFractionDigits: dec, minimumFractionDigits: 0 }).format(v); }
    catch (e) { return c + " " + v.toFixed(dec); }
  }
  var RX = /₩\s?(\d{1,3}(?:,\d{3})+|\d+)(?:\s?[–-]\s?(\d{1,3}(?:,\d{3})+|\d+))?/g;

  function annotate(rates) {
    var r = rates[cur]; if (!r) return;
    document.querySelectorAll(".fx").forEach(function (n) { n.remove(); });
    var root = document.querySelector("main"); if (!root) return;
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        var p = n.parentNode;
        if (!p || /SCRIPT|STYLE|TEXTAREA|INPUT|OPTION/.test(p.nodeName) || (p.closest && p.closest(".fx,.nofx"))) return NodeFilter.FILTER_REJECT;
        return n.nodeValue.indexOf("₩") > -1 ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP;
      }
    });
    var nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (n) {
      var txt = n.nodeValue, out = document.createDocumentFragment(), last = 0, m; RX.lastIndex = 0;
      while ((m = RX.exec(txt))) {
        var a = +m[1].replace(/,/g, ""), b = m[2] ? +m[2].replace(/,/g, "") : null;
        if (!a) continue;
        out.appendChild(document.createTextNode(txt.slice(last, RX.lastIndex)));
        var s = document.createElement("span"); s.className = "fx";
        s.textContent = " (≈ " + fmt(a * r, cur) + (b ? "–" + fmt(b * r, cur) : "") + ")";
        s.title = "Approximate, at about " + fmt(10000 * r, cur) + " per ₩10,000. Rates change daily.";
        out.appendChild(s); last = RX.lastIndex;
      }
      if (last) { out.appendChild(document.createTextNode(txt.slice(last))); n.parentNode.replaceChild(out, n); }
    });
    var note = document.querySelector(".fx-rate"); if (note) note.textContent = "₩10,000 ≈ " + fmt(10000 * r, cur);
  }

  function picker() {
    var sel = document.querySelector(".cur-pick"); if (!sel) return;
    sel.innerHTML = CURS.map(function (c) { return '<option value="' + c + '"' + (c === cur ? " selected" : "") + ">" + c + "</option>"; }).join("");
    sel.addEventListener("change", function () { cur = sel.value; set(PREF, cur); annotate(rates); });
  }

  var cached = get(KEY), fresh = cached && (Date.now() - cached.t < 12 * 3600e3);
  var rates = (cached && cached.rates) || FALLBACK.rates;
  picker(); annotate(rates);
  if (!fresh && window.fetch) {
    fetch("https://open.er-api.com/v6/latest/KRW").then(function (r) { return r.json(); }).then(function (d) {
      if (d && d.rates && d.rates.USD) { set(KEY, { t: Date.now(), rates: d.rates }); rates = d.rates; annotate(rates); }
    }).catch(function () {});
  }
})();
