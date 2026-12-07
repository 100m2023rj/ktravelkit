// A small PDF writer for one-page documents: Helvetica text, filled boxes, lines and JPEG images.
// Coordinates are in points from the TOP-left corner (A4 = 595 x 842).
import { W } from "./pdfmetrics.js";

const enc = new TextEncoder();
// Unicode -> WinAnsi (the encoding of the standard Helvetica fonts).
const WIN = { 0x20ac: 128, 0x201a: 130, 0x192: 131, 0x201e: 132, 0x2026: 133, 0x2020: 134, 0x2021: 135, 0x2c6: 136, 0x2030: 137, 0x160: 138, 0x2039: 139, 0x152: 140, 0x17d: 142,
  0x2018: 145, 0x2019: 146, 0x201c: 147, 0x201d: 148, 0x2022: 149, 0x2013: 150, 0x2014: 151, 0x2dc: 152, 0x2122: 153, 0x161: 154, 0x203a: 155, 0x153: 156, 0x17e: 158, 0x178: 159 };
const SUB = { "₩": "KRW ", "→": "->", "←": "<-", "↔": "<->", "×": "x", "✓": "", "·": "·" };
export function winAnsi(s) {
  const out = [];
  for (const ch of String(s ?? "")) {
    if (SUB[ch] !== undefined && SUB[ch] !== ch) { for (const c of SUB[ch]) out.push(c.charCodeAt(0)); continue; }
    const c = ch.codePointAt(0);
    if (c === 9) out.push(32);
    else if ((c >= 32 && c < 127) || (c >= 160 && c <= 255)) out.push(c);
    else if (WIN[c]) out.push(WIN[c]);
    else out.push(63); // "?"
  }
  return out;
}
const FONT = { r: "Helvetica", b: "Helvetica-Bold" };
export function width(s, size, bold) { const w = W[FONT[bold ? "b" : "r"]]; return winAnsi(s).reduce((t, c) => t + (w[c] || 556), 0) * size / 1000; }
export function wrap(s, size, bold, maxW) {
  const lines = [];
  for (const para of String(s ?? "").split(/\r?\n/)) {
    let line = "";
    for (const word of para.split(/ +/)) {
      const t = line ? line + " " + word : word;
      if (width(t, size, bold) <= maxW || !line) {
        if (width(t, size, bold) > maxW && !line) { // one very long word: cut it
          let cut = ""; for (const ch of word) { if (width(cut + ch, size, bold) > maxW) { lines.push(cut); cut = ""; } cut += ch; } line = cut;
        } else line = t;
      } else { lines.push(line); line = word; }
    }
    lines.push(line);
  }
  return lines;
}
const pstr = (s) => "(" + winAnsi(s).map((c) => (c === 40 || c === 41 || c === 92 ? "\\" + String.fromCharCode(c) : c < 32 || c > 126 ? "\\" + c.toString(8).padStart(3, "0") : String.fromCharCode(c))).join("") + ")";
const n = (x) => (Math.round(x * 100) / 100).toString();
export function rgb(hex) { const m = /^#?([0-9a-f]{6})$/i.exec(hex || ""); const v = m ? parseInt(m[1], 16) : 0; return [(v >> 16) / 255, ((v >> 8) & 255) / 255, (v & 255) / 255]; }

// JPEG size from the SOF marker.
export function jpegInfo(b) {
  if (!(b[0] === 0xff && b[1] === 0xd8)) return null;
  let i = 2;
  while (i < b.length) {
    if (b[i] !== 0xff) { i++; continue; }
    const m = b[i + 1], len = (b[i + 2] << 8) | b[i + 3];
    if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return { h: (b[i + 5] << 8) | b[i + 6], w: (b[i + 7] << 8) | b[i + 8], comps: b[i + 9] };
    i += 2 + len;
  }
  return null;
}

export class Doc {
  constructor(w = 595.28, h = 841.89) { this.W = w; this.H = h; this.ops = []; this.imgs = []; }
  color(hex, stroke) { const [r, g, b] = rgb(hex); this.ops.push(`${n(r)} ${n(g)} ${n(b)} ${stroke ? "RG" : "rg"}`); }
  rect(x, y, w, h, fill, radius = 0) {
    this.color(fill); const Y = this.H - y - h;
    if (!radius) { this.ops.push(`${n(x)} ${n(Y)} ${n(w)} ${n(h)} re f`); return; }
    const r = Math.min(radius, w / 2, h / 2), k = r * 0.5523;
    this.ops.push(`${n(x + r)} ${n(Y)} m ${n(x + w - r)} ${n(Y)} l ${n(x + w - r + k)} ${n(Y)} ${n(x + w)} ${n(Y + r - k)} ${n(x + w)} ${n(Y + r)} c ${n(x + w)} ${n(Y + h - r)} l ${n(x + w)} ${n(Y + h - r + k)} ${n(x + w - r + k)} ${n(Y + h)} ${n(x + w - r)} ${n(Y + h)} c ${n(x + r)} ${n(Y + h)} l ${n(x + r - k)} ${n(Y + h)} ${n(x)} ${n(Y + h - r + k)} ${n(x)} ${n(Y + h - r)} c ${n(x)} ${n(Y + r)} l ${n(x)} ${n(Y + r - k)} ${n(x + r - k)} ${n(Y)} ${n(x + r)} ${n(Y)} c f`);
  }
  line(x1, y1, x2, y2, hex = "#dddddd", w = 0.8, dash) {
    this.color(hex, true); this.ops.push(`${n(w)} w ${dash ? "[" + dash + "] 0 d " : ""}${n(x1)} ${n(this.H - y1)} m ${n(x2)} ${n(this.H - y2)} l S${dash ? " [] 0 d" : ""}`);
  }
  // y = top of the text line box; returns the y below the text.
  text(x, y, s, { size = 10, bold = false, color = "#1f1b1a", align = "left", maxW = 0, lead = 1.35 } = {}) {
    const lines = maxW ? wrap(s, size, bold, maxW) : [String(s ?? "")];
    this.color(color);
    lines.forEach((ln, i) => {
      let X = x; const wd = width(ln, size, bold);
      if (align === "right") X = x - wd; else if (align === "center") X = x - wd / 2;
      const base = this.H - (y + size * 0.82 + i * size * lead);
      this.ops.push(`BT /${bold ? "F2" : "F1"} ${n(size)} Tf ${n(X)} ${n(base)} Td ${pstr(ln)} Tj ET`);
    });
    return y + lines.length * size * lead;
  }
  image(bytes, x, y, w, h) {
    const info = jpegInfo(bytes); if (!info) return false;
    if (!h) h = w * info.h / info.w;
    if (!w) w = h * info.w / info.h;
    const name = "Im" + (this.imgs.length + 1);
    this.imgs.push({ name, bytes, info });
    this.ops.push(`q ${n(w)} 0 0 ${n(h)} ${n(x)} ${n(this.H - y - h)} cm /${name} Do Q`);
    return { w, h };
  }
  bytes(title = "Document") {
    const objs = []; // each: Uint8Array parts
    const add = (parts) => { objs.push(parts); return objs.length; };
    const content = enc.encode(this.ops.join("\n"));
    const fonts = [add([`<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>`]), add([`<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>`])];
    const imgRefs = this.imgs.map((im) => add([`<< /Type /XObject /Subtype /Image /Width ${im.info.w} /Height ${im.info.h} /ColorSpace /${im.info.comps === 1 ? "DeviceGray" : im.info.comps === 4 ? "DeviceCMYK" : "DeviceRGB"} /BitsPerComponent 8 /Filter /DCTDecode${im.info.comps === 4 ? " /Decode [1 0 1 0 1 0 1 0]" : ""} /Length ${im.bytes.length} >>\nstream\n`, im.bytes, "\nendstream"]));
    const cont = add([`<< /Length ${content.length} >>\nstream\n`, content, "\nendstream"]);
    const pagesId = objs.length + 2;
    const page = add([`<< /Type /Page /Parent ${pagesId} 0 R /MediaBox [0 0 ${n(this.W)} ${n(this.H)}] /Contents ${cont} 0 R /Resources << /Font << /F1 ${fonts[0]} 0 R /F2 ${fonts[1]} 0 R >>${imgRefs.length ? " /XObject << " + this.imgs.map((im, i) => `/${im.name} ${imgRefs[i]} 0 R`).join(" ") + " >>" : ""} >> >>`]);
    add([`<< /Type /Pages /Kids [${page} 0 R] /Count 1 >>`]);
    const info = add([`<< /Title ${pstr(title)} /Producer (K-Travel Kit) >>`]);
    const cat = add([`<< /Type /Catalog /Pages ${pagesId} 0 R >>`]);
    const chunks = [enc.encode("%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")]; let off = chunks[0].length; const xref = [];
    objs.forEach((parts, i) => {
      xref.push(off);
      const bs = [enc.encode(`${i + 1} 0 obj\n`), ...parts.map((p) => (typeof p === "string" ? enc.encode(p) : p)), enc.encode("\nendobj\n")];
      bs.forEach((b) => { chunks.push(b); off += b.length; });
    });
    const tail = `xref\n0 ${objs.length + 1}\n0000000000 65535 f \n` + xref.map((o) => String(o).padStart(10, "0") + " 00000 n \n").join("") + `trailer\n<< /Size ${objs.length + 1} /Root ${cat} 0 R /Info ${info} 0 R >>\nstartxref\n${off}\n%%EOF\n`;
    chunks.push(enc.encode(tail));
    const out = new Uint8Array(chunks.reduce((t, c) => t + c.length, 0)); let p = 0; chunks.forEach((c) => { out.set(c, p); p += c.length; });
    return out;
  }
}
