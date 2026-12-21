// Shared helpers: VNCN contract/letter builder (docx-js)
const d = require('docx');
const { Paragraph, TextRun, AlignmentType, LevelFormat, Table, TableRow, TableCell,
  WidthType, BorderStyle, Footer, PageNumber, TabStopType, VerticalAlign } = d;

const FONT = 'Times New Roman';
const SZ = 24; // 12pt

// Split text, highlight [ ... ] blanks (negotiable) in yellow
function runs(text, o = {}) {
  const out = [];
  const parts = String(text).split(/(\[[^\]]*\]|\*\*[^*]+\*\*)/);
  for (const p of parts) {
    if (!p) continue;
    if (p.startsWith('[') && p.endsWith(']')) {
      out.push(new TextRun({ text: p, font: FONT, size: o.size || SZ, bold: o.bold, italics: o.italics, highlight: o.noHL ? undefined : 'yellow' }));
    } else if (p.startsWith('**') && p.endsWith('**')) {
      out.push(new TextRun({ text: p.slice(2, -2), font: FONT, size: o.size || SZ, bold: true, italics: o.italics }));
    } else {
      out.push(new TextRun({ text: p, font: FONT, size: o.size || SZ, bold: o.bold, italics: o.italics, allCaps: o.caps }));
    }
  }
  return out;
}

const SP = { before: 0, after: 60, line: 276 }; // 1.15

function P(text, o = {}) {
  return new Paragraph({
    alignment: o.align || AlignmentType.JUSTIFIED,
    spacing: { before: o.before ?? SP.before, after: o.after ?? SP.after, line: o.line || SP.line },
    indent: o.indent,
    keepNext: o.keepNext,
    children: Array.isArray(text) ? text : runs(text, o),
    numbering: o.numbering,
    pageBreakBefore: o.pageBreak,
  });
}
const C = (t, o = {}) => P(t, { ...o, align: AlignmentType.CENTER });

const NONE = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const NOB = { top: NONE, bottom: NONE, left: NONE, right: NONE, insideHorizontal: NONE, insideVertical: NONE };
const LINE = { style: BorderStyle.SINGLE, size: 4, color: '000000' };
const ALLB = { top: LINE, bottom: LINE, left: LINE, right: LINE, insideHorizontal: LINE, insideVertical: LINE };

function cell(children, w, o = {}) {
  return new TableCell({
    width: { size: w, type: WidthType.DXA },
    borders: o.borders || { top: NONE, bottom: NONE, left: NONE, right: NONE },
    verticalAlign: o.vAlign || VerticalAlign.TOP,
    columnSpan: o.span,
    shading: o.shade ? { fill: o.shade, type: 'clear', color: 'auto' } : undefined,
    margins: { top: 40, bottom: 40, left: 80, right: 80 },
    children: Array.isArray(children) ? children : [children],
  });
}

// Grid table with borders: header row bold centered
function grid(widths, header, rows, o = {}) {
  const b = { top: LINE, bottom: LINE, left: LINE, right: LINE };
  const mk = (txt, i, bold, center) => cell(
    P(txt, { bold, align: center ? AlignmentType.CENTER : (o.aligns && o.aligns[i]) || AlignmentType.LEFT, after: 0, line: 252 }),
    widths[i], { borders: b, vAlign: VerticalAlign.CENTER, shade: bold && center ? 'E7E6E6' : undefined });
  const trs = [new TableRow({ tableHeader: true, cantSplit: true, children: header.map((h, i) => mk(h, i, true, true)) })];
  for (const r of rows) {
    if (r.span) {
      trs.push(new TableRow({ cantSplit: true, children: [cell(P(r.text, { bold: true, after: 0 }), widths.reduce((a, c) => a + c, 0), { borders: b, span: widths.length, shade: 'F2F2F2' })] }));
    } else {
      trs.push(new TableRow({ cantSplit: true, children: r.map((t, i) => mk(t, i, r.bold, false)) }));
    }
  }
  return new Table({ width: { size: widths.reduce((a, c) => a + c, 0), type: WidthType.DXA }, columnWidths: widths, layout: 'fixed', rows: trs });
}

module.exports = { d, runs, P, C, cell, grid, NOB, ALLB, NONE, FONT, SZ };
