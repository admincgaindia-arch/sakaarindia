/* SAKAAR-RECEIPT-LIB v1 */

const W = {"Times-Roman": [250, 333, 408, 500, 500, 833, 778, 180, 333, 333, 500, 564, 250, 333, 250, 278, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 278, 278, 564, 564, 564, 444, 921, 722, 667, 667, 722, 611, 556, 722, 722, 333, 389, 722, 611, 889, 722, 722, 556, 722, 667, 556, 611, 722, 722, 944, 722, 722, 611, 333, 278, 333, 469, 500, 333, 444, 500, 444, 500, 444, 333, 500, 500, 278, 278, 500, 278, 778, 500, 500, 500, 500, 333, 389, 278, 500, 500, 722, 500, 500, 444, 480, 200, 480, 541], "Times-Bold": [250, 333, 555, 500, 500, 1000, 833, 278, 333, 333, 500, 570, 250, 333, 250, 278, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 333, 333, 570, 570, 570, 500, 930, 722, 667, 722, 722, 667, 611, 778, 778, 389, 500, 778, 667, 944, 722, 778, 611, 778, 722, 556, 667, 722, 722, 1000, 722, 722, 667, 333, 278, 333, 581, 500, 333, 500, 556, 444, 556, 444, 333, 500, 556, 278, 333, 556, 278, 833, 556, 500, 556, 556, 444, 389, 333, 556, 500, 722, 500, 500, 444, 394, 220, 394, 520], "Times-Italic": [250, 333, 420, 500, 500, 833, 778, 214, 333, 333, 500, 675, 250, 333, 250, 278, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 333, 333, 675, 675, 675, 500, 920, 611, 611, 667, 722, 611, 611, 722, 722, 333, 444, 667, 556, 833, 667, 722, 611, 722, 611, 500, 556, 722, 611, 833, 611, 556, 556, 389, 278, 389, 422, 500, 333, 500, 500, 444, 500, 444, 278, 500, 500, 278, 278, 444, 278, 722, 500, 500, 500, 500, 389, 389, 278, 500, 444, 667, 444, 444, 389, 400, 275, 400, 541]};
const LOGO_B64 = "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";
function buildReceiptPdf(d) {
  const enc = s => String(s == null ? '' : s).replace(/[^\x20-\x7E]/g, '').replace(/\\/g, '\\\\').replace(/\(/g, '\\(').replace(/\)/g, '\\)');
  const clean = s => String(s == null ? '' : s).replace(/[^\x20-\x7E]/g, '');
  const tw = (s, f, sz) => { const a = W[f]; let t = 0; for (const ch of clean(s)) { const c = ch.charCodeAt(0); t += (c >= 32 && c <= 126) ? a[c - 32] : 500; } return t * sz / 1000; };
  const FN = { 'Times-Roman': 'F1', 'Times-Bold': 'F2', 'Times-Italic': 'F3' };
  let ops = [];
  const rgb = (r, g, b) => (r / 255).toFixed(3) + ' ' + (g / 255).toFixed(3) + ' ' + (b / 255).toFixed(3);
  const MAROON = rgb(110, 16, 26), NAVY = rgb(27, 42, 74), GREY = rgb(85, 85, 85), GOLD = rgb(176, 138, 62), INK = rgb(25, 25, 25);
  const text = (s, x, y, f = 'Times-Roman', sz = 11, col = INK, align = 'l', cs = 0) => {
    let w = tw(s, f, sz) + cs * Math.max(clean(s).length - 1, 0);
    if (align === 'c') x -= w / 2; else if (align === 'r') x -= w;
    ops.push('BT ' + col + ' rg /' + FN[f] + ' ' + sz + ' Tf ' + cs + ' Tc ' + x.toFixed(2) + ' ' + y.toFixed(2) + ' Td (' + enc(s) + ') Tj ET');
    return w;
  };
  const line = (x1, y1, x2, y2, col = GOLD, lw = 0.6, dash = '') => ops.push('q ' + col + ' RG ' + lw + ' w ' + (dash ? '[' + dash + '] 0 d ' : '') + x1 + ' ' + y1 + ' m ' + x2 + ' ' + y2 + ' l S Q');
  const rect = (x, y, w, h, col = MAROON, lw = 1) => ops.push('q ' + col + ' RG ' + lw + ' w ' + x + ' ' + y + ' ' + w + ' ' + h + ' re S Q');
  const fillRect = (x, y, w, h, col) => ops.push('q ' + col + ' rg ' + x + ' ' + y + ' ' + w + ' ' + h + ' re f Q');
  const wrap = (s, f, sz, maxw) => { const words = clean(s).split(/\s+/); let out = [], cur = ''; for (const wd of words) { const t = cur ? cur + ' ' + wd : wd; if (tw(t, f, sz) > maxw && cur) { out.push(cur); cur = wd; } else cur = t; } if (cur) out.push(cur); return out; };
  // filled field: label then value on a dotted rule
  const field = (label, value, x, y, x2, lf = 'Times-Roman') => {
    const lw = text(label, x, y, lf, 11.5, INK);
    const vx = x + lw + 6;
    line(vx, y - 2.5, x2, y - 2.5, GREY, 0.5, '0.8 2');
    text(value || '-', vx + 3, y + 0.5, 'Times-Bold', 12, NAVY);
  };
  const L = 50, R = 545;
  // borders
  rect(28, 28, 539, 786, MAROON, 2.2); rect(33, 33, 529, 776, MAROON, 0.7);
  // header
  ops.push('q 74 0 0 74 ' + L + ' 715 cm /Im1 Do Q');
  const cx = 338;
  text('SAKAAR INDIA DEVELOPMENT & EMPOWERMENT COUNCIL', cx, 772, 'Times-Bold', 13.5, MAROON, 'c', 0.3);
  text('(A not-for-profit Company licensed under Section 8 of the Companies Act, 2013)', cx, 756, 'Times-Italic', 9.5, GREY, 'c');
  text('Regd. Office: Kh. No. 721, Gali No. 01, Near Kia Bazar, Burari, New Delhi - 110084', cx, 743, 'Times-Roman', 9.5, GREY, 'c');
  text('CIN U88900DC2026NPL473044  |  PAN ABUCS3399G  |  CSR-1 CSR00122134', cx, 730, 'Times-Roman', 9.5, GREY, 'c');
  text('admin.sidec@gmail.com  |  +91 85100 97300  |  www.sakaarindia.org', cx, 717, 'Times-Roman', 9.5, GREY, 'c');
  line(L, 700, R, 700, GOLD, 1.6); line(L, 697, R, 697, GOLD, 0.6);
  // title
  text('DONATION RECEIPT', 297.5, 672, 'Times-Bold', 17, NAVY, 'c', 2.2);
  rect(L, 625, R - L, 30, MAROON, 0.6); fillRect(L + 0.3, 625.3, R - L - 0.6, 29.4, rgb(251, 246, 236));
  text('Receipt No.', L + 10, 636, 'Times-Roman', 11, GREY); text(d.receipt_no, L + 72, 636, 'Times-Bold', 12.5, MAROON);
  text('Date', 400, 636, 'Times-Roman', 11, GREY); text(d.date, R - 10, 636, 'Times-Bold', 12.5, MAROON, 'r');
  let y = 595;
  field('Received with thanks from', d.name, L, y, R); y -= 30;
  const addr = wrap(d.address || '-', 'Times-Bold', 12, R - L - 60);
  field('Address', addr[0], L, y, R); y -= 22;
  for (const a of addr.slice(1, 3)) { line(L + 50, y - 2.5, R, y - 2.5, GREY, 0.5, '0.8 2'); text(a, L + 53, y + 0.5, 'Times-Bold', 12, NAVY); y -= 22; }
  y -= 8;
  field('PAN', d.pan, L, y, 290); field('Mobile', d.phone, 305, y, R); y -= 30;
  field('E-mail', d.email, L, y, R); y -= 30;
  field('the sum of Rupees', d.words, L, y, R); y -= 30;
  field('by', d.mode, L, y, 300); field('Ref. No.', d.ref, 312, y, R); y -= 30;
  field('dated', d.date, L, y, 240); field('Purpose', 'Donation towards the charitable objects', 252, y, R); y -= 34;
  // amount box + signature
  rect(L, y - 40, 165, 36, NAVY, 1.4);
  text('Rs. ' + d.amount_fmt + '/-', L + 82.5, y - 27, 'Times-Bold', 17, NAVY, 'c');
  text('For SAKAAR India Development', R, y - 10, 'Times-Bold', 11, INK, 'r');
  text('& Empowerment Council', R, y - 24, 'Times-Bold', 11, INK, 'r');
  text('Authorised Signatory', R, y - 70, 'Times-Roman', 11, INK, 'r');
  line(R - 140, y - 58, R, y - 58, GREY, 0.5);
  y -= 100;
  // 80G box
  line(L, y, R, y, GOLD, 0.8); y -= 16;
  text('TAX BENEFIT UNDER 80G', L, y, 'Times-Bold', 10.5, MAROON, 'l', 0.8); y -= 14;
  const notes = [
    'SAKAAR holds provisional approval under Section 354(4) of the Income-tax Act, 2025 (corresponding to former Section 80G), URN ABUCS3399GF20261 dated 10.08.2026, valid for tax years 2026-27 to 2028-29. 12A URN ABUCS3399GE20261.',
    'The certificate of donation in Form 10BE will be issued after Form 10BD is filed with the Income-tax Department. PAN is necessary for the donation to be reported. Cash donations above Rs. 2,000 are not eligible for deduction.',
    'No goods or services have been provided to the donor in return for this donation. Foreign contributions are not accepted.' + (d.source === 'online' ? ' Received online through Razorpay, Payment ID ' + clean(d.ref) + '.' : ' Subject to realisation of cheque / DD.')
  ];
  for (const n of notes) { for (const l of wrap(n, 'Times-Roman', 9.5, R - L)) { text(l, L, y, 'Times-Roman', 9.5, GREY); y -= 12; } y -= 4; }
  // footer
  line(L, 70, R, 70, GOLD, 0.6);
  text('This receipt is issued electronically from the records of SAKAAR and is valid without a physical signature.', 297.5, 56, 'Times-Italic', 9, GREY, 'c');
  text('Verify registrations at www.sakaarindia.org/legal.html  |  Receipt queries: admin.sidec@gmail.com', 297.5, 44, 'Times-Italic', 9, GREY, 'c');
  const content = ops.join('\n');
  const img = Buffer.from(LOGO_B64, 'base64');
  const objs = [];
  objs[1] = '<< /Type /Catalog /Pages 2 0 R >>';
  objs[2] = '<< /Type /Pages /Kids [3 0 R] /Count 1 >>';
  objs[3] = '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R /F2 5 0 R /F3 6 0 R >> /XObject << /Im1 7 0 R >> >> /Contents 8 0 R >>';
  objs[4] = '<< /Type /Font /Subtype /Type1 /BaseFont /Times-Roman /Encoding /WinAnsiEncoding >>';
  objs[5] = '<< /Type /Font /Subtype /Type1 /BaseFont /Times-Bold /Encoding /WinAnsiEncoding >>';
  objs[6] = '<< /Type /Font /Subtype /Type1 /BaseFont /Times-Italic /Encoding /WinAnsiEncoding >>';
  const parts = [Buffer.from('%PDF-1.4\n%\xE2\xE3\xCF\xD3\n', 'latin1')];
  let off = parts[0].length; const xref = [];
  const push = (b) => { parts.push(b); off += b.length; };
  for (let i = 1; i <= 8; i++) {
    xref[i] = off;
    if (i === 7) { push(Buffer.from('7 0 obj\n<< /Type /XObject /Subtype /Image /Width 150 /Height 150 /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ' + img.length + ' >>\nstream\n', 'latin1')); push(img); push(Buffer.from('\nendstream\nendobj\n', 'latin1')); }
    else if (i === 8) { const c = Buffer.from(content, 'latin1'); push(Buffer.from('8 0 obj\n<< /Length ' + c.length + ' >>\nstream\n', 'latin1')); push(c); push(Buffer.from('\nendstream\nendobj\n', 'latin1')); }
    else push(Buffer.from(i + ' 0 obj\n' + objs[i] + '\nendobj\n', 'latin1'));
  }
  const xo = off;
  let x = 'xref\n0 9\n0000000000 65535 f \n'; for (let i = 1; i <= 8; i++) x += String(xref[i]).padStart(10, '0') + ' 00000 n \n';
  x += 'trailer\n<< /Size 9 /Root 1 0 R /Info << /Title (SAKAAR Donation Receipt ' + enc(d.receipt_no) + ') /Producer (SAKAAR Receipts) >> >>\nstartxref\n' + xo + '\n%%EOF';
  push(Buffer.from(x, 'latin1'));
  return Buffer.concat(parts).toString('base64');
}
function inrWords(n) {
  n = Math.floor(Number(n) || 0);
  const a = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen'];
  const b = ['', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty', 'Seventy', 'Eighty', 'Ninety'];
  const two = x => x < 20 ? a[x] : b[Math.floor(x / 10)] + (x % 10 ? ' ' + a[x % 10] : '');
  const three = x => (x >= 100 ? a[Math.floor(x / 100)] + ' Hundred' + (x % 100 ? ' ' : '') : '') + (x % 100 ? two(x % 100) : '');
  if (n === 0) return 'Zero';
  let s = ''; const cr = Math.floor(n / 1e7); n %= 1e7; const lk = Math.floor(n / 1e5); n %= 1e5; const th = Math.floor(n / 1000); n %= 1000;
  if (cr) s += three(cr) + ' Crore '; if (lk) s += two(lk) + ' Lakh '; if (th) s += two(th) + ' Thousand '; if (n) s += three(n);
  return s.trim();
}
function inrFmt(n) { n = Math.round(Number(n) || 0); const s = String(n); if (s.length <= 3) return s; const last = s.slice(-3); const rest = s.slice(0, -3).replace(/\B(?=(\d{2})+(?!\d))/g, ','); return rest + ',' + last; }
