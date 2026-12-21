// Công văn VNCN E&C gửi KD: chuẩn bị triển khai thi công hệ thống cơ điện
const fs = require('fs');
const { d, runs, P, C, cell, NOB } = require('./lib');
const { Document, Packer, AlignmentType, LevelFormat, Table, TableRow, WidthType } = d;
const J = AlignmentType.JUSTIFIED;
const FL = { firstLine: 567 };

const W = [3900, 5171]; // text width 9071 (A4, left 3 cm, right 2 cm)
const header = new Table({ width: { size: 9071, type: WidthType.DXA }, columnWidths: W, layout: 'fixed', borders: NOB, rows: [
  new TableRow({ children: [
    cell([C('CÔNG TY VNCN E&C', { bold: true, after: 0 }), C('Số: ……/CV/NOXH-YS', { after: 0 }),
      C('V/v: Chuẩn bị thi công hệ thống cơ điện (MEP) – PCCC', { after: 0, size: 22 })], W[0]),
    cell([C('CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM', { bold: true, after: 0 }), C('Độc lập – Tự do – Hạnh phúc', { bold: true, after: 0 }),
      C('–––––––––––––––', { after: 60 }), C('Hà Nội, ngày …… tháng 12 năm 2026', { italics: true, after: 0 })], W[1]),
  ] })] });

const items = [
  ['Nhân sự', 'Bố trí chỉ huy trưởng và kỹ sư các bộ môn điện, điện nhẹ, cấp thoát nước, điều hòa thông gió, phòng cháy chữa cháy, cán bộ an toàn có chứng chỉ phù hợp; gửi danh sách, sơ đồ tổ chức hiện trường kèm chứng chỉ hành nghề.'],
  ['Hồ sơ thiết kế', 'Nghiên cứu hồ sơ thiết kế kỹ thuật phần cơ điện đã cung cấp kèm thư mời chào giá; báo cáo bằng văn bản các sai sót, thiếu sót, xung đột (nếu có); lập bản vẽ triển khai, bản vẽ phối hợp tổng hợp kỹ thuật với kết cấu, kiến trúc.'],
  ['Công tác chờ trong kết cấu', 'Phối hợp với nhà thầu kết cấu lập bản vẽ ống chờ, ống lồng (sleeve), hộp chờ, chi tiết chôn sẵn, tiếp địa cho các sàn sắp thi công; chuẩn bị nhân lực, vật tư để lắp đặt theo tiến độ đổ bê tông từng sàn, không để ảnh hưởng tiến độ kết cấu.'],
  ['Vật tư, thiết bị', 'Lập kế hoạch trình duyệt và cung ứng vật tư, thiết bị theo Hồ sơ thiết kế; ưu tiên thiết bị có thời gian đặt hàng dài (máy biến áp, máy phát điện, tủ điện hạ thế, thang máy, máy bơm, quạt); vật tư phải có nguồn gốc xuất xứ, CO, CQ đầy đủ.'],
  ['Biện pháp và tiến độ', 'Lập biện pháp thi công, tiến độ chi tiết theo từng khối CT1.2, CT2.1, CT2.2, CT2.3 phù hợp tiến độ chung của Dự án; kế hoạch huy động nhân lực, máy móc, thiết bị.'],
  ['An toàn và mặt bằng', 'Chuẩn bị hồ sơ an toàn lao động, danh sách công nhân, chứng chỉ huấn luyện an toàn, bảo hiểm; đăng ký nhu cầu mặt bằng kho, lán trại, điện nước thi công để Ban chỉ huy công trường bố trí; tuân thủ nội quy Công trường.'],
];

const numbering = { config: [{ reference: 'cv', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
  style: { paragraph: { indent: { left: 567, hanging: 567 } } } }] }] };

const W2 = [4300, 4771];
const sign = new Table({ width: { size: 9071, type: WidthType.DXA }, columnWidths: W2, layout: 'fixed', borders: NOB, rows: [
  new TableRow({ children: [
    cell([P('Nơi nhận:', { bold: true, italics: true, after: 0, align: AlignmentType.LEFT }),
      P('- Như trên;', { after: 0, size: 22, align: AlignmentType.LEFT }),
      P('- PGĐ, TGĐ phụ trách (b/c);', { after: 0, size: 22, align: AlignmentType.LEFT }),
      P('- Lưu: VT, BĐH.', { after: 0, size: 22, align: AlignmentType.LEFT })], W2[0]),
    cell([C('CÔNG TY CP VNCN E&C', { bold: true, after: 0 })], W2[1]),
  ] })] });

const children = [
  header,
  P('', { after: 120 }),
  C('Kính gửi: Công ty Cổ phần Xây dựng & Kỹ thuật KD Việt Nam', { bold: true, size: 26, after: 180 }),
  P('Căn cứ kết quả chào giá gói thầu hệ thống cơ điện (MEP) – PCCC khối nhà ở xã hội CT1.2 và CT2 (CT2.1, CT2.2, CT2.3), Dự án Xây dựng nhà ở cho lực lượng vũ trang Công an nhân dân tại ô đất C3-ODK3 và C3-ODK4, phường Yên Sở, thành phố Hà Nội;', { indent: FL, align: J }),
  P('Căn cứ tiến độ thi công thực tế tại Công trường.', { indent: FL, align: J }),
  P('Công ty CP Đầu tư Xây dựng và Kỹ thuật VNCN E&C có chủ trương giao Quý Công ty thực hiện gói thầu nêu trên; hai bên sẽ thương thảo, ký kết hợp đồng trong thời gian tới. Phạm vi công việc gồm cung cấp vật tư, thiết bị, thi công lắp đặt, chạy thử, nghiệm thu, bàn giao các hệ thống: điện, điện nhẹ, cấp thoát nước, điều hòa không khí – thông gió, tăng áp – hút khói, chống cháy lan, phòng cháy chữa cháy, thang máy, thẻ từ – camera thang máy, chiếu sáng ngoài nhà và trạm xử lý nước thải.', { indent: FL, align: J, before: 60 }),
  P('Để bảo đảm tiến độ chung của Dự án, Công ty đề nghị Quý Công ty chủ động chuẩn bị các công tác sau:', { indent: FL, align: J }),
  ...items.map(([t, b]) => P(`**${t}:** ${b}`, { numbering: { reference: 'cv', level: 0 }, align: J })),
  P('Hồ sơ mục 1, 2, 4, 5, 6 đề nghị gửi về Ban chỉ huy công trường Yên Sở trước ngày [……]/[……]/2026 để Công ty xem xét, phê duyệt. Quý Công ty cử đầu mối phối hợp và sẵn sàng huy động ngay khi hợp đồng được ký kết.', { indent: FL, align: J, before: 60 }),
  P('Văn bản này không làm phát sinh nghĩa vụ của Công ty trước khi hợp đồng được ký kết; chi phí chuẩn bị do Quý Công ty tự chịu.', { indent: FL, align: J }),
  P('Rất mong nhận được sự phối hợp của Quý Công ty.', { indent: FL, align: J }),
  P('Trân trọng./.', { indent: FL, align: J, after: 240 }),
  sign,
];

const doc = new Document({
  creator: 'BCH Yên Sở', title: 'CV chuẩn bị thi công cơ điện – KD',
  styles: { default: { document: { run: { font: 'Times New Roman', size: 24 } } } },
  numbering,
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1701, right: 1134 } } }, children }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
