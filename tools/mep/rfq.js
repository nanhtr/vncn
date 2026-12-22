// Thư mời chào giá gói MEP – PCCC (form CV VNCN E&C). Usage: node rfq.js "<Tên công ty>" out.docx
const fs = require('fs');
const { d, runs, P, C, cell, NOB } = require('./lib');
const { Document, Packer, AlignmentType, LevelFormat, Table, TableRow, WidthType, ExternalHyperlink, TextRun } = d;
const J = AlignmentType.JUSTIFIED, FL = { firstLine: 567 };
const TEN = process.argv[2];
const LINK = 'https://drive.google.com/drive/folders/1XHkphFKaMd6SJRzkpN3Vh4c8e4G3T-q5';

const W = [3900, 5171];
const header = new Table({ width: { size: 9071, type: WidthType.DXA }, columnWidths: W, layout: 'fixed', borders: NOB, rows: [
  new TableRow({ children: [
    cell([C('CÔNG TY VNCN E&C', { bold: true, after: 0 }), C('Số: ……/CV/NOXH-YS', { after: 0 }),
      C('V/v: Đề nghị báo giá hạng mục hệ thống Cơ điện – PCCC', { after: 0, size: 22 })], W[0]),
    cell([C('CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM', { bold: true, after: 0 }), C('Độc lập – Tự do – Hạnh phúc', { bold: true, after: 0 }),
      C('–––––––––––––––', { after: 60 }), C('Hà Nội, ngày …… tháng 12 năm 2026', { italics: true, after: 0 })], W[1]),
  ] })] });

const items = ['Hệ thống điện', 'Hệ thống điện nhẹ', 'Hệ thống cấp thoát nước', 'Hệ thống điều hòa không khí, thông gió',
  'Hệ thống tăng áp, hút khói', 'Vật tư chống cháy lan', 'Hệ thống phòng cháy chữa cháy (PCCC)', 'Thang máy',
  'Thẻ từ thang máy, camera thang máy', 'Chiếu sáng ngoài nhà', 'Trạm xử lý nước thải'];
const bg = ['Bảng đơn giá chi tiết theo khối lượng BOQ trong hồ sơ;', 'Chủng loại, thương hiệu, xuất xứ vật tư, thiết bị chính;',
  'Tiến độ thi công và thời gian huy động nhân lực, thiết bị;', 'Điều kiện thanh toán (hai bên đàm phán khi ký kết hợp đồng);',
  'Thời gian hiệu lực của báo giá;', 'Hồ sơ năng lực và các dự án tương tự đã thực hiện.'];

const numbering = { config: [{ reference: 'n', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
  style: { paragraph: { indent: { left: 1134, hanging: 567 } } } }] }] };

const W2 = [4300, 4771];
const sign = new Table({ width: { size: 9071, type: WidthType.DXA }, columnWidths: W2, layout: 'fixed', borders: NOB, rows: [
  new TableRow({ cantSplit: true, children: [
    cell([P('Nơi nhận:', { bold: true, italics: true, after: 0, align: AlignmentType.LEFT }),
      P('- Như trên;', { after: 0, size: 22, align: AlignmentType.LEFT }),
      P('- PGĐ, TGĐ phụ trách (b/c);', { after: 0, size: 22, align: AlignmentType.LEFT }),
      P('- Lưu: VT, BĐH.', { after: 0, size: 22, align: AlignmentType.LEFT })], W2[0]),
    cell([C('CÔNG TY CP VNCN E&C', { bold: true, after: 0 })], W2[1]),
  ] })] });

const children = [
  header, P('', { after: 120 }),
  C('Kính gửi: ' + TEN, { bold: true, size: 26, after: 180 }),
  P('Căn cứ nhu cầu triển khai thi công Dự án Xây dựng nhà ở cho lực lượng vũ trang Công an nhân dân tại ô đất C3-ODK3 và C3-ODK4 thuộc phân khu đô thị H2-4, phường Yên Sở, thành phố Hà Nội;', { indent: FL, align: J }),
  P('Căn cứ kế hoạch lựa chọn nhà thầu và tiến độ triển khai thi công thực tế tại công trường.', { indent: FL, align: J }),
  P('Hiện nay, Công ty CP Đầu tư Xây dựng và Kỹ thuật VNCN E&C có nhu cầu triển khai hạng mục cung cấp, lắp đặt hệ thống Cơ điện – PCCC tòa CT1.2 và tòa CT2 (CT2.1, CT2.2, CT2.3) phục vụ thi công Dự án. Kính đề nghị Quý Công ty nghiên cứu và gửi báo giá cho các hạng mục công việc sau:', { indent: FL, align: J, before: 60 }),
  ...items.map(t => P(t + (t === items[items.length - 1] ? '.' : ';'), { numbering: { reference: 'n', level: 0 }, align: J, after: 20 })),
  P('Phạm vi, khối lượng và yêu cầu kỹ thuật chi tiết của các hạng mục trên theo hồ sơ (thuyết minh, bản vẽ, khối lượng BOQ, chỉ dẫn kỹ thuật) tại đường link:', { indent: FL, align: J, before: 60 }),
  new d.Paragraph({ indent: FL, spacing: { after: 60 }, children: [new ExternalHyperlink({ link: LINK, children: [new TextRun({ text: LINK, font: 'Times New Roman', size: 24, color: '0563C1', underline: {} })] })] }),
  P('Báo giá của Quý Công ty gồm:', { indent: FL, align: J }),
  ...bg.map(t => P('- ' + t, { indent: FL, align: J, after: 20 })),
  P('Đề nghị Quý Công ty gửi báo giá về Công ty CP VNCN E&C trước ngày [……]/[……]/2026.', { indent: FL, align: J, before: 60 }),
  P('Rất mong nhận được sự hợp tác của Quý Công ty.', { indent: FL, align: J, keepNext: true }),
  P('Trân trọng cảm ơn./.', { indent: FL, align: J, after: 240, keepNext: true }),
  sign,
];

const doc = new Document({ creator: 'BCH Yên Sở', styles: { default: { document: { run: { font: 'Times New Roman', size: 24 } } } }, numbering,
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1701, right: 1134 } } }, children }] });
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[3], b); console.log('ok', TEN); });
