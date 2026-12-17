// Print out/print.html to PDF with Chromium, then lay real AcroForm fields
// (checkboxes and text boxes) over the drawn stand-ins, measured from the DOM.
// Fails if any page's live area overflows: page N must stay page N.
//
//   node make_pdf.mjs <output.pdf>

import { createRequire } from "node:module";
import { PDFDocument, PDFName, StandardFonts, rgb } from "pdf-lib";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
// Playwright is installed globally in this environment; CommonJS require finds it.
const { chromium } = createRequire(import.meta.url)("playwright");
const htmlPath = path.join(here, "..", "out", "print.html");
const outPdf = process.argv[2] || path.join(here, "..", "out", "OpenLayer-Tutorial.pdf");
const rawPdf = outPdf.replace(/\.pdf$/, ".raw.pdf");

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1000, height: 1200 } });
await page.emulateMedia({ media: "print" });
await page.goto("file://" + htmlPath, { waitUntil: "load" });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(250);

// Keep the bookmarks panel to parts and chapters: small box headings (h3)
// become plain divs (Chromium bookmarks every heading, ARIA ones included).
await page.evaluate(() => {
  document.querySelectorAll("h3").forEach((h) => {
    const d = document.createElement("div");
    for (const a of h.attributes) d.setAttribute(a.name, a.value);
    d.classList.add("h3");
    d.innerHTML = h.innerHTML; h.replaceWith(d);
  });
});
const report = await page.evaluate(() => {
  const pages = [...document.querySelectorAll("section.page")];
  const overflow = [];
  const fields = [];
  pages.forEach((pg, i) => {
    const pr = pg.getBoundingClientRect();
    for (const box of pg.querySelectorAll(".inner, .opener-body, .fit")) {
      if (box.scrollHeight > box.clientHeight + 1 || box.scrollWidth > box.clientWidth + 1) {
        overflow.push({ page: i + 1, cls: box.className, over: box.scrollHeight - box.clientHeight, overX: box.scrollWidth - box.clientWidth });
      }
    }
    for (const el of pg.querySelectorAll("[data-ff]")) {
      const r = el.getBoundingClientRect();
      fields.push({
        page: i, kind: el.dataset.ff, name: el.dataset.name, multiline: el.dataset.multiline === "1",
        dark: !!el.closest(".dark"),
        x: r.left - pr.left, y: r.top - pr.top, w: r.width, h: r.height,
      });
    }
  });
  // Pinned blocks (self-check, glance strip) are absolutely positioned, so flow
  // content can run underneath them without changing scrollHeight. Catch that.
  const overlap = [];
  pages.forEach((pg, i) => {
    for (const pin of pg.querySelectorAll(".selfcheck, .glance")) {
      const top = pin.getBoundingClientRect().top;
      for (const sib of pin.parentElement.children) {
        if (sib === pin || getComputedStyle(sib).position === "absolute") continue;
        for (const el of [sib, ...sib.querySelectorAll("*")]) {
          if (el.closest(".selfcheck, .glance")) continue;
          const r = el.getBoundingClientRect();
          if (r.height > 0 && r.bottom > top + 0.5) { overlap.push({ page: i + 1, pin: pin.className, el: el.className || el.tagName, by: Math.round(r.bottom - top) }); break; }
        }
      }
    }
  });
  overflow.push(...overlap);
  const fonts = [...document.fonts].filter((f) => f.status === "loaded").map((f) => f.family + " " + f.style);
  return { count: pages.length, pageW: pages[0].getBoundingClientRect().width, pageH: pages[0].getBoundingClientRect().height, overflow, fields, fonts };
});

console.log(`pages in HTML: ${report.count}; fonts loaded: ${[...new Set(report.fonts)].join(", ")}`);
if (report.overflow.length) {
  console.error("OVERFLOW:", JSON.stringify(report.overflow, null, 1));
  if (!process.env.ALLOW_OVERFLOW) { await browser.close(); process.exit(2); }
}

await page.pdf({ path: rawPdf, preferCSSPageSize: true, printBackground: true, outline: true, tagged: true });
await browser.close();

const pdf = await PDFDocument.load(fs.readFileSync(rawPdf));
const pdfPages = pdf.getPages();
if (pdfPages.length !== report.count) {
  console.error(`page count mismatch: HTML ${report.count}, PDF ${pdfPages.length}`);
  process.exit(3);
}
const { width: pw, height: ph } = pdfPages[0].getSize();
const sx = pw / report.pageW, sy = ph / report.pageH;
const form = pdf.getForm();
const helv = await pdf.embedFont(StandardFonts.Helvetica);
const seen = new Set();
for (const f of report.fields) {
  const name = f.name.replace(/\./g, "_");
  if (seen.has(name)) { console.error("duplicate field name", name); process.exit(4); }
  seen.add(name);
  const p = pdfPages[f.page];
  const x = f.x * sx, w = f.w * sx, h = f.h * sy, y = ph - (f.y + f.h) * sy;
  if (f.kind === "check") {
    const cb = form.createCheckBox(name);
    cb.addToPage(p, { x: x + 0.6, y: y + 0.6, width: w - 1.2, height: h - 1.2, borderWidth: 0, textColor: f.dark ? rgb(1, 0.85, 0.36) : rgb(0.12, 0.12, 0.12) });
  } else {
    const tf = form.createTextField(name);
    if (f.multiline) tf.enableMultiline();
    tf.addToPage(p, { x: x + 1, y: y + 0.8, width: w - 2, height: h - 1.6, borderWidth: 0, font: helv, textColor: f.dark ? rgb(0.95, 0.95, 0.95) : rgb(0.17, 0.17, 0.17), backgroundColor: undefined });
    tf.setFontSize(f.multiline ? 9 : 9.5);
  }
}
form.updateFieldAppearances(helv);
// Let viewers draw fields with their own appearance when they prefer to.
// Appearances are generated above; NeedAppearances would make some viewers redraw checkboxes with a font they lack.

pdf.setTitle("Layer by Layer: the illustrated OpenLayer tutorial (v0.50.0-beta)");
pdf.setAuthor("OpenLayer");
pdf.setSubject("Getting started with OpenLayer, the free, open-source plugin for Photoshop that drives a local ComfyUI, and how to use every tool.");
pdf.setKeywords(["OpenLayer", "ComfyUI", "plugin for Photoshop", "tutorial", "v0.50.0-beta"]);
pdf.setCreator("OpenLayer tutorial build (Chromium + pdf-lib)");
pdf.setProducer("pdf-lib");
pdf.setLanguage("en");
pdf.catalog.set(PDFName.of("PageMode"), PDFName.of("UseOutlines"));
fs.writeFileSync(outPdf, await pdf.save({ updateFieldAppearances: false }));
fs.unlinkSync(rawPdf);
console.log(`wrote ${outPdf}: ${pdfPages.length} pages, ${report.fields.length} form fields (${report.fields.filter((f) => f.kind === "check").length} checkboxes)`);
